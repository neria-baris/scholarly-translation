const {token}=window.UI_CONFIG;
const $=id=>document.getElementById(id);
const LANGUAGES={ja:'יפנית',en:'אנגלית',fr:'צרפתית',es:'ספרדית'};
const MODEL_NAMES={'gpt-6-luna':'Luna','gpt-6.1-sol':'Sol'};
const MAX_BYTES=500*1024*1024;
const STATUS={new:'מוכן להתחלה',waiting:'ממתין בתור',running:'בתרגום',paused:'מושהה',done:'הסתיים'};
const REASONS={
  user:'העבודה הושהתה. העמודים שהסתיימו נשמרו.',
  closed:'התוכנה נסגרה באמצע. העמודים שהסתיימו נשמרו, ואפשר להמשיך.',
  budget:'התקציב לא הספיק לקריאה הבאה. העמודים שהסתיימו נשמרו; הגדילו את התקציב והמשיכו.',
  credentials:'הספק דחה את המפתח, או שאין לחשבון הרשאה או יתרה לשימוש במודל. בדקו את המפתח במסך הראשי ואת החשבון אצל הספק, והמשיכו.',
  disk:'השמירה בדיסק נכשלה. בדקו שיש מקום פנוי והמשיכו.',
  error:'העבודה נעצרה בגלל תקלה. העמודים שהסתיימו נשמרו, ואפשר לנסות שוב.',
  failed_pages:'חלק מהעמודים לא הצליחו, ובקובץ להורדה הם מופיעים כמו במקור. אפשר לנסות אותם שוב; על עמודים שהסתיימו לא משלמים שוב.'};
const PAGE_REASONS={unreadable:'התמונה לא נקראת',invalid_answer:'תשובת המודל לא הייתה תקינה',provider:'הספק לא השלים את הקריאה',other:'תקלה בעיבוד העמוד'};
const ERRORS={
  unsupported_file:'סוג הקובץ אינו נתמך. בחרו CBZ, ZIP, PDF או תמונה (PNG, JPG, WEBP).',
  too_large:'הקובץ ריק או גדול מ־500 MB.',
  unreadable_file:'לא ניתן לפתוח את הקובץ. ייתכן שהוא פגום או מוגן בסיסמה.',
  no_pages:'לא נמצאו תמונות בקובץ.',
  busy:'הקומיקס הזה כבר בתרגום או בתור.',
  missing_api_key:'חסר מפתח API למודל שבחרתם. הזינו אותו במסך הראשי ונסו שוב.',
  invalid_budget:'הזינו תקציב חיובי, שאינו נמוך מהתקציב הקודם.',
  invalid_pages:'טווח העמודים אינו תקין. לדוגמה: 1-20 או 3,7,10-12.',
  invalid_language:'בחרו את שפת המקור.',
  invalid_direction:'בחרו את כיוון הקריאה.',
  invalid_model:'המודל שנבחר אינו זמין.',
  no_finished_pages:'עדיין אין עמודים שהסתיימו.',
  not_running:'העבודה כבר אינה רצה.',
  not_found:'הפריט לא נמצא; רעננו את העמוד.',
  disk:'השמירה בדיסק נכשלה. בדקו שיש מקום פנוי.'};
let state=null,timer=null;
const items=new Map();          // comic id -> {node, update}: kept between polls, so a form being filled is not lost
const viewer={id:null,page:null,urls:[],request:0};

function el(tag,cls,text){const node=document.createElement(tag);if(cls)node.className=cls;if(text!==undefined)node.textContent=text;return node}
function button(text,cls,action){const node=el('button',cls,text);node.type='button';node.onclick=async()=>{node.disabled=true;try{await action()}catch(error){showError(error)}finally{node.disabled=false}};return node}
function showError(error){$('comics-error').textContent=error.message;$('comics-error').hidden=false;$('comics-error').scrollIntoView({block:'nearest'})}
function clearError(){$('comics-error').hidden=true}
async function call(route,data={}){
  const response=await fetch(route,{method:'POST',headers:{'Content-Type':'application/json','X-UI-Token':token},body:JSON.stringify(data)})
    .catch(()=>{throw Error('אין תשובה מהתוכנה. ודאו שהיא פועלת ורעננו את העמוד.')});
  if(!response.ok){const result=await response.json().catch(()=>({}));throw Error(ERRORS[result.code]||result.error||'הפעולה לא הושלמה.')}
  return response;
}
const request=async(route,data)=>(await call(route,data)).json();
const dollars=value=>'$'+(value<1?value.toFixed(2):value.toFixed(value<10?1:0));
const modelLabel=model=>MODEL_NAMES[model]||model;
const ltr=text=>'\u2066'+text+'\u2069';     // names and sums keep their place in a Hebrew line

