{
const D=document,$=(s,r=D)=>r.querySelector(s),$$=(s,r=D)=>[...r.querySelectorAll(s)];
const calm=D.documentElement.classList.contains('calm'),clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),span=(p,a,b)=>clamp((p-a)/(b-a)),mix=(a,b,t)=>a+(b-a)*t,ease=t=>t*t*(3-2*t);
const base=D.documentElement.dataset.base||'',rtl=D.documentElement.dir==='rtl',S=rtl?-1:1;/* S flips sideways movement for Arabic */
const W=rtl?{one:'الصفحة ',two:'الصفحتان ',and:' و',of:' من ',n:'الاسم',p:'الهاتف',e:'البريد الإلكتروني',wait:'جارٍ الإرسال…',no:'تعذّر إرسال الرسالة من هنا.',mail:'أرسلها من تطبيق البريد',opens:'رسالتك جاهزة في تطبيق البريد لديك، اضغط إرسال هناك. لم يفتح؟'}:{one:'',two:'',and:'–',of:' of ',n:'Name',p:'Phone',e:'Email',wait:'Sending…',no:'The message could not be sent from here.',mail:'Send it from your email app',opens:'Your message is ready in your email app. Press send there. Did it not open?'};

/* menu */
const top=$('.top'),burger=$('.burger');
burger?.addEventListener('click',()=>{const o=top.classList.toggle('open');burger.setAttribute('aria-expanded',o);D.body.style.overflow=o?'hidden':''});
const drop=$('.nav details');
D.addEventListener('click',e=>{if(drop?.open&&!drop.contains(e.target))drop.open=false});
D.addEventListener('keydown',e=>{if(e.key!=='Escape')return;if(drop)drop.open=false;if(top.classList.contains('open')){burger.click();burger.focus()}});
matchMedia('(min-width:1021px)').addEventListener('change',e=>{if(e.matches&&top.classList.contains('open'))burger.click()});

/* reveal on enter */
const seen=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');seen.unobserve(e.target)}}),{rootMargin:'0px 0px -10% 0px'});
$$('[data-r]').forEach(e=>seen.observe(e));

/* display settings: light or dark, text size, animations; remembered from page to page */
const R=D.documentElement,aa=$('#aa'),panel=$('#panel'),dusk=matchMedia('(prefers-color-scheme:dark)'),kept=k=>{try{return localStorage.getItem(k)||''}catch{return''}};
const apply={
  theme(v){const n=v==='dark'||v!=='light'&&dusk.matches;R.classList.toggle('night',n);$('meta[name=theme-color]').content=n?'#10160d':'#ffffff';R.dispatchEvent(new Event('theme'))},
  size(v){R.classList.remove('size0','size2','size3');if(v&&v!=='1')R.classList.add('size'+v);dispatchEvent(new Event('resize'))},
  still(v){R.classList.toggle('paused',!!v);R.dispatchEvent(new Event('motion'));$$('video[data-src]').forEach(m=>v?m.pause():m.seen&&m.play().catch(()=>{}))}};
if(aa){const now={theme:kept('theme')||'auto',size:kept('size')||'1',still:kept('still')},mark=()=>$$('.seg button',panel).forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===now[b.parentNode.dataset.k])),open=v=>{panel.hidden=!v;aa.setAttribute('aria-expanded',v)};mark();
  aa.addEventListener('click',()=>open(panel.hidden));D.addEventListener('click',e=>{if(!panel.hidden&&!e.target.closest('.set'))open(false)});D.addEventListener('keydown',e=>{if(e.key==='Escape'&&!panel.hidden){open(false);aa.focus()}});
  panel.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const k=b.parentNode.dataset.k,v=b.dataset.v;now[k]=v;try{v?localStorage.setItem(k,v):localStorage.removeItem(k)}catch{}apply[k](v);mark()});
  dusk.addEventListener('change',()=>apply.theme(now.theme))}

/* all products: search and range buttons */
const q=$('#q');
if(q){const C=$$('.card'),B=$$('[data-range][aria-pressed]'),none=$('.none'),out=$('#found');let range='';const plain=t=>t.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f\u064b-\u0652\u0640]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').replace(/[’']/g,''),T=C.map(c=>plain(c.dataset.q));
  const say=n=>rtl?(n===0?'':n===1?'منتج واحد':n===2?'منتجان':n<11?n+' منتجات':n+' منتجًا'):n===0?'':n+(n===1?' product':' products');
  const run=()=>{const w=plain(q.value).split(/\s+/).filter(Boolean);let n=0;C.forEach((c,i)=>{const ok=(!range||c.dataset.range===range)&&w.every(x=>T[i].includes(x));c.hidden=!ok;n+=ok});out.textContent=say(n);none.hidden=n>0};
  q.addEventListener('input',run);B.forEach(b=>b.addEventListener('click',()=>{range=b.dataset.range;B.forEach(x=>x.setAttribute('aria-pressed',x===b));run()}));run()}

