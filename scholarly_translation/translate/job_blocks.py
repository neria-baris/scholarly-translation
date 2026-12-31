"""User-decided blocks for automation jobs (contract: audit/contracts/user_decided_blocks.md).

``diagnose`` explains why a job cannot continue and which choices the user has;
``apply_decision`` records the user's explicit choice in the control store, the
work journal and the job settings. Neither ever sends a provider request: the
normal resume is the only sender, and automatic stops stay automatic.
"""
from __future__ import annotations

import json
import math
import time

from . import chapter_pipeline
from .chapter_pipeline import DEFAULT_STORY_WORDS, KEEPER_MAX_OUTPUT_TOKENS, keeper_output_cap, resolve_keeper_role
from ..models.config import ModelConfiguration
from ..budget.runtime_controls import RuntimeControlsError

_BUDGET_PHRASES = ("list-price reservation limit", "more reserved funds", "exceed the document budget")
_NOTEBOOK_STAGE = "chapter-notebook"
_NAME_TABLE_STAGE = "name-table"
_CROSS_QA_STAGE = "cross-chapter-qa"
_VISION_STAGE = "ocr-vision"
_SKIP_VISION_LABEL = "להמשיך בלי בדיקת המודל (טקסט ה־OCR המקומי בלבד)"
SHORT_STORY_WORDS = 300
# User rule (2026-10-06, sharpened and widened 2026-10-07): unknown-outcome calls (at
# their held charge) and failed calls with known usage (e.g. truncated) are accepted and
# retried without asking while the charges accepted automatically in a row, plus this
# one, stay below this; at or above it the user decides.
AUTO_ACCEPT_BELOW_USD = 1.0
# Backstop for a call that keeps failing although each hold is tiny (a row breaks once
# any other call is reserved in between).
AUTO_ACCEPT_MAX_STREAK = 10
# Seconds to wait before automatic retry n of a row (the last value repeats): an
# outage usually outlasts an immediate resend.
AUTO_RETRY_DELAYS = (15, 60, 120, 300)


class BlockDecisionError(ValueError):
    pass


def _option(option_id, label, value=None, input_kind=None):
    option = {"id": option_id, "label": label}
    if value is not None:
        option["value"] = value
    if input_kind is not None:
        option["input"] = input_kind
    return option


def _usd(value):
    return "$%.4f" % value


def _keeper_limit(job):
    configuration = ModelConfiguration.from_dict(job["settings"]["model_config"])
    selection, _ = configuration.resolve(resolve_keeper_role(configuration))
    return (keeper_output_cap(selection, job["settings"].get("keeper_output_cap")),
            keeper_output_cap(selection, 10 ** 9))


def _unresolved_anomaly(status):
    resumed = max([e["event_id"] for e in status["events"] if e["outcome"] == "user_resumed"] or [0])
    return any(e["outcome"] == "anomaly_over_cap" and e["event_id"] > resumed for e in status["events"])


def _budget_options(status, needed=0.0):
    hard = status["hard_list_usd"]
    # Whole cents: a tiny budget rounds to itself or to zero; never less than the plan asked for.
    least = max(math.floor(hard * 100) + 1, math.ceil(needed * 100))
    suggested = sorted({max(round(hard * factor * 100), least) / 100 for factor in (1.25, 1.5, 2.0)})
    return ([_option("raise_budget", "העלאת התקציב ל־$%.2f" % value, value) for value in suggested]
            + [_option("raise_budget", "תקציב אחר (בדולרים)", input_kind="usd")])


