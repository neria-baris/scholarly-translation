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
let pollTimer=null,pollSerial=0,currentJob=null,shown=null;const timers=[];
const elements={},$=id=>elements[id]||(elements[id]={hidden:id==='library-panel'});
const clearTimeout=()=>{},setTimeout=(fn,ms)=>{timers.push(ms);return 1},window={scrollTo(){}};
const show=p=>{shown=p},renderProcessing=()=>{},renderResult=()=>{},setBusy=()=>{},pollOpenAIDuringJob=()=>{};
const request=async()=>(JOB);
function stopPolling(){pollSerial++}
async FUNCTION
poll('j').then(()=>console.log(JSON.stringify({shown,timers:timers.length})));
""".replace("JOB", json.dumps(job)).replace("FUNCTION", _function(_read("ui.js"), "poll"))
        return _node(script)

    def test_waiting_for_an_automatic_retry_keeps_polling(self):
        job = {"job_id": "j", "status": "paused", "settings": {"automation": True}}
        self.assertEqual(self.poll({**job, "auto_retry_pending": True}), {"shown": "processing-panel", "timers": 1})
        self.assertEqual(self.poll({**job, "status": "failed", "auto_retry_pending": True})["timers"], 1)
        self.assertEqual(self.poll({**job, "auto_retry_pending": False}), {"shown": "processing-panel", "timers": 0})

    def test_an_answer_for_a_document_the_user_left_is_dropped(self):
        out = _node("""
let pollTimer=null,pollSerial=0,currentJob='other',shown=null;
const $=()=>({}),show=p=>{shown=p},setBusy=()=>{},request=async()=>{stopPolling();return {status:'completed'}};
STOP
async POLL
poll('j').then(()=>console.log(JSON.stringify([currentJob,shown])));
""".replace("STOP", _function(_read("ui.js"), "stopPolling")).replace("POLL", _function(_read("ui.js"), "poll")))
        self.assertEqual(out, ["other", None])

    def test_a_dead_server_is_named_and_leaving_a_deleted_job_frees_the_form(self):
        js = _read("ui.js")
        request = js[js.index("function request("):js.index("function message(")]
        out = _node("""
const t=he=>he,token='',calls=[];let currentJob=null,libraryReturn='processing-panel';
const fetch=async()=>{throw TypeError('Failed to fetch')},show=p=>calls.push(p),setBusy=v=>calls.push(v);
ERR
async REQUEST
CLOSE
closeLibrary();libraryReturn='start-panel';closeLibrary();
request('/x').catch(e=>console.log(JSON.stringify([calls,e.message])));
""".replace("ERR", _function(_read("ui.js"), "serverUnreachable")).replace("REQUEST", request)
                    .replace("CLOSE", _function(_read("ui.js"), "closeLibrary")))
        self.assertEqual(out[0], [False, "start-panel", "start-panel"])
        self.assertIn("לא ניתן להתחבר לשרת המקומי", out[1])

    def test_the_footer_says_what_is_known_about_an_update(self):
        out = _node("""
const line={},$=()=>line,t=he=>he,LANG='he',out=[];let updateStatus;
FUNCTION
const base={current:'1.0.1',auto_update:true};
for(updateStatus of [base,{...base,staged:'1.0.2',available:'1.0.2'},{...base,available:'1.0.2',notes_he:'n'},{...base,available:'1.0.2',last_error:'offline'}]){renderUpdateState();out.push([line.hidden,line.textContent,line.title])}
console.log(JSON.stringify(out));
""".replace("FUNCTION", _function(_read("ui.js"), "renderUpdateState")))
        self.assertEqual(out[0], [True, "", ""])
        self.assertIn("עדכון מוכן", out[1][1])
        self.assertEqual((out[2][1].startswith("גרסה 1.0.2 זמינה"), out[2][2]), (True, "n"))
        self.assertEqual((out[3][0], out[3][2]), (False, "offline"))

    def test_the_learning_page_keeps_polling_after_one_failed_answer(self):
        out = _node("""
let pollTimer=null,pollFailed=false;const timers=[],errors=[];
const clearTimeout=()=>{},setTimeout=(fn,ms)=>{timers.push(ms);return 1},showError=e=>errors.push(e.message);
const loadState=async()=>{throw Error('x')};
async FUNCTION
pollState().then(()=>console.log(JSON.stringify([timers,errors,pollFailed])));
""".replace("FUNCTION", _function(_read("learning.js"), "pollState")))
        self.assertEqual(out, [[5000], ["x"], True])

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