async function load(){
  clearTimeout(timer);
  try{state=await request('/comics/state');render()}
  catch(error){showError(error);timer=setTimeout(load,5000);return}
  if(state.comics.some(comic=>['running','waiting'].includes(comic.status)))timer=setTimeout(load,3000);
}
function render(){
  const list=$('comics-list'),ids=new Set(state.comics.map(comic=>comic.id));
  $('comics-empty').hidden=state.comics.length>0;
  for(const [id,item] of items)if(!ids.has(id)){item.node.remove();items.delete(id)}
  state.comics.forEach((comic,index)=>{
    if(!items.has(comic.id))items.set(comic.id,comicItem(comic));
    const item=items.get(comic.id);
    if(list.children[index]!==item.node)list.insertBefore(item.node,list.children[index]||null);
    item.update(comic);
  });
  if(viewer.id){const comic=state.comics.find(c=>c.id===viewer.id);if(comic)fillPages(comic);else closeViewer()}
}

function comicItem(first){
  const node=el('li','book-item'),head=el('div','book-head'),title=el('strong','',first.title),badge=el('span','status-badge');
  title.dir='auto';
  const actions=el('div','book-actions'),meta=el('p','muted'),bar=el('div','prep-progress'),fill=el('span'),note=el('p','retry-note'),body=el('div','book-body');
  bar.append(fill);head.append(title,badge,actions);node.append(head,meta,bar,note,body);
  let comic=first,shape='';
  const form=comicForm(()=>comic);
  function update(next){
    comic=next;
    const done=comic.done.filter(n=>comic.selected.includes(n)).length,total=comic.selected.length,failed=Object.keys(comic.failed);
    node.dataset.status=badge.dataset.status=comic.status;
    badge.textContent=comic.stopping?'נעצר בסוף העמוד הנוכחי':comic.status==='done'&&failed.length?'הסתיים חלקית':STATUS[comic.status]+(comic.queue_position?` (מקום ${comic.queue_position})`:'');
    meta.textContent=comic.status==='new'?`${comic.page_count} עמודים בקובץ`:
      `${done} מתוך ${total} עמודים · ${LANGUAGES[comic.source_language]} · ${ltr(modelLabel(comic.model))}${comic.reading==='sol'?`, והקריאה ב־${ltr('Sol')}`:''} · עלות ${ltr(dollars(comic.spent_usd))} מתוך ${ltr(dollars(comic.budget_usd))}`;
    bar.hidden=comic.status==='new';fill.style.width=(total?100*done/total:0)+'%';
    const parts=[REASONS[comic.reason]||''];
    if(failed.length)parts.push('עמודים שלא הצליחו: '+failed.map(n=>`${n} (${PAGE_REASONS[comic.failed[n]]||PAGE_REASONS.other})`).join(', ')+'.');
    note.textContent=parts.filter(Boolean).join(' ');note.hidden=!note.textContent;
    // the buttons are rebuilt only when their set changes: a click or a focus is not lost to a poll
    const nextShape=[comic.status,comic.stopping,comic.done.length>0,failed.length>0].join();
    if(nextShape!==shape){
      shape=nextShape;actions.replaceChildren();body.replaceChildren();
      if(comic.status==='running'){if(!comic.stopping)actions.append(button('השהיה','secondary-button',async()=>{await request('/comics/pause',{id:comic.id});await load()}))}
      else if(comic.status==='waiting')actions.append(button('הוצאה מהתור','secondary-button',async()=>{await request('/comics/pause',{id:comic.id});await load()}));
      else actions.append(button('מחיקה','quiet-button',async()=>{
        if(!confirm(`למחוק את "${comic.title}"? הקובץ והעמודים שתורגמו יימחקו מהתוכנה, ואי אפשר לשחזר אותם.`))return;
        await request('/comics/delete',{id:comic.id});await load()}));
      if(comic.done.length){const row=el('div','book-meta');
        row.append(button('צפייה','secondary-button',()=>openViewer(comic)),button('הורדת PDF','secondary-button',()=>download(comic,'pdf')),
          button('הורדת CBZ','secondary-button',()=>download(comic,'cbz')));body.append(row)}
      if(!['running','waiting'].includes(comic.status))body.append(form.node);
    }
    form.update();
  }
  return {node,update};
}