def diagnose(job, store, journal):
    """Return None when nothing blocks the job, else a dict with ``kind``,
    Hebrew ``message``, ``options`` and ``details``."""
    if not job.get("settings", {}).get("automation") or job.get("status") == "completed":
        return None
    job_id = job["job_id"]
    error = job.get("error") or ""
    try:
        status = store.status(job_id)
    except RuntimeControlsError:
        # No call was reserved yet (e.g. the plan exceeded the budget before sending).
        if any(phrase in error for phrase in _BUDGET_PHRASES):
            budget, needed = job["settings"]["budget_usd"], job.get("needed_budget_usd", 0.0)
            return {"kind": "budget_limit", "details": {"spent_usd": 0.0, "budget_usd": budget},
                    "message": "התקציב שהוגדר (%s) אינו מספיק לתכנון העבודה. נדרשים לפחות %s." % (_usd(budget), _usd(needed))
                    if needed else "התקציב שהוגדר (%s) אינו מספיק לתכנון העבודה." % _usd(budget),
                    "options": _budget_options({"hard_list_usd": budget}, needed)}
        return None
    steps = journal.job_steps(job_id)
    stuck = [s for s in steps if s["status"] in ("failed", "unknown", "dispatched")]
    # These steps never block the job when they fail (it goes on without their result).
    blocking = [s for s in stuck if not (s["status"] == "failed" and (
        s["stage"] in (_NOTEBOOK_STAGE, _NAME_TABLE_STAGE, _CROSS_QA_STAGE)
        or s["stage"] == _VISION_STAGE and job["settings"].get("ocr_review") == "off"))]
    details = {"spent_usd": status["list_estimated_spent_usd"], "budget_usd": status["hard_list_usd"],
               "calls": status["attempted_calls"], "max_calls": status["max_calls"],
               "completed": journal.count(job_id, "completed")}
    uncertain = store.uncertain_calls(job_id)
    if uncertain:
        call = uncertain[0]
        details["call"] = call
        charge = sum(c["held_usd"] if c["known_usd"] is None else c["known_usd"] for c in uncertain)
        notebook = call["stage"] == _NOTEBOOK_STAGE
        vision = [_option("skip_ocr_review", _SKIP_VISION_LABEL)] if call["stage"] == _VISION_STAGE else []
        if call["known_usd"] is None:
            return {"kind": "unknown_outcome", "details": details,
                    "message": "קריאה לספק הסתיימה בלי מידע ודאי על השימוש (למשל ניתוק). ייתכן שהספק חייב עליה. "
                               "אפשר לרשום את מלוא הסכום השמור (%s) ולנסות שוב; ייתכן חיוב כפול." % _usd(charge),
                    "options": [_option("accept_worst_case_and_retry", "לרשום %s ולנסות שוב" % _usd(charge))]
                               + ([_option("skip_notebook_chapter", "לרשום ולדלג על עדכון המחברת בפרק זה")] if notebook else [])
                               + vision}
        if notebook and call["provider_outcome"] == "failed_truncated":
            current, maximum = _keeper_limit(job)
            step = next((s for s in stuck if s["stage"] == _NOTEBOOK_STAGE), None)
            used = step["call_output_cap"] if step else current
            raised = min(maximum, max(used * 2, KEEPER_MAX_OUTPUT_TOKENS))
            options = []
            if raised > used:
                options.append(_option("raise_notebook_cap", "להגדיל את חלון הפלט של המחברת ל־%d טוקנים" % raised, raised))
            words = job["settings"].get("notebook_story_words") or DEFAULT_STORY_WORDS
            if words is None or words > SHORT_STORY_WORDS:
                options.append(_option("shorten_notebook", "לקצר את סיכום הספר ל־%d מילים לכל היותר" % SHORT_STORY_WORDS,
                                       SHORT_STORY_WORDS))
            options.append(_option("skip_notebook_chapter", "לדלג על עדכון המחברת בפרק זה"))
            return {"kind": "notebook_truncated", "details": dict(details, output_cap=used),
                    "message": "מחברת הספר הגיעה לגודל המרבי: תשובת המודל נקטעה אחרי %d טוקנים. "
                               "הקריאה עלתה %s לפי המחירון. בחרו איך להמשיך." % (used, _usd(call["known_usd"])),
                    "options": options}
        return {"kind": "failed_call", "details": details,
                "message": "תשובת הספק נכשלה או נקטעה (%s). השימוש ידוע: %s לפי המחירון. "
                           "אפשר לרשום את העלות ולנסות שוב את אותו שלב." % (call["provider_outcome"], _usd(charge)),
                "options": [_option("accept_and_retry", "לרשום %s ולנסות שוב" % _usd(charge))]
                           + ([_option("skip_notebook_chapter", "לרשום ולדלג על עדכון המחברת בפרק זה")] if notebook else [])
                           + vision}
    if _unresolved_anomaly(status):
        return {"kind": "over_cap_anomaly", "details": details,
                "message": "עלות קריאה חרגה מהסכום שנשמר לה או מהתקציב. בדקו את ההוצאה לפני שממשיכים.",
                "options": [_option("acknowledge", "ראיתי, להמשיך")] + _budget_options(status)}
    if status["stopped"]:
        return {"kind": "stopped", "details": details, "message": "העבודה נעצרה לבטיחות התקציב.",
                "options": [_option("acknowledge", "להמשיך")]}
    if status["attempted_calls"] >= status["max_calls"]:
        raised = max(status["max_calls"] + 1, math.ceil(status["max_calls"] * 1.5))
        return {"kind": "call_limit", "details": details,
                "message": "הגעתם למספר הקריאות המרבי לעבודה זו (%d)." % status["max_calls"],
                "options": [_option("raise_calls", "להעלות ל־%d קריאות" % raised, raised)]}
    if any(phrase in error for phrase in _BUDGET_PHRASES):
        return {"kind": "budget_limit", "details": details,
                "message": "התקציב שהוגדר (%s) אינו מספיק להמשך. הוצאה עד כה: %s."
                           % (_usd(status["hard_list_usd"]), _usd(status["list_estimated_spent_usd"])),
                "options": _budget_options(status, job.get("needed_budget_usd", 0.0))}
    if blocking and error:
        # The step that stopped the job is the one failed (or re-checked) last; an older
        # failure later in the book must not stand in for it.
        step = max(blocking, key=lambda s: (s["updated_at"], s["created_at"]))
        saved = json.loads(step["raw_json"]) if step["status"] == "failed" and step["raw_json"] else None
        options = [_option("accept_and_retry", "לשלוח את השלב מחדש (קריאה חדשה לספק)")]
        message = "שלב %s נכשל (%s). ניסיון חוזר ישלח קריאה חדשה לספק." % (step["stage"], step["error"] or step["status"])
        if saved and saved.get("status") in ("completed", "mock_placeholder"):
            if journal.rejection_code(step["identity"]) != chapter_pipeline.VALIDATOR_CODE:
                # The code changed since this answer was rejected: resuming re-checks it
                # first (it is the step the run stopped at), never resends.
                options.insert(0, _option("reuse_saved_response", "להמשיך עם התשובה השמורה (בלי קריאה חדשה)"))
                message = ("שלב %s נכשל בבדיקת התשובה (%s). התשובה של הספק נשמרה והקוד עודכן מאז: אפשר לבדוק "
                           "אותה שוב בלי קריאה חדשה, או לשלוח את השלב מחדש." % (step["stage"], step["error"]))
            else:
                message = ("שלב %s נכשל בבדיקת התשובה (%s). התשובה השמורה כבר נבדקה בקוד הנוכחי ונדחתה; "
                           "ניסיון חוזר ישלח קריאה חדשה לספק." % (step["stage"], step["error"]))
        if step["stage"] == _VISION_STAGE:
            options.append(_option("skip_ocr_review", _SKIP_VISION_LABEL))
        details = dict(details, stage=step["stage"], identity=step["identity"])
        if saved and options[0]["id"] == "accept_and_retry":
            # What the refused answer cost; it is settled already.
            details["refused_usd"] = sum(json.loads(e["observed_usd"]) for e in status["events"]
                                         if e["outcome"] == "settled" and e["parent_event_id"] == step["event_id"])
        return {"kind": "failed_call", "details": details, "message": message, "options": options}
    return None