/* "What are you cooking?" */
const cook=$('.cook');
if(cook){const T=$$('[role=tab]',cook),P=$$('.dish',cook);let at=0;const go=(i,focus)=>{i=(i+T.length)%T.length;if(i===at)return;at=i;T.forEach((t,k)=>{t.setAttribute('aria-selected',k===i);t.tabIndex=k===i?0:-1;P[k].classList.toggle('on',k===i)});cook.style.setProperty('--c',P[i].dataset.c);const b=T[i],c=b.parentNode;c.scrollTo({left:b.offsetLeft-c.offsetLeft-(c.clientWidth-b.offsetWidth)/2,behavior:calm?'auto':'smooth'});if(focus)b.focus();requestAnimationFrame(()=>P[i].dispatchEvent(new Event('shown')))};
  new IntersectionObserver((x,o)=>{if(x[x.length-1].isIntersecting){o.disconnect();$$('.dish img',cook).forEach(m=>m.loading='eager')}},{rootMargin:'900px'}).observe(cook);
  T.forEach((t,i)=>{t.addEventListener('click',()=>go(i));t.addEventListener('keydown',e=>{const d={ArrowRight:S,ArrowLeft:-S,ArrowDown:1,ArrowUp:-1}[e.key];if(d){e.preventDefault();go(at+d,true)}})});
  /* swipe the picture for the next dish */
  let x0=null,y0;cook.addEventListener('pointerdown',e=>{if(e.pointerType==='touch'&&e.target.closest('.pic')){x0=e.clientX;y0=e.clientY}});cook.addEventListener('pointercancel',()=>x0=null);cook.addEventListener('pointerup',e=>{if(x0===null)return;const x=e.clientX-x0,y=e.clientY-y0;x0=null;if(Math.abs(x)>60&&Math.abs(x)>Math.abs(y)*1.4)go(at+(x<0?1:-1)*S)})}

/* looping clips load and play only while on screen */
/* phones and data-saver get the lighter copy of a looping video */
const clip=v=>(Math.min(screen.width,screen.height)<=600||navigator.connection?.saveData)&&v.dataset.small||v.dataset.src;
const loops=new IntersectionObserver(es=>es.forEach(({target:v,isIntersecting:i})=>{v.seen=i;if(i&&!calm){if(!v.src)v.src=clip(v);if(!R.classList.contains('paused'))v.play().catch(()=>{})}else v.pause()}),{rootMargin:'150px'});
$$('video[data-src]').forEach(v=>{if(calm){v.src=clip(v);v.controls=true}loops.observe(v)});

/* films with sound */
$$('.film video').forEach(v=>v.controls=false);
$$('.film button').forEach(b=>b.addEventListener('click',()=>{const f=b.parentNode,v=$('video',f);f.classList.add('on');v.controls=true;v.play();v.focus()}));
$$('.yt button').forEach(b=>b.addEventListener('click',()=>{const f=D.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+b.dataset.id+'?autoplay=1&rel=0';f.title='United Flowers video';f.allow='autoplay; encrypted-media; fullscreen';f.allowFullscreen=true;b.parentNode.replaceChildren(f)}));