function comicForm(current){
  const node=el('form','comic-form'),started=()=>!!current().model;
  function field(label,control,hint){const box=el('label','',label);box.append(control);if(hint){const small=el('small','',hint);box.append(small)}node.append(box);return box}
  function select(options){const control=el('select');for(const [value,text] of options){const option=el('option','',text);option.value=value;control.append(option)}return control}
  const language=select([['','בחירה'],...Object.entries(LANGUAGES)]);const languageBox=field('שפת המקור',language);
  const direction=el('input');direction.type='checkbox';const directionBox=el('label','check wide');
  directionBox.append(direction,'נקרא מימין לשמאל (מנגה)',el('small','','סמנו גם במנגה שכבר תורגמה לשפה אחרת. קומיקס שאינו מסומן יהפוך לתמונת ראי.'));node.append(directionBox);
  const pages=el('input');pages.type='text';pages.dir='ltr';pages.placeholder='1-20';pages.value=current().pages;
  field('עמודים (ריק = כולם)',pages,`יש בקובץ ${current().page_count} עמודים. כדאי להתחיל בכמה עמודים ולראות שהתוצאה מתאימה.`);
  const model=select(state.models.map(m=>[m.model,modelLabel(m.model)]));model.value='gpt-6-luna';const modelBox=field('מודל',model);
  const reading=select([['own','המודל שבחרתם — זול'],['sol','Sol — קריאה מדויקת יותר, יקר יותר']]);const readingBox=field('מי קורא את העמוד',reading);
  const budget=el('input');budget.type='number';budget.min='0.01';budget.step='0.01';budget.dir='ltr';budget.required=true;
  field('תקציב מרבי ($)',budget);const estimate=el('p','muted wide');node.append(estimate);
  const keyNote=el('p','message wide');const link=el('a','','להזנת מפתח במסך הראשי');link.href='/';keyNote.append('חסר מפתח API למודל שבחרתם. ',link);
  const submit=el('button','primary-button');submit.type='submit';node.append(keyNote,submit);
  let touched=false;budget.oninput=()=>{touched=true};
  const count=()=>{const total=current().page_count,done=new Set(current().done),chosen=new Set();
    if(!pages.value.trim())for(let n=1;n<=total;n++)chosen.add(n);
    else for(const part of pages.value.split(',')){const m=part.trim().match(/^(\d+)(?:\s*-\s*(\d+))?$/);if(!m)return null;
      for(let n=+m[1];n<=Math.min(total,+(m[2]||m[1]));n++)if(n)chosen.add(n)}
    return [...chosen].filter(n=>!done.has(n)).length};
  function update(){
    const comic=current(),fixed=started(),left=count();
    languageBox.hidden=directionBox.hidden=modelBox.hidden=readingBox.hidden=fixed;
    const chosenModel=fixed?comic.model:model.value,chosenReading=fixed?comic.reading:reading.value;
    const perPage=(state.estimates[chosenModel]||{})[chosenReading]||0,cost=perPage*(left||0);
    estimate.textContent=left===null?'':left?`הערכה: ${dollars(Math.max(.01,cost))} ל־${left===1?'עמוד אחד':left+' עמודים'} (כ־${perPage<.1?(100*perPage).toFixed(1)+' סנט':dollars(perPage)} לעמוד), ובערך דקה עד שתיים לעמוד. לפי מדידות על ספר אחד; העלות בפועל תלויה בכמות הטקסט.`:'כל העמודים שבחרתם כבר תורגמו.';
    // room for the last calls: each one reserves its highest possible price before it is sent
    if(!touched)budget.value=Math.max(comic.budget_usd||0,(comic.spent_usd||0)+Math.max(chosenReading==='sol'?2:.5,1.5*cost)).toFixed(2);
    budget.min=comic.budget_usd||.01;
    const provider=(state.models.find(m=>m.model===chosenModel)||{}).provider;
    keyNote.hidden=!!state.keys_available[provider]&&(chosenReading!=='sol'||!!state.keys_available.openai);
    submit.textContent=state.comics.some(other=>other.status==='running')?'הוספה לתור':!fixed?'התחלת התרגום':Object.keys(comic.failed).length?'לנסות שוב את העמודים שלא הצליחו':'המשך התרגום';
    submit.disabled=!keyNote.hidden||left===0;
  }
  language.addEventListener('change',()=>{direction.checked=language.value==='ja'});
  for(const control of [language,pages,model,reading])control.addEventListener('input',update);
  node.onsubmit=async event=>{
    event.preventDefault();clearError();submit.disabled=true;
    try{await request('/comics/start',{id:current().id,source_language:language.value,right_to_left:direction.checked,model:model.value,reading:reading.value,pages:pages.value,budget_usd:Number(budget.value)});touched=false;await load()}
    catch(error){showError(error);update()}
  };
  return {node,update};
}