def _auto_row(job, completed):
    """The automatic decisions at the end of ``job["decisions"]`` that form one row: no step was
    completed since the first of them (calls that run together fail together, so the number of
    calls in between says nothing)."""
    row = []
    for decision in reversed(job.get("decisions", [])):
        if not decision.get("auto") or decision.get("completed") != completed:
            break
        row.append(decision)
    return row


def auto_decision(job, store, journal):
    """The option to apply without asking, or None when the user must decide.
    An unknown-outcome block, a failed provider call with known usage and an answer
    that failed its checks qualify, only while the charges accepted automatically in the current row plus the
    charge now stay below ``AUTO_ACCEPT_BELOW_USD`` (and the row is shorter than
    ``AUTO_ACCEPT_MAX_STREAK``)."""
    block = diagnose(job, store, journal)
    if block is None:
        return None
    if block["kind"] == "unknown_outcome":
        option = "accept_worst_case_and_retry"
    elif block["kind"] == "failed_call" and ("call" in block["details"] or "refused_usd" in block["details"]):
        option = "accept_and_retry"
    else:
        return None
    row = _auto_row(job, block["details"]["completed"])
    accepted = sum(d.get("refused_usd", 0.0) + sum(c.get("charged_usd") or 0.0 for c in d.get("accepted_charges", []))
                   for d in row)
    now = block["details"].get("refused_usd", 0.0) + sum(c["held_usd"] if c["known_usd"] is None else c["known_usd"] for c in store.uncertain_calls(job["job_id"]))
    if accepted + now >= AUTO_ACCEPT_BELOW_USD or len(row) >= AUTO_ACCEPT_MAX_STREAK:
        return None
    return option


