/* Products that come alive under the mouse. Each picture marked data-live is swapped, on first touch, for the same
   scene in layers (backdrop, shadow, packs, flowers, falling drop) and moved with springs. Pictures marked data-hop
   are single cut-outs that hop and tilt. Nothing extra is downloaded until someone points at a product. */
{
const D=document,root=D.documentElement;
if(!root.classList.contains('calm')){
const base=(root.dataset.base||'')+'assets/live/',mouse=matchMedia('(hover:hover) and (pointer:fine)').matches,clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),el=(c,p)=>{const e=D.createElement('div');e.className=c;p?.append(e);return e};
let map;const scenes=()=>map??=fetch(base+'live.json').then(r=>r.ok?r.json():Promise.reject()).catch(()=>{map=null;return{}});
const files={},pic=f=>files[f]??=new Promise(ok=>{const i=new Image;i.onload=()=>i.decode().then(()=>ok(1),()=>ok(1));i.onerror=()=>{delete files[f];ok(0)};i.src=base+f});
/* a spring: x follows to, with weight */
const spr=(k=120,c=13)=>({x:0,v:0,to:0,k,c}),step=(s,dt)=>{s.v+=((s.to-s.x)*s.k-s.v*s.c)*dt;s.x+=s.v*dt;return Math.abs(s.v)+Math.abs(s.to-s.x)};
const on=new Set;let raf=0,last=0;
const tick=t=>{const dt=Math.min(.033,(t-last)/1000||.016);last=t;for(const s of on)if(!s.frame(dt/2,t)&&!s.hot)on.delete(s);else s.frame(dt/2,t);raf=on.size?requestAnimationFrame(tick):0};
const run=s=>{on.add(s);if(!raf){last=performance.now();raf=requestAnimationFrame(tick)}};
const drops=(box,n,x,y,w,up=1)=>{for(let i=0;i<n;i++){const d=el('oil',box),a=(-90+(Math.random()-.5)*120)*Math.PI/180,p=(.5+Math.random()*.6)*w*up,dx=Math.cos(a)*p,dy=Math.sin(a)*p,s=w*(.055+Math.random()*.09);d.style.cssText=`position:absolute;margin:0;padding:0;grid-area:auto;left:${x}px;top:${y}px;width:${s}px;height:${s*1.42}px`;
  const turn=dx/w*70,q=[];for(let k=0;k<=12;k++){const t=k/12;q.push({transform:`translate(-50%,-50%) translate(${dx*t}px,${dy*2.1*t+w*1.75*t*t}px) rotate(${turn*(1-t*1.6)}deg) scale(${Math.min(1,t*5)*(1-.25*t)})`,opacity:t<.78?1:1-(t-.78)/.22})}
  d.animate(q,{duration:900+Math.random()*500,delay:i*28,easing:'linear',fill:'both'}).onfinish=()=>d.remove()}};

/* ---------- a scene in layers ---------- */
class Scene{
  constructor(host,im,name){Object.assign(this,{host,im,name,hot:false,px:0,py:0})}
  async load(){const j=(await scenes())[this.name];if(!j)return;const bg=this.host.dataset?.bg||j.bg,need=[bg,...(j.sh?[j.sh]:[]),...j.l.map(l=>l.f)];const ok=await Promise.all(need.map(pic));if(ok.includes(0)){this.busy=null;return}this.build(j,bg);return this.ready=true}
  build(j,bg){this.R=j.r;const w=this.win=el('live-w'),s=this.set=el('live-s',w);this.bg=el('live-b',s);this.bg.style.backgroundImage=`url(${base+bg})`;if(j.sh){this.sh=el('live-b live-sh',s);this.sh.style.backgroundImage=`url(${base+j.sh})`}
    this.parts=j.l.map((l,i)=>{const e=el('live-'+l.k,s);e.style.cssText=`left:${l.x*100}%;top:${l.y*100}%;width:${l.w*100}%;height:${l.h*100}%;background-image:url(${base+l.f})`+(l.cx!==undefined?`;transform-origin:${(l.cx-l.x)/l.w*100}% ${(l.cy-l.y)/l.h*100}%`:'');
      const o={...l,e,n:i,lift:spr(150,11),rx:spr(90,11),ry:spr(80,10),rz:spr(110,7),spin:spr(30,8),a:0};if(l.k==='pack'){o.gl=el('live-g',e);o.gl.style.webkitMaskImage=o.gl.style.maskImage=`url(${base+l.f})`}return o});
    this.packs=this.parts.filter(p=>p.k==='pack');this.zoom=spr(60,12);this.sx=spr(60,12);this.sy=spr(60,12);this.im?this.im.after(w):this.host.append(w);this.fit()}
  /* line the layers up with the still picture, however it is cropped */
  fit(){const h=this.host,i=this.im;let x=0,y=0,w=h.clientWidth,H=h.clientHeight;if(i){x=i.offsetLeft;y=i.offsetTop;w=i.offsetWidth;H=i.offsetHeight}const cut=+(i?.dataset.cut||0),R=this.R;let sw=w,sh=w*R,sx=0,sy=-cut*sh;
    if(i&&!cut){const f=getComputedStyle(i),[a,b]=f.objectPosition.split(' ').map(parseFloat);if(f.objectFit==='cover'){const k=Math.max(w,H/R);sw=k;sh=k*R;sx=(w-sw)*a/100;sy=(H-sh)*b/100}}
    this.win.style.cssText=`left:${x}px;top:${y}px;width:${w}px;height:${H}px`;this.set.style.cssText=`left:${sx}px;top:${sy}px;width:${sw}px;height:${sh}px`;this.w=sw;this.h=sh}
  async enter(){this.want=true;if(!this.ready&&!(this.busy??=this.load(),await this.busy))return;if(!this.want)return;this.fit();if(this.hot)return;this.hot=true;this.zoom.to=1;
    this.packs.forEach((p,i)=>setTimeout(()=>{if(!this.hot)return;p.lift.v+=6.5;p.rz.v+=(i%2?-1:1)*70;p.lift.to=1},i*90));this.parts.forEach(p=>{if(p.k==='sun')p.spin.to=1;if(p.k==='drop')p.t=0});
    const m=this.packs.at(-1);if(m)setTimeout(()=>this.hot&&drops(this.set,16,(m.x+m.w/2)*this.w,(m.y+m.h*.22)*this.h,this.w*.44),70);run(this)}
  leave(){this.want=this.hot=false;if(!this.ready)return;this.px=this.py=0;this.zoom.to=0;this.parts.forEach(p=>{p.lift.to=0;p.spin.to=0})}
  move(e){const r=this.win?.getBoundingClientRect();if(!r)return;this.px=clamp((e.clientX-r.left)/r.width*2-1,-1,1);this.py=clamp((e.clientY-r.top)/r.height*2-1,-1,1)}
  frame(dt,t){let E=0;this.sx.to=-this.px;this.sy.to=-this.py;E+=step(this.zoom,dt)+step(this.sx,dt)+step(this.sy,dt);const z=1+.022*this.zoom.x;this.bg.style.transform=`translate3d(${this.sx.x*.7}%,${this.sy.x*.4}%,0) scale(${z})`;let up=0;
    for(const p of this.parts){
      if(p.k==='pack'){p.ry.to=this.hot?this.px*17:0;p.rx.to=this.hot?-this.py*7:0;E+=step(p.lift,dt)+step(p.ry,dt)/20+step(p.rx,dt)/20+step(p.rz,dt)/20;const bob=this.hot?Math.sin(t/620+p.n*1.3)*.09*p.lift.x:0,l=p.lift.x+bob,near=.6+p.n*.35;up=Math.max(up,l);
        p.e.style.transform=`translate3d(${this.px*near*.9}%,${-l*5.2}%,0) rotateX(${p.rx.x}deg) rotateY(${p.ry.x}deg) rotateZ(${p.rz.x}deg) scale(${1+.028*l})`;p.gl.style.opacity=clamp(p.lift.x,0,1);p.gl.style.backgroundPosition=`${50-p.ry.x*4.2-Math.sin(t/900)*10}% 0`}
      else if(p.k==='sun'){E+=step(p.spin,dt);const full=p.face>.88;p.a+=p.spin.x*(full?26:0)*dt;p.e.style.transform=`translate3d(${-this.sx.x*(1+p.n*.3)}%,${-p.spin.x*2}%,0) rotate(${full?p.a:Math.sin(t/700+p.n)*7*p.spin.x}deg) scale(${1+.07*p.spin.x})`}
      else{/* the drop falls, rests out of sight for a moment, and forms again */
        if(this.hot||p.t>0){p.t=(p.t||0)+dt;const T=p.t%2.6,f=(.80-p.cy)*this.h;let y=0,s=1,q=1,o=1;if(T<.62){y=f*(T/.62)**2;q=1+.16*(T/.62);s=1-.10*(T/.62)}else if(T<.9){if(!p.hit){p.hit=1;this.ring(p)}o=0;y=f}else{p.hit=0;const g=clamp((T-.9)/.9,0,1);s=q=1-Math.pow(1-g,3)*Math.cos(g*7);y=-(1-g)*.03*this.h}
          p.e.style.transform=`translate3d(0,${y}px,0) scale(${s},${q})`;p.e.style.opacity=o;if(!this.hot&&T>2.2){p.t=0;p.e.style.transform='';p.e.style.opacity=1}else E+=1}}
    }
    if(this.sh){this.sh.style.opacity=clamp(1-.42*up,.3,1.05);this.sh.style.transform=`scale(${1+.012*up})`}
    return E>.02}
  ring(p){const r=el('ring',this.set),w=this.w*.42;r.style.cssText=`left:${p.cx*this.w}px;top:${.815*this.h}px;width:${w}px;height:${w*.3}px`;r.animate([{transform:'translate(-50%,-50%) scale(.08)',opacity:.95},{transform:'translate(-50%,-50%) scale(1)',opacity:0}],{duration:800,easing:'cubic-bezier(.1,.6,.3,1)'}).onfinish=()=>r.remove();drops(this.set,6,p.cx*this.w,.80*this.h,this.w*.2)}
}
/* ---------- a single cut-out ---------- */
class Hop{
  constructor(host,im){Object.assign(this,{host,im,hot:false,px:0,py:0,lift:spr(150,10),rx:spr(90,11),ry:spr(80,10),rz:spr(110,7)})}
  enter(){if(this.hot)return;this.hot=true;this.lift.to=1;this.lift.v+=7;this.rz.v+=95;if(this.im.dataset.hop==='big'){const a=this.host.getBoundingClientRect(),b=this.im.getBoundingClientRect();drops(this.host,13,b.left-a.left+b.width/2,b.top-a.top+b.height*.32,Math.min(b.width*1.3,b.height*.55))}run(this)}
  leave(){this.hot=false;this.px=this.py=0;this.lift.to=0}
  move(e){const r=this.im.getBoundingClientRect();this.px=clamp((e.clientX-r.left)/r.width*2-1,-1.3,1.3);this.py=clamp((e.clientY-r.top)/r.height*2-1,-1.3,1.3)}
  frame(dt,t){this.ry.to=this.px*16;this.rx.to=-this.py*8;const E=step(this.lift,dt)+(step(this.rx,dt)+step(this.ry,dt)+step(this.rz,dt))/20,l=this.lift.x+(this.hot?Math.sin(t/620)*.08:0),x=this.rx.x,y=this.ry.x,z=this.rz.x,a=Math.hypot(x,y,z);
    const s=this.im.style;s.translate=`0 ${-l*4.5}%`;s.scale=1+.045*l;s.rotate=a>.01?`${x/a} ${y/a} ${z/a} ${a}deg`:'none';if(E<.02&&!this.hot){s.translate=s.scale=s.rotate='';return false}return true}
}
const wire=(host,s,area=host)=>{
  if(mouse){area.addEventListener('pointerenter',e=>{s.move(e);s.enter()});area.addEventListener('pointermove',e=>s.move(e));area.addEventListener('pointerleave',()=>s.leave());
    /* fetch the layers a moment before they are needed */
    if(s.load)new IntersectionObserver((x,o)=>{if(x[0].isIntersecting){o.disconnect();(window.requestIdleCallback||setTimeout)(()=>scenes().then(m=>m[s.name]?.l.forEach(l=>pic(l.f))))}},{rootMargin:'0px'}).observe(host)}
  else if(!navigator.connection?.saveData)new IntersectionObserver((x,o)=>{if(x[0].isIntersecting){o.disconnect();setTimeout(()=>{s.enter();setTimeout(()=>s.leave(),2300)},250)}},{threshold:.8}).observe(host);
  area.addEventListener('focusin',e=>e.target.matches(':focus-visible')&&s.enter());area.addEventListener('focusout',()=>s.leave())};
D.querySelectorAll('img[data-live]').forEach(i=>{const h=i.closest('a,.pic')||i.parentNode;h.classList.add('is-live');wire(h,new Scene(h,i,i.dataset.wide&&innerWidth>820?i.dataset.wide:i.dataset.live))});
D.querySelectorAll('.lv').forEach(h=>{const s=new Scene(h,null,h.dataset.live),leaf=h.parentNode;if(mouse){leaf.addEventListener('pointerenter',e=>{if(leaf.classList.contains('t')&&leaf.classList.contains('s')){s.enter().then?.(()=>s.move(e))}});leaf.addEventListener('pointermove',e=>{s.move(e);if(!s.hot&&leaf.classList.contains('t')&&leaf.classList.contains('s'))s.enter()});leaf.addEventListener('pointerleave',()=>s.leave());leaf.addEventListener('click',()=>s.leave())}});
D.querySelectorAll('img[data-hop]').forEach(i=>{const h=i.closest('.slide,.phero>.wrap,.more a')||i.parentNode;wire(h,new Hop(h,i),i.dataset.hop==='big'?i:h)});
}}