/* frame sequences drawn to canvas */
class Seq{
  constructor(cv,name,n,plain){Object.assign(this,{cv,name,n,plain,im:[],last:''});this.c=cv.getContext('2d');this.size();
    const go=new IntersectionObserver(e=>{if(e[0].isIntersecting){go.disconnect();this.load()}},{rootMargin:'150% 0px'});go.observe(cv)}
  size(){const r=this.cv.getBoundingClientRect(),d=Math.min(devicePixelRatio||1,1.75);this.w=r.width;this.h=r.height;this.cv.width=r.width*d;this.cv.height=r.height*d;this.c.setTransform(d,0,0,d,0,0);this.last='';this.kind??=r.width/r.height<.9?'p':'w'}
  async load(){const order=[],save=navigator.connection?.saveData;for(const s of save||calm?[8]:[8,4,2,1])for(let i=0;i<this.n;i+=s)if(!order.includes(i))order.push(i);if(calm)order.unshift(Math.floor(this.n*.7));
    const next=async()=>{while(order.length){const i=order.shift(),m=new Image;m.src=`${base}assets/seq/${this.name}-${this.kind}-${String(i+1).padStart(3,'0')}.webp`;try{await m.decode();this.im[i]=m;this.last='';kick()}catch{}}};
    for(let k=0;k<6;k++)next()}
  near(i){for(let d=0;d<this.n;d++){if(this.im[i-d])return this.im[i-d];if(this.im[i+d])return this.im[i+d]}}
  draw(f,open=1){const i=Math.round(clamp(f)*(this.n-1)),k=i+'|'+open.toFixed(4);if(k===this.last)return;const m=this.near(i);const{c,w,h}=this;c.clearRect(0,0,w,h);if(!m&&this.plain)return;this.last=m?k:'';
    let x=w/2,y=h/2,box=[0,0,w,h];c.save();
    if(open<1){const tall=w<=820,short=tall&&h<740;/* small phones: leave room for the words */const R0=tall?Math.min(w*.44,h*(short?.205:.24)):Math.min(w*.2,h*.36),t=open*open;const R=mix(R0,Math.hypot(w,h)*1.25,t);x=mix(tall?w*.5:rtl?w*.235:w*.765,w/2,ease(open));y=mix(tall?h*(short?.76:.72):h*.55,h*.42,ease(open));
      const p=new Path2D(`M0,${-R*1.08}C${R*.12},${-R*.62} ${R*.72},${-R*.14} ${R*.72},${R*.34}A${R*.72},${R*.72} 0 1 1 ${-R*.72},${R*.34}C${-R*.72},${-R*.14} ${-R*.12},${-R*.62} 0,${-R*1.08}Z`);
      c.translate(x,y);c.lineWidth=R0*.075;c.strokeStyle='#fff';c.stroke(p);c.fillStyle='#f29a1f';c.fill(p);c.clip(p);c.translate(-x,-y);box=[Math.max(0,x-R*.73),Math.max(0,y-R*1.09),Math.min(w,x+R*.73),Math.min(h,y+R*1.07)];y=mix(y,h/2,open)}
    if(m){const s=Math.max(Math.max(w/m.width,h/m.height)*mix(open<1?w>820?.68:.55:1,1,open),(box[2]-box[0])/m.width,(box[3]-box[1])/m.height);const dw=m.width*s,dh=m.height*s;/* never let the clip outrun the picture */x=Math.min(box[0]+dw/2,Math.max(box[2]-dw/2,x));y=Math.min(box[1]+dh/2,Math.max(box[3]-dh/2,y));c.drawImage(m,x-dw/2,y-dh/2,dw,dh)}
    c.restore()}
}

/* scroll scenes: each returns fn(progress) with progress eased per frame */
const scenes=[];
const pin=(el,fn)=>el&&scenes.push({el,fn,v:null,mode:'pin'}),pass=(el,fn)=>el&&scenes.push({el,fn,v:null,mode:'pass'});
const show=(e,o)=>{e.style.opacity=o;e.style.visibility=o>.01?'visible':'hidden'};
const window4=(p,a,b,f=.05)=>Math.min(a<=0?1:span(p,a,a+f),b>=1?1:1-span(p,b-f,b));

let pour,cut;const P=$('#pour');
if(P){pour=new Seq($('canvas',P),'pour',84);const hero=$('.hero',P),hint=$('.hint',P),caps=$$('.cap',P);
  if(calm)pour.still=()=>pour.draw(.7,0);
  else pin(P,p=>{pour.draw(span(p,.02,1),p>=.42?1:span(p,.02,.42));const o=1-span(p,.05,.17);show(hero,o);hero.style.transform=`translateY(${-90*(1-o)}px)`;hint.style.opacity=1-span(p,0,.05);
    show(caps[0],window4(p,.44,.7));show(caps[1],window4(p,.72,1))})}
const C=$('#cut');
if(C){cut=new Seq($('canvas',C),'cut',60,true);const st=$$('.steps>*',C),n=st.length;
  if(calm)cut.still=()=>cut.draw(.6);
  else pin(C,p=>{cut.draw(span(p,0,.92));st.forEach((s,i)=>{const o=window4(p,i/n,(i+1)/n,.06);show(s,o);s.style.transform=`translateY(${(p*n-i-.5)*-46}px)`})})}