// ---- upload
$('comic-choose').onclick=()=>$('comic-file').click();
$('comic-file').onchange=async()=>{
  const files=[...$('comic-file').files],line=$('upload-progress');$('comic-file').value='';
  if(!files.length)return;
  clearError();
  const problem=file=>!/\.(cbz|zip|pdf|png|jpe?g|webp)$/i.test(file.name)?ERRORS.unsupported_file:!file.size||file.size>MAX_BYTES?ERRORS.too_large:'';
  const failed=[];
  $('comic-choose').disabled=true;line.hidden=false;
  for(const [index,file] of files.entries()){
    line.textContent=files.length>1?`קובץ ${index+1} מתוך ${files.length} נטען ונבדק…`:'הקובץ נטען ונבדק…';
    try{
      if(problem(file))throw Error(problem(file));
      const response=await fetch('/comics/upload?name='+encodeURIComponent(file.name),{method:'POST',headers:{'X-UI-Token':token},body:file});
      if(!response.ok)throw Error(ERRORS[(await response.json()).code]||'טעינת הקובץ לא הושלמה.');
    }catch(error){failed.push((files.length>1?file.name+': ':'')+(error instanceof TypeError?'טעינת הקובץ נקטעה. נסו שוב.':error.message))}
  }
  $('comic-choose').disabled=false;line.hidden=true;
  await load();
  if(failed.length)showError(Error(failed.join(' ')));
};

// ---- viewing and downloading
async function download(comic,format){
  clearError();
  const blob=await (await call('/comics/download',{id:comic.id,format})).blob(),link=el('a');
  link.href=URL.createObjectURL(blob);link.download=`${comic.title}-he.${format}`;link.click();
  setTimeout(()=>URL.revokeObjectURL(link.href),60000);
}
function fillPages(comic){
  const picker=$('viewer-page');
  if(picker.dataset.pages!==comic.done.join()){
    picker.dataset.pages=comic.done.join();
    picker.replaceChildren(...comic.done.map(n=>{const option=el('option','',String(n));option.value=n;return option}));
    if(viewer.page)picker.value=viewer.page;
  }
  $('viewer-prev').disabled=picker.selectedIndex<=0;$('viewer-next').disabled=picker.selectedIndex>=picker.options.length-1;
}
async function openViewer(comic){
  viewer.id=comic.id;viewer.page=comic.done[0];$('viewer-page').dataset.pages='';
  $('viewer-title').textContent=comic.title;$('viewer').hidden=false;fillPages(comic);
  $('viewer').scrollIntoView();$('viewer-title').focus({preventScroll:true});
  await showPage();
}
function closeViewer(){viewer.id=null;viewer.request++;$('viewer').hidden=true;releaseImages()}
function releaseImages(){viewer.urls.forEach(url=>URL.revokeObjectURL(url));viewer.urls=[];$('page-translated').removeAttribute('src');$('page-original').removeAttribute('src')}
async function showPage(){
  const mine=++viewer.request,id=viewer.id,page=viewer.page;
  fillPages(state.comics.find(comic=>comic.id===id));
  const image=async original=>(await call('/comics/image',{id,page,original})).blob();
  const [translated,original,texts]=await Promise.all([image(false),image(true),request('/comics/page',{id,page})]);
  if(mine!==viewer.request)return;       // another page was chosen meanwhile
  releaseImages();
  viewer.urls=[translated,original].map(blob=>URL.createObjectURL(blob));
  $('page-translated').src=viewer.urls[0];$('page-translated').alt=`עמוד ${page}, תרגום`;
  $('page-original').src=viewer.urls[1];$('page-original').alt=`עמוד ${page}, מקור`;
  $('page-texts').replaceChildren(...(texts.texts.length?texts.texts.map(text=>{
    const row=el('li'),target=el('span','',text.as_drawn?'':text.target),source=el('span','source',text.source);
    target.dir='auto';source.dir='auto';row.append(target,source);
    if(text.as_drawn)row.append(el('span','mark','נשאר כמו בציור'));
    else if(text.overflow)row.append(el('span','mark','הטקסט ארוך מהבלון; כדאי לבדוק אותו'));
    return row}):[el('li','','אין טקסט בעמוד הזה.')]));
}
function turn(step){const picker=$('viewer-page'),index=picker.selectedIndex+step;if(index<0||index>=picker.options.length)return;
  picker.selectedIndex=index;picker.onchange()}
$('viewer-page').onchange=()=>{viewer.page=Number($('viewer-page').value);showPage().catch(showError)};
$('viewer-prev').onclick=()=>turn(-1);$('viewer-next').onclick=()=>turn(1);$('viewer-close').onclick=closeViewer;
window.addEventListener('openai-account',load);
window.addEventListener('focus',load);      // a key may have been added in the main window
load();