def auto_retry_delay(job):
    """Seconds to wait before resending after the automatic decision just recorded."""
    position = len(_auto_row(job, job["decisions"][-1].get("completed"))) - 1
    return AUTO_RETRY_DELAYS[min(max(position, 0), len(AUTO_RETRY_DELAYS) - 1)]


def _reset_stuck(job, journal, stage=None, store=None, identity=None):
    for step in journal.job_steps(job["job_id"]):
        if step["status"] in ("failed", "unknown", "dispatched") and (stage is None or step["stage"] == stage) \
                and (identity is None or step["identity"] == identity):
            saved = json.loads(step["raw_json"]) if step["raw_json"] else None
            if store is not None and step["status"] == "failed" and saved and saved.get("status") in ("completed", "mock_placeholder"):
                # The provider answered but the answer failed validation: a resend must
                # not replay the same cached answer.
                store.user_evict_cache(job["job_id"], stage=step["stage"], prompt_hash=step["prompt_hash"])
            prior = journal.reset_for_retry(step["identity"])
            job.setdefault("retry_history", []).append({
                "identity": prior["identity"], "stage": prior["stage"], "status": prior["status"],
                "error": prior["error"], "raw_json": prior["raw_json"], "reset_at": time.time()})


def _reopen_skipped(job, journal, stage=None, identity=None):
    """Undo the "keeper skipped" bookkeeping for exactly the steps ``_reset_stuck``
    will reset, so the reset step really runs again (chapter notebook, name table,
    cross-chapter QA window)."""
    for step in journal.job_steps(job["job_id"]):
        if step["status"] not in ("failed", "unknown", "dispatched") or (stage is not None and step["stage"] != stage) \
                or (identity is not None and step["identity"] != identity):
            continue
        inputs = json.loads(step["dependencies_json"] or "{}").get("inputs", {})
        if step["stage"] == _NOTEBOOK_STAGE:
            chapter = inputs.get("chapter")
            key = str(chapter)
            if chapter is not None and not job.get("chapter_completion", {}).get(key):
                job.get("notebook_applied", {}).pop(key, None)
                job.get("qa_notebooks", {}).pop(key, None)
        elif step["stage"] == _NAME_TABLE_STAGE:
            if job.get("name_table", {}).get("status") == "skipped":
                job["name_table"]["status"] = "pending"
        elif step["stage"] == _CROSS_QA_STAGE:
            windows = job.get("cross_qa", {}).get("windows", {})
            if windows.get(inputs.get("window"), {}).get("status") == "skipped":
                windows.pop(inputs.get("window"), None)


