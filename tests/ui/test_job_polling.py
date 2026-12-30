"""Node checks: polling through an automatic retry, and saving an empty key on the learning page."""
import json
import re
import shutil
import subprocess
import unittest

from tests.ui.test_ui_status import _function, _read


def _node(script):
    done = subprocess.run(["node", "-e", script], capture_output=True, text=True, encoding="utf-8", timeout=60)
    if done.returncode:
        raise AssertionError(done.stderr)
    return json.loads(done.stdout)


@unittest.skipUnless(shutil.which("node"), "node not installed")
class AutoRetryPollingTests(unittest.TestCase):
    def poll(self, job):
        script = """
let pollTimer=null,currentJob=null,shown=null;const timers=[];
const elements={},$=id=>elements[id]||(elements[id]={hidden:id==='library-panel'});
const clearTimeout=()=>{},setTimeout=(fn,ms)=>{timers.push(ms);return 1},window={scrollTo(){}};
const show=p=>{shown=p},renderProcessing=()=>{},renderResult=()=>{},setBusy=()=>{},pollOpenAIDuringJob=()=>{};
const request=async()=>(JOB);
async FUNCTION
poll('j').then(()=>console.log(JSON.stringify({shown,timers:timers.length})));
""".replace("JOB", json.dumps(job)).replace("FUNCTION", _function(_read("ui.js"), "poll"))
        return _node(script)

    def test_waiting_for_an_automatic_retry_keeps_polling(self):
        job = {"job_id": "j", "status": "paused", "settings": {"automation": True}}
        self.assertEqual(self.poll({**job, "auto_retry_pending": True}), {"shown": "processing-panel", "timers": 1})
        self.assertEqual(self.poll({**job, "status": "failed", "auto_retry_pending": True})["timers"], 1)
        self.assertEqual(self.poll({**job, "auto_retry_pending": False}), {"shown": "processing-panel", "timers": 0})

    def test_pause_button_is_offered_while_waiting(self):
        line = next(l for l in _read("ui.js").splitlines() if l.strip().startswith("$('pause-button').hidden="))
        out = _node("""
const elements={},$=id=>elements[id]||(elements[id]={});const canPauseResume=true;let currentJob;const out=[];
for(currentJob of [{status:'paused',auto_retry_pending:true},{status:'paused'},{status:'translating'}]){LINE;out.push($('pause-button').hidden)}
console.log(JSON.stringify(out));""".replace("LINE", line.strip().rstrip(";")))
        self.assertEqual(out, [False, True, False])


@unittest.skipUnless(shutil.which("node"), "node not installed")
class DecisionBoxTests(unittest.TestCase):
    def test_same_decision_is_drawn_again_after_the_box_was_cleared(self):
        out = _node("""
const make=()=>({dataset:{},kids:[],append(x){this.kids.push(x)},replaceChildren(){this.kids=[]},querySelector:()=>({})});
const elements={},$=id=>elements[id]||(elements[id]=make()),document={createElement:make};
const srvText=()=>{},esc=x=>x,serverText=x=>x,t=x=>x,applyAutoDirs=()=>{},decide=()=>{};
let currentJob={status:'failed'};const blocker={message:'m',options:[{id:'a',label:'A'},{id:'b',label:'B'}]},out=[];
FUNCTION
for(const [status,b] of [['failed',blocker],['translating',null],['failed',blocker]]){currentJob={status};renderDecision(b);out.push($('decision-options').kids.length)}
console.log(JSON.stringify(out));""".replace("FUNCTION", _function(_read("ui.js"), "renderDecision")))
        self.assertEqual(out, [2, 0, 2])


@unittest.skipUnless(shutil.which("node"), "node not installed")
class LearningKeyTests(unittest.TestCase):
    def save(self, value):
        handler = re.search(r"^\$\('save-key'\)\.onclick=async\(\)=>\{.*?^\};", _read("learning.js"), re.S | re.M).group(0)
        return _node("""
const elements={'learning-key':{value:VALUE},'learning-key-provider':{value:'openai'},'learning-remember':{hidden:false},
  'learning-remember-key':{checked:true}},$=id=>elements[id]||(elements[id]={});
const sent=[],request=async(route,data)=>{sent.push(data)},loadState=async()=>{};
HANDLER
$('save-key').onclick().then(()=>console.log(JSON.stringify({sent,message:$('key-message').textContent})));
""".replace("VALUE", json.dumps(value)).replace("HANDLER", handler))

    def test_blank_key_is_not_sent_so_the_saved_key_survives(self):
        for value in ("", "   "):
            result = self.save(value)
            self.assertEqual(result["sent"], [])
            self.assertNotIn("נשמר", result["message"])

    def test_real_key_is_sent(self):
        self.assertEqual(self.save("k1")["sent"], [{"keys": {"openai": "k1"}, "remember": True}])


if __name__ == "__main__":
    unittest.main()