const O=$('#oils');
if(O&&!calm){let rgb;const tint=()=>{const n=R.classList.contains('night');rgb=sl.map(s=>s.dataset.c.match(/\w\w/g).map((h,k)=>n?mix([16,22,13][k],parseInt(h,16),.24):parseInt(h,16)))};const tr=$('.track',O),sl=$$('.slide',O),stage=$('.stage',O),pip=$('.pips i',O),n=sl.length,im=sl.map(s=>$('img',s)),gh=sl.map(s=>$('.ghost',s));
  tint();R.addEventListener('theme',()=>{tint();scenes.forEach(s=>s.v=null);kick()});
  pin(O,p=>{const x=p*(n-1),i=Math.min(n-2,Math.floor(x)),raw=x-i,f=ease(ease(raw)),pos=i+f;tr.style.transform=`translate3d(${-pos*100*S}vw,0,0)`;stage.style.background=`rgb(${rgb[i].map((c,k)=>Math.round(mix(c,rgb[i+1][k],f)))})`;pip.style.transform=`scaleX(${p})`;
    for(let k=Math.max(0,i-1);k<Math.min(n,i+3);k++){const d=k-pos;if(im[k])im[k].style.transform=`translateX(${d*18*S}vw) rotate(${d*14*S}deg) scale(${1-Math.min(.35,Math.abs(d)*.35)})`;if(gh[k])gh[k].style.transform=`translateX(${d*-55*S}vw)`}});
  O.addEventListener('focusin',e=>{const k=sl.indexOf(e.target.closest('.slide'));if(k>=0&&e.target.matches(':focus-visible')){stage.scrollLeft=0;scrollTo(0,O.offsetTop+(O.offsetHeight-innerHeight)*k/(n-1))}})}

const F=$('#plant');
if(F&&!calm){const sh=$$('.shot',F),n=sh.length;pin(F,p=>sh.forEach((s,i)=>{const a=i/n,b=(i+1)/n;if(i)show(s,span(p,a-.025,a+.025));else s.style.visibility='visible';$('img',s).style.transform=`scale(${1.16-.16*span(p,a-.03,b)})`;const t=$('div',s);t.style.transform=`translateY(${(1-span(p,a-.02,a+.05))*(i?60:0)}px)`;t.style.opacity=i===n-1?1:1-span(p,b-.05,b-.01)}))}

const say=$('.say');
if(say){say.setAttribute('aria-label',say.textContent);say.innerHTML=say.textContent.trim().split(/\s+/).map(w=>`<span aria-hidden="true">${w}</span>`).join(' ');const w=$$('span',say);if(calm)w.forEach(s=>s.style.setProperty('--o',1));else pass(say,p=>w.forEach((s,i)=>s.style.setProperty('--o',span(p,.2+.36*i/w.length,.27+.36*i/w.length).toFixed(2))))}
if(!calm){
  $$('[data-p]').forEach(e=>pass(e,p=>e.style.setProperty('--p',(e.dataset.p==='half'?ease(span(p,.05,.5)):p).toFixed(4))));
  $$('.strip').forEach(e=>pass(e.parentNode,p=>e.style.transform=`translate3d(${-p*S*Math.max(0,e.offsetWidth-innerWidth)}px,0,0)`));
}
const ph=$('.phero');

let live=false;
function frame(){live=false;let busy=false;const vh=innerHeight,y=scrollY;
  D.documentElement.style.setProperty('--read',clamp(y/Math.max(1,D.documentElement.scrollHeight-vh)).toFixed(4));
  if(ph&&!calm)ph.style.setProperty('--y',clamp(y/vh).toFixed(4));
  for(const s of scenes){const r=s.el.getBoundingClientRect();const near=r.bottom>-vh&&r.top<2*vh;const t=s.mode==='pin'?clamp(-r.top/Math.max(1,r.height-vh)):clamp((vh-r.top)/(vh+r.height));
    if(!near&&s.v===t)continue;
    s.v=s.v===null||!near?t:Math.abs(t-s.v)<.0004?t:s.v+(t-s.v)*.16;if(s.v!==t)busy=true;s.fn(s.v)}
  pour?.still?.();cut?.still?.();if(busy)kick()}
