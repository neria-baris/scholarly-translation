"""Runs the real run-ui.ps1 on a throwaway install root with a stand-in app and pip (no network)."""

import base64
import hashlib
import json
import os
import shutil
import subprocess
import sysconfig
import tempfile
import unittest
import venv
from pathlib import Path

from scholarly_translation.update import manifest as mf
from tests.update import make_key

ROOT = Path(__file__).resolve().parents[2]
APP = '''import sys, time
from pathlib import Path
from .. import app_paths
root = app_paths.install_root()
with open(root / "started.txt", "a") as log:
    log.write(app_paths.current_version() + "\\n")
mode = (Path(__file__).parent / "mode.txt").read_text()
if mode == "works":
    app_paths.write_heartbeat()
    time.sleep(2)
sys.exit(1 if mode == "fails" else 0)
'''
PIP = '''import sys
from pathlib import Path
with open(Path(sys.prefix).parent / "pip.txt", "a") as log:
    log.write(Path(sys.argv[-1]).read_text())
'''


@unittest.skipUnless(os.name == "nt", "the launcher is a Windows script")
class LauncherRunTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls._tmp.cleanup)
        cls.root = Path(cls._tmp.name) / "install"
        venv.create(cls.root / ".venv", with_pip=False)
        packages = cls.root / ".venv" / "Lib" / "site-packages"
        (packages / "real.pth").write_text(sysconfig.get_paths()["purelib"] + "\n", encoding="utf-8")
        (packages / "pip.py").write_text(PIP, encoding="utf-8")
        for name in ("pdfplumber", "reportlab", "PIL", "tiktoken", "openai", "anthropic"):
            (packages / f"{name}.py").write_text("")   # only the launcher's import check needs them
        shutil.copy2(ROOT / "run-ui.ps1", cls.root)
        (cls.root / "install.marker").write_text("1")

    def setUp(self):
        for name in ("app", "data"):
            shutil.rmtree(self.root / name, ignore_errors=True)
        for name in ("started.txt", "pip.txt", "heartbeat.txt"):
            (self.root / name).unlink(missing_ok=True)
        self.key, self.public = make_key()
        self.version("1.0.0", "works", b"old==1\n")
        self.pointer("current", "1.0.0")

    def pointer(self, name, version):
        (self.root / "app" / f"{name}.txt").write_text(version + "\n")

    def read(self, name):
        path = self.root / name
        return path.read_text().split() if path.exists() else None

    def version(self, version, mode, requirements):
        folder = self.root / "app" / version
        package = folder / "scholarly_translation"
        shutil.copytree(ROOT / "scholarly_translation" / "update", package / "update",
                        ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copy2(ROOT / "scholarly_translation" / "app_paths.py", package)
        manifest = package / "update" / "manifest.py"
        manifest.write_text(manifest.read_text(encoding="utf-8").replace(mf.PUBLIC_KEY_B64, self.public),
                            encoding="utf-8")
        (package / "ui").mkdir()
        for name in ("__init__.py", "ui/__init__.py"):
            (package / name).write_text("")
        (package / "ui" / "web_ui.py").write_text(APP)
        (package / "ui" / "mode.txt").write_text(mode)
        (folder / "requirements.txt").write_bytes(requirements)

    def stage(self, version, mode, requirements=b"old==1\n"):
        self.version(version, mode, requirements)
        folder = self.root / "app" / version
        files = {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*") if p.is_file()}
        entries = {name: {"sha256": hashlib.sha256(body).hexdigest(), "size": len(body)}
                   for name, body in files.items()}
        data = json.dumps({"schema": 1, "version": version, "tag": f"v{version}", "min_launcher": 1,
                           "requirements_sha256": entries["requirements.txt"]["sha256"], "files": entries,
                           "notes_he": "", "notes_en": ""}).encode()
        (folder / ".manifest.json").write_bytes(data)
        (folder / ".manifest.json.sig").write_bytes(base64.b64encode(self.key.sign(data)))
        self.pointer("staged", version)

    def launch(self):
        env = {k: v for k, v in os.environ.items() if k not in ("SCHOLARLY_DATA_ROOT", "PYTHONPATH")}
        env["LOCALAPPDATA"] = str(self.root)
        return subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
                               str(self.root / "run-ui.ps1")], env=env, capture_output=True, text=True,
                              stdin=subprocess.DEVNULL, timeout=120)

    def test_a_working_update_ends_its_trial_at_the_first_heartbeat(self):
        self.stage("1.1.0", "works", b"new==2\n")
        self.launch()
        self.assertEqual((self.read("app/current.txt"), self.read("started.txt")), (["1.1.0"], ["1.1.0"]))
        self.assertEqual(self.read("pip.txt"), ["new==2"])
        self.assertIsNone(self.read("app/trial.txt"))

    def test_a_failing_update_is_rolled_back_with_its_packages(self):
        self.stage("1.1.0", "fails", b"new==2\n")
        self.launch()
        self.assertEqual((self.read("app/current.txt"), self.read("started.txt")), (["1.0.0"], ["1.1.0", "1.0.0"]))
        self.assertEqual(self.read("pip.txt"), ["new==2", "old==1"])
        self.assertIsNone(self.read("app/trial.txt"))

    def test_an_unfinished_trial_goes_on_at_the_next_start(self):
        # The window was closed before the new version showed a heartbeat.
        self.version("1.1.0", "fails", b"old==1\n")
        for name, version in (("current", "1.1.0"), ("previous", "1.0.0"), ("trial", "1.1.0")):
            self.pointer(name, version)
        self.launch()
        self.assertEqual((self.read("app/current.txt"), self.read("started.txt")), (["1.0.0"], ["1.1.0", "1.0.0"]))

    def test_a_second_window_during_a_trial_does_not_roll_it_back(self):
        self.version("1.1.0", "already open", b"old==1\n")
        for name, version in (("current", "1.1.0"), ("previous", "1.0.0"), ("trial", "1.1.0")):
            self.pointer(name, version)
        self.assertEqual(self.launch().returncode, 0)
        self.assertEqual((self.read("app/current.txt"), self.read("started.txt")), (["1.1.0"], ["1.1.0"]))
        self.assertEqual(self.read("app/trial.txt"), ["1.1.0"])


if __name__ == "__main__":
    unittest.main()
