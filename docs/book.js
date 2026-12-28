const $=s=>document.querySelector(s),all=s=>Array.from(document.querySelectorAll(s))
const id=document.body.dataset.day,mode=document.documentElement.dataset
function get(k){try{return localStorage.getItem('rf-'+k)}catch{return null}}
function set(k,v){try{localStorage.setItem('rf-'+k,v)}catch{}}
$('#theme').onclick=()=>{mode.mode=mode.mode==='dark'?'light':'dark';set('mode',mode.mode)}
function toggleMenu(on){document.body.classList.toggle('opened',on);$('#menu').setAttribute('aria-expanded',on)}
$('#menu').onclick=()=>toggleMenu(!document.body.classList.contains('opened'))
$('#shade').onclick=()=>toggleMenu(false)
all('nav a').forEach(a=>a.onclick=()=>toggleMenu(false))
function progress(){
 let done=0
 for(const a of all('nav a')){
   const v=get('done-'+a.dataset.day)==='1'
   if(v)done++
   a.classList.toggle('done',v)
 }
 $('progress').value=done
 $('#done').textContent=done+' / '+document.body.dataset.count
 if($('.complete')){
  let v=get('done-'+id)==='1'
  $('.complete').setAttribute('aria-pressed',v)
  $('.complete').textContent=v?'✓ Lesson complete':'Mark lesson complete'
 }
}
if($('.complete'))$('.complete').onclick=()=>{set('done-'+id,get('done-'+id)==='1'?'0':'1');progress()}
progress()
all('.check input').forEach((x,i)=>{let k='check-'+id+'-'+i;x.checked=get(k)==='1';x.onchange=()=>set(k,x.checked?'1':'0')})
window.addEventListener('storage',progress)
all('.copy').forEach(b=>b.onclick=async()=>{try{await navigator.clipboard.writeText(b.nextElementSibling.textContent);b.textContent='Copied'}catch{window.getSelection().selectAllChildren(b.nextElementSibling);b.textContent='Selected'}setTimeout(()=>b.textContent='Copy',1600)})
const dialog=$('dialog'),field=$('dialog input')
function results(){
 const box=$('#results'),q=field.value.trim().toLowerCase()
 box.replaceChildren()
 const lines=entries.filter(([t,l,x,i])=>q?q.split(/\s+/).every(word=>(t+' '+x+' day '+i).toLowerCase().includes(word)):!l.includes('#'))
 lines.sort((a,b)=>Number(b[0].toLowerCase().includes(q))-Number(a[0].toLowerCase().includes(q)))
 for(const [t,l,x,i] of lines){
   const a=document.createElement('a'),sub=document.createElement('small')
   a.href=l;a.textContent=t;sub.textContent='Day '+i+' · '+entries.find(k=>k[3]===i)[0]
   a.append(sub);a.onclick=()=>dialog.close();box.append(a)
 }
 if(!lines.length)box.textContent='No results. Try a shorter search.'
}
$('#search').onclick=()=>{toggleMenu(false);field.value='';results();dialog.showModal();field.focus()}
field.oninput=results
$('dialog button').onclick=()=>dialog.close()
dialog.onclick=e=>{if(e.target===dialog)dialog.close()}
document.addEventListener('keydown',e=>{
 if(e.key==='Escape') toggleMenu(false)
 if(e.key==='Enter'&&field===document.activeElement)$('#results a')?.click()
 if((e.key==='/'||(e.key==='k'&&(e.ctrlKey||e.metaKey)))&&!dialog.open){e.preventDefault();$('#search').click()}
})
const links=all('.toc a'),heads=links.map(a=>document.getElementById(a.hash.slice(1)))
function active(){let i=heads.findLastIndex(h=>h.getBoundingClientRect().top<=130);links.forEach((a,j)=>a.classList.toggle('current',j===Math.max(0,i)))}
window.addEventListener('scroll',active,{passive:true});active()
all('.local a').forEach(a=>a.onclick=()=>$('.local').open=false)
