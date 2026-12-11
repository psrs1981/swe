const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const view=$('#view'),board=$('#board'),zones=$$('.zone'),hub=$('.hub'),B=document.body;
let cam={x:0,y:0,s:.3},anim=0,at=0,t0=Date.now(),curZone;
// teaching order: timetable, then each class heading followed by its steps
const stops=[hub];zones.forEach(z=>{stops.push(z.querySelector('.zh'),...z.querySelectorAll('.card'))});
const COLW=1250,GAPX=260,TOP=220;

function layout(){
 if(B.classList.contains('read'))return;
 hub.style.left='0px';hub.style.top='0px';
 const y=hub.offsetHeight+TOP;let h=0;
 zones.forEach((z,i)=>{z.style.left=i*(COLW+GAPX)+'px';z.style.top=y+'px';h=Math.max(h,z.offsetHeight)});
 board.style.width=(zones.length*(COLW+GAPX)-GAPX)+'px';board.style.height=(y+h)+'px';
}
function apply(){B.classList.toggle('far',cam.s<.16&&!B.classList.contains('read'));board.style.transform=`translate(${cam.x}px,${cam.y}px) scale(${cam.s})`}
function box(el){const r=el.getBoundingClientRect(),b=board.getBoundingClientRect();
 return{x:(r.left-b.left)/cam.s,y:(r.top-b.top)/cam.s,w:r.width/cam.s,h:r.height/cam.s}}
const SW=58,SC=['#3b82f6','#14b8a6','#f59e0b','#ec4899','#8b5cf6','#22c55e','#ef4444','#06b6d4','#6366f1','#f97316','#84cc16','#d946ef'];
function room(){const side=B.classList.contains('script')&&innerWidth>800?360:0,sp=!B.classList.contains('read')&&innerWidth>900?SW:0;return{w:innerWidth-side-sp-16,h:innerHeight-140,x:sp+8,y:60}}
function move(to,ms){
 if(!ms){anim++;Object.assign(cam,to);apply();return}
 const from={...cam},start=performance.now(),id=++anim;
 const mid=c=>[(innerWidth/2-c.x)/c.s,(innerHeight/2-c.y)/c.s],a=mid(from),b=mid(to);
 (function f(now){if(id!==anim)return;let t=Math.max(0,Math.min(1,(now-start)/ms));t=t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
  cam.s=from.s*Math.pow(to.s/from.s,t);cam.x=innerWidth/2-(a[0]+(b[0]-a[0])*t)*cam.s;cam.y=innerHeight/2-(a[1]+(b[1]-a[1])*t)*cam.s;
  apply();if(t<1)requestAnimationFrame(f)})(start);
}
// show an element at readable size: fit the width, start at its top
function frame(el,ms,max=1.1){const r=box(el),v=room(),s=Math.min(v.w/r.w,max);
 const y=r.h*s<v.h?v.y+(v.h-r.h*s)/2:v.y;
 move({s,x:v.x+(v.w-r.w*s)/2-r.x*s,y:y-r.y*s},ms)}
// left panel: the steps of the class that is open (or the class list on the timetable)
function steps(){const el=stops[at],z=el.closest('.zone'),P=$('#steps');let h='';
 if(!z){h=''}
 else{const c0=z.style.getPropertyValue('--c');h='';
  h+=[...z.querySelectorAll('.card')].map((c,k)=>{const t=c.querySelector('.ct'),b=t&&t.querySelector('i'),txt=t?[...t.childNodes].filter(n=>n!==b).map(n=>n.textContent).join('').trim():'';
   return `<button class="stp${c===el?' on':''}" style="--c:${SC[k%SC.length]}" data-i="${stops.indexOf(c)}" title="${(b?b.textContent:'Step '+(k+1))+': '+txt.replace(/"/g,'&quot;')}">S${(b?b.textContent:'Step '+(k+1)).replace(/\D+/g,'')}</button>`}).join('')}
 P.innerHTML=h;const on=P.querySelector('.on');if(on)on.scrollIntoView({block:'nearest'})}