function kick(){if(!live){live=true;requestAnimationFrame(frame)}}
addEventListener('scroll',kick,{passive:true});
let lastW=0;new ResizeObserver(()=>{pour?.size();cut?.size();kick()}).observe(D.documentElement);
if(pour)new ResizeObserver(()=>{pour.size();kick()}).observe(pour.cv);if(cut)new ResizeObserver(()=>{cut.size();kick()}).observe(cut.cv);kick();

/* gallery lightbox */
const box=$('dialog.box');
if(box){const all=$$('.gal button'),im=$('img',box);let k=0;const set=i=>{k=(i+all.length)%all.length;im.src=all[k].dataset.full;im.alt=$('img',all[k]).alt};
  all.forEach((b,i)=>b.addEventListener('click',()=>{set(i);box.showModal()}));$('.x',box).onclick=()=>box.close();$('.pv',box).onclick=()=>set(k-1);$('.nx',box).onclick=()=>set(k+1);
  box.addEventListener('click',e=>{if(e.target===box)box.close()});box.addEventListener('keydown',e=>{if(e.key==='ArrowRight')set(k+S);if(e.key==='ArrowLeft')set(k-S)})}

/* catalogue flip book */
const book=$('.book');
if(book){const L=$$('.leaf',book),out=$('#pg');let at=0;const paint=()=>{L.forEach((l,i)=>{l.classList.toggle('t',i<at);l.classList.toggle('s',i===at||i===at-1);l.style.zIndex=i<at?i:L.length-i;if(Math.abs(i-at)<3)$$('img[data-src]',l).forEach(m=>{m.src=m.dataset.src;m.removeAttribute('data-src')})});book.classList.toggle('first',at===0);book.classList.toggle('last',at===L.length);const a=at*2,b=a+1;out.textContent=(at===0?W.one+1:at===L.length?W.one+a:W.two+a+W.and+b)+W.of+L.length*2;$('#pv').disabled=at===0;$('#nx').disabled=at===L.length};
  const go=d=>{at=clamp(at+d,0,L.length);const l=L[d>0?at-1:at];paint();if(l){l.style.zIndex=99;setTimeout(()=>{paint();book.dispatchEvent(new Event('opened'))},900)}};
  /* swipe to turn on phones and tablets */
  let x0=null,y0,swiped=0;book.addEventListener('pointerdown',e=>{if(e.pointerType==='touch'&&e.isPrimary){x0=e.clientX;y0=e.clientY}});book.addEventListener('pointercancel',()=>x0=null);
  book.addEventListener('pointerup',e=>{if(x0===null)return;const x=e.clientX-x0,y=e.clientY-y0;x0=null;if(Math.abs(x)>45&&Math.abs(x)>Math.abs(y)*1.4){const d=x<0?1:-1;swiped=e.timeStamp;if(d>0?at<L.length:at>0)go(d)}});book.addEventListener('click',e=>{if(e.timeStamp-swiped<400)e.stopPropagation()},true);
  L.forEach((l,i)=>l.addEventListener('click',()=>go(i<at?-1:1)));$('#pv').onclick=()=>go(-1);$('#nx').onclick=()=>go(1);D.addEventListener('keydown',e=>{if(e.key==='ArrowRight'&&at<L.length)go(1);if(e.key==='ArrowLeft'&&at>0)go(-1)});paint()}

/* forms are sent by send.php; if the host cannot run it, offer the visitor's own email app with the message filled in */
$$('form[data-to]').forEach(f=>f.addEventListener('submit',async e=>{e.preventDefault();const b=$('.btn',f),out=$('output',f),v=n=>f.elements[n].value.trim();if(b.disabled)return;
  const mail=`mailto:${f.dataset.to}?subject=${encodeURIComponent(f.dataset.subject+' – '+v('your-name'))}&body=${encodeURIComponent(`${v('your-message')}\n\n${W.n}: ${v('your-name')}\n${W.p}: ${v('your-phone')}\n${W.e}: ${v('your-email')}`)}`,link=()=>{const a=D.createElement('a');a.className='go';a.textContent=W.mail;a.href=mail;out.append(' ',a)};
  if(f.dataset.way==='mail'){out.className='good';out.textContent=W.opens;link();location.href=mail;return}
  b.disabled=true;out.className='';out.textContent=W.wait;let r;
  try{const q=await fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}});r=await q.json()}catch{}
  b.disabled=false;if(typeof r?.message==='string'){out.textContent=r.message;out.className=r.ok?'good':'bad';if(r.ok)return f.reset();if(!r.failed)return}
  else{out.textContent=W.no;out.className='bad'}
  link()}));
}