def _reopen_failed_keeper(job, journal):
    """Let the keeper run again (under the new setting) for a chapter whose keeper
    call failed or ended with an unknown outcome, if the chapter is not completed."""
    _reopen_skipped(job, journal, _NOTEBOOK_STAGE)


def store_has_task(store, job_id):
    try:
        store.status(job_id)
        return True
    except RuntimeControlsError:
        return False


def apply_decision(job, store, journal, option_id, value=None, auto=False):
    """Apply one offered option. Mutates and returns ``job`` (caller persists).
    ``auto`` marks a decision taken by the user's standing rule (``auto_decision``)."""
    block = diagnose(job, store, journal)
    if block is None:
        raise BlockDecisionError("אין חסימה שדורשת החלטה בעבודה זו.")
    offered = {o["id"]: o for o in block["options"]}
    if option_id not in offered:
        raise BlockDecisionError("האפשרות שנבחרה אינה זמינה עבור החסימה הנוכחית.")
    job_id, settings = job["job_id"], job["settings"]
    try:
        uncertain = store.uncertain_calls(job_id)
    except RuntimeControlsError:
        uncertain = []   # no control-store task yet
    accepted = [store.user_settle(job_id, call["event_id"]) for call in uncertain]
    if option_id == "raise_notebook_cap":
        settings["keeper_output_cap"] = int(offered[option_id]["value"])
        _reopen_failed_keeper(job, journal)
    elif option_id == "shorten_notebook":
        settings["notebook_story_words"] = int(offered[option_id]["value"])
        _reopen_failed_keeper(job, journal)
    elif option_id == "skip_ocr_review":
        settings["ocr_review"] = "off"
        for step in journal.job_steps(job_id):
            if step["stage"] == _VISION_STAGE and step["status"] in ("unknown", "dispatched"):
                journal.mark_failed(step["identity"], "vision review skipped by user decision")
    elif option_id == "skip_notebook_chapter":
        for step in journal.job_steps(job_id):
            if step["stage"] == _NOTEBOOK_STAGE and step["status"] in ("unknown", "dispatched"):
                journal.mark_failed(step["identity"], "notebook update skipped by user decision")
    elif option_id in ("accept_and_retry", "accept_worst_case_and_retry"):
        # A failed call resets only the step shown; other saved answers stay for their re-check.
        retry_stage = block["details"].get("call", {}).get("stage") or block["details"].get("stage")
        retry_identity = block["details"].get("identity") if block["kind"] == "failed_call" else None
        # Calls that ran together may have been lost together: all of them were settled above.
        for stage in {call["stage"] for call in uncertain} or {retry_stage}:
            _reopen_skipped(job, journal, stage, retry_identity)
            _reset_stuck(job, journal, stage, store, retry_identity)
    elif option_id == "raise_calls":
        settings["max_calls"] = store.user_raise_limits(job_id, max_calls=int(offered[option_id]["value"]))["max_calls"]
    elif option_id == "raise_budget":
        amount = value if offered[option_id].get("input") else offered[option_id]["value"]
        if type(amount) not in (int, float) or isinstance(amount, bool) or not math.isfinite(amount) \
                or amount <= block["details"]["budget_usd"]:
            raise BlockDecisionError("יש להזין תקציב גבוה מהתקציב הנוכחי.")
        amount = float(amount)
        try:
            settings["budget_usd"] = store.user_raise_limits(job_id, hard_list_usd=amount)["hard_list_usd"]
        except RuntimeControlsError:
            if uncertain or store_has_task(store, job_id):
                raise
            settings["budget_usd"] = amount   # nothing reserved yet: the job setting is the whole policy
    if store_has_task(store, job_id) and store.status(job_id)["stopped"]:
        store.user_resume(job_id)
    decision = {"at": time.time(), "kind": block["kind"], "option": option_id,
                "value": settings.get("budget_usd") if option_id == "raise_budget" else offered[option_id].get("value"),
                "accepted_charges": accepted}
    if auto:
        decision.update(auto=True, completed=block["details"]["completed"],
                        refused_usd=block["details"].get("refused_usd", 0.0))
    job.setdefault("decisions", []).append(decision)
    job["error"] = None
    return job