function mark(){const el=stops[at];$$('.card.focus').forEach(c=>c.classList.remove('focus'));
 if(el.classList.contains('card'))el.classList.add('focus');
 const z=el.closest('.zone');$$('#bar .cls button').forEach((b,i)=>b.classList.toggle('on',!!z&&i==z.dataset.n));
 const s=el.querySelector('.say');$('#panel').innerHTML='<b>🗣 What to say</b><br><br>'+(s?s.innerHTML:'This is the timetable. Teach Class 1 to Class 9 in order. Press Next to begin.');
 $('#pos').textContent=el.dataset.where||'';steps()}
function go(i,ms=600){at=Math.max(0,Math.min(stops.length-1,i));mark();
 // each class has its own timer: it restarts from 0:00 whenever a different class (or the timetable) is opened
 const zn=stops[at].closest('.zone');if(zn!==curZone){curZone=zn;t0=Date.now()}
 const el=stops[at];
 if(B.classList.contains('read'))return el.scrollIntoView({behavior:'smooth',block:'start'});
 frame(el,ms,1.1)}
// Next first scrolls to the rest of a long card, then moves on
function step(d){
 if(!B.classList.contains('read')&&at){const r=box(stops[at]),v=room(),top=cam.y+r.y*cam.s,bottom=top+r.h*cam.s,visible=bottom>0&&top<innerHeight;
  if(visible&&d>0&&bottom>v.y+v.h+8){const dy=Math.min(v.h*.8,bottom-(v.y+v.h)+20);return move({s:cam.s,x:cam.x,y:cam.y-dy},400)}
  if(visible&&d<0&&top<v.y-8){const dy=Math.min(v.h*.8,v.y-top);return move({s:cam.s,x:cam.x,y:cam.y+dy},400)}}
 go(at+d)}
function goZone(n){go(stops.indexOf(zones[n-1].querySelector('.zh')))}
function home(){go(0)}
function overview(){if(B.classList.contains('read'))return;const v=room(),w=board.offsetWidth,h=board.offsetHeight,s=Math.min(v.w/w,v.h/h);
 move({s,x:v.x+(v.w-w*s)/2,y:v.y+(v.h-h*s)/2},600)}
function zoomAt(f,px,py){anim++;const s=Math.max(.04,Math.min(3,cam.s*f)),k=s/cam.s;cam.x=px-(px-cam.x)*k;cam.y=py-(py-cam.y)*k;cam.s=s;apply()}
function zoomBy(f){zoomAt(f,innerWidth/2,innerHeight/2)}

view.addEventListener('wheel',e=>{if(B.classList.contains('read'))return;e.preventDefault();
 if(e.ctrlKey||e.metaKey)return zoomAt(Math.exp(-e.deltaY*.004),e.clientX,e.clientY);
 anim++;if(e.shiftKey)cam.x-=e.deltaY||e.deltaX;else{cam.x-=e.deltaX;cam.y-=e.deltaY}apply()},{passive:false});
const P=new Map();let moved=0,pinch=0;
view.addEventListener('pointerdown',e=>{if(B.classList.contains('read')||e.target.closest('a'))return;P.set(e.pointerId,[e.clientX,e.clientY]);if(P.size==1)moved=0;pinch=0});
addEventListener('pointermove',e=>{const p=P.get(e.pointerId);if(!p)return;const dx=e.clientX-p[0],dy=e.clientY-p[1];P.set(e.pointerId,[e.clientX,e.clientY]);
 if(P.size==2){const[a,b]=[...P.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(pinch)zoomAt(d/pinch,(a[0]+b[0])/2,(a[1]+b[1])/2);pinch=d;moved=99;return}
 moved+=Math.abs(dx)+Math.abs(dy);if(moved>5){anim++;view.classList.add('drag');cam.x+=dx;cam.y+=dy;apply()}});
const up=e=>{P.delete(e.pointerId);view.classList.remove('drag')};addEventListener('pointerup',up);addEventListener('pointercancel',up);
view.addEventListener('click',e=>{if(moved>5)return;
 const n=e.target.closest('.node');if(n)return goZone(+n.dataset.zone);
 const l=e.target.closest('.zlabel');if(l)return goZone(+l.parentNode.dataset.n);
 if(e.target.closest('details,a'))return;
 const c=e.target.closest('.card,.zh');if(c&&!c.classList.contains('focus'))go(stops.indexOf(c))});

function script(){B.classList.toggle('script');if(!B.classList.contains('read'))go(at)}
function answers(){const el=stops[at],scope=el.querySelector('details')?el:document,d=[...scope.querySelectorAll('details')],o=!d.every(x=>x.open);d.forEach(x=>x.open=o)}
function detail(){B.classList.toggle('brief');if(!B.classList.contains('read')){layout();go(at,0)}}
function read(){const r=!B.classList.contains('read');B.classList.toggle('read',r);B.classList.remove('script');
 if(r){setTimeout(()=>stops[at].scrollIntoView(),30)}else{scrollTo(0,0);layout();go(at,0)}}
// export to PDF: switch to the reading layout, open the print dialog (choose "Save as PDF"), then return to the board
let pdfFlip=0;
function pdf(){if(!B.classList.contains('read')){pdfFlip=1;read()}setTimeout(()=>print(),400)}
addEventListener('afterprint',()=>{if(pdfFlip){pdfFlip=0;read()}});
function full(){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}
function timer(){t0=Date.now();tick()}
// timer button: elapsed time | current date and time | total class time
function tick(){const e=Math.floor((Date.now()-t0)/1000),d=new Date().toLocaleString('en-GB',{weekday:'short',day:'numeric',month:'short',year:'numeric'});
 $('#clock').textContent='⏱ '+Math.floor(e/60)+':'+String(e%60).padStart(2,'0')+'  |  '+d+'  |  30:00'}
tick();setInterval(tick,500);
$('#steps').addEventListener('click',e=>{const b=e.target.closest('.stp');if(!b)return;if(b.dataset.z)goZone(+b.dataset.z);else go(+b.dataset.i)});
addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey)return;const k=e.key.toLowerCase();
 if(k==='n')script();if(k==='a')answers();if(k==='f')full();if(k==='r')read();if(k==='d')detail();
 if(B.classList.contains('read'))return;
 if(['arrowright','pagedown',' '].includes(k)){e.preventDefault();step(1)}
 if(['arrowleft','pageup'].includes(k)){e.preventDefault();step(-1)}
 if(k==='arrowup'){anim++;cam.y+=140;apply()}if(k==='arrowdown'){anim++;cam.y-=140;apply()}
 if(k==='+'||k==='=')zoomBy(1.25);if(k==='-')zoomBy(.8);if(k==='escape'||k==='home')home()});
let relay=0;document.addEventListener('toggle',()=>{clearTimeout(relay);relay=setTimeout(layout,30)},true);
addEventListener('resize',()=>{if(!B.classList.contains('read'))go(at,0)});
addEventListener('beforeprint',()=>{B.classList.add('read');$$('details').forEach(d=>d.open=true)});
addEventListener('load',()=>{setTimeout(()=>{const h=$('#help');if(h)h.remove()},9000);
 zones.forEach(z=>{const l=document.createElement('div');l.className='zlabel';l.innerHTML='<b>'+z.dataset.n+'</b><span>'+z.querySelector('h2').textContent+'</span>';z.append(l)});
 layout();const n=parseInt(location.hash.slice(1));
 go(n>0&&n<stops.length?n:0,0);
 // fonts and images settle after load and change heights: frame again exactly like the home button does, unless the user already moved
 const a0=anim;const again=()=>{if(anim!==a0)return;layout();go(at,0);anim=a0};
 setTimeout(again,150);setTimeout(again,700);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(again);
 if(location.search==='?map')setTimeout(()=>{const v=room(),w=board.offsetWidth,h=board.offsetHeight,s=Math.min(v.w/w,v.h/h);move({s,x:v.x+(v.w-w*s)/2,y:v.y+(v.h-h*s)/2},0)},0)});
