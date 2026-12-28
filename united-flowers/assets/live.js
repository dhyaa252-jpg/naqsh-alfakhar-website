/* Products that come alive under the mouse or a finger. Each picture marked data-live is swapped, on first touch, for the same
   scene in layers (backdrop, shadow, packs, flowers, falling drop) and moved with springs. Pictures marked data-hop
   are single cut-outs that hop and tilt. Layers are fetched only as a product comes near the screen. */
{
const D=document,root=D.documentElement;
if(!root.classList.contains('calm')){
const base=(root.dataset.base||'')+'assets/live/',clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),el=(c,p)=>{const e=D.createElement('div');e.className=c;p?.append(e);return e};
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

/* ---------- a scene in layers: pack, fg (stands in front), fly (tumbles), rest (rocks where it lies), cloud, sway, sun, spin, drop (falls) ---------- */
class Scene{
  constructor(host,im,name){Object.assign(this,{host,im,name,hot:false,px:0,py:0})}
  async load(){const j=(await scenes())[this.name];if(!j)return;const bg=this.host.dataset?.bg||j.bg,need=[bg,...(j.sh?[j.sh]:[]),...j.l.map(l=>l.f)];const ok=await Promise.all(need.map(pic));if(ok.includes(0)){this.busy=null;return}this.build(j,bg);return this.ready=true}
  build(j,bg){this.j=j;this.R=j.r;const w=this.win=el('live-w'),s=this.set=el('live-s',w);this.bg=el('live-b',s);this.bg.style.backgroundImage=`url(${base+bg})`;if(j.sh){this.sh=el('live-b live-sh',s);this.sh.style.backgroundImage=`url(${base+j.sh})`}
    this.parts=j.l.map((l,i)=>{const e=el('live-p live-'+l.k,s);e.style.cssText=`left:${l.x*100}%;top:${l.y*100}%;width:${l.w*100}%;height:${l.h*100}%;background-image:url(${base+l.f})`+(l.k==='sway'?';transform-origin:50% 100%':l.k==='fg'?';transform-origin:50% 100%':l.k==='rest'?';transform-origin:50% 94%':l.cx!==undefined?`;transform-origin:${(l.cx-l.x)/l.w*100}% ${(l.cy-l.y)/l.h*100}%`:'');
      const o={...l,e,n:i,lift:l.k==='fly'?spr(70+i%4*14,6.5):spr(150,11),rx:spr(90,11),ry:spr(80,10),rz:spr(110,7),spin:spr(30,8),a:0};if(l.k==='pack'){o.gl=el('live-g',e);o.gl.style.webkitMaskImage=o.gl.style.maskImage=`url(${base+l.f})`}return o});
    this.packs=this.parts.filter(p=>p.k==='pack');this.zoom=spr(60,12);this.sx=spr(60,12);this.sy=spr(60,12);this.im?this.im.after(w):this.host.append(w);this.fit()}
  /* line the layers up with the still picture, however it is cropped */
  fit(){const h=this.host,i=this.im;let x=0,y=0,w=h.clientWidth,H=h.clientHeight;if(i){x=i.offsetLeft;y=i.offsetTop;w=i.offsetWidth;H=i.offsetHeight}const cut=+(i?.dataset.cut||0),R=this.R;let sw=w,sh=w*R,sx=0,sy=-cut*sh;
    if(i&&!cut){const f=getComputedStyle(i),[a,b]=f.objectPosition.split(' ').map(parseFloat);if(f.objectFit==='cover'){const k=Math.max(w,H/R);sw=k;sh=k*R;sx=(w-sw)*a/100;sy=(H-sh)*b/100}}
    this.win.style.cssText=`left:${x}px;top:${y}px;width:${w}px;height:${H}px`;this.set.style.cssText=`left:${sx}px;top:${sy}px;width:${sw}px;height:${sh}px`;this.w=sw;this.h=sh;this.m=Math.min(sw,sh*.75)}
  async enter(){this.want=true;if(!this.ready&&!(this.busy??=this.load(),await this.busy))return;if(!this.want)return;this.fit();if(this.hot)return;this.hot=true;this.zoom.to=1;
    this.packs.forEach((p,i)=>setTimeout(()=>{if(!this.hot)return;p.lift.v+=6.5;p.rz.v+=(i%2?-1:1)*70;p.lift.to=1},i*90));this.parts.forEach(p=>{if(p.k!=='pack')p.spin.to=1;if(p.k==='fly')setTimeout(()=>{if(this.hot){p.lift.to=1;p.lift.v+=5}},40+p.n%6*45);if(p.k==='rest')setTimeout(()=>{p.lift.v+=7;p.rz.v+=(p.n%2?-1:1)*110},60+p.n%6*55);if(p.k==='drop')p.t=0});
    const m=this.packs.at(-1);if(m)setTimeout(()=>this.hot&&drops(this.set,16,(m.x+m.w/2)*this.w,(m.y+m.h*.22)*this.h,this.m*.44),70);run(this)}
  poke(e){if(!this.hot)return this.enter();this.parts.forEach((p,i)=>{if(p.k==='pack'||p.k==='fly'||p.k==='rest'){p.lift.v+=5.5;p.rz.v+=(i%2?-1:1)*60}});const r=this.win.getBoundingClientRect();drops(this.set,14,e.clientX-r.left-this.set.offsetLeft,e.clientY-r.top-this.set.offsetTop,this.m*.4)}
  leave(){this.want=this.hot=false;if(!this.ready)return;this.px=this.py=0;this.zoom.to=0;this.parts.forEach(p=>{p.lift.to=0;p.spin.to=0})}
  move(e){const r=this.win?.getBoundingClientRect();if(!r)return;this.px=clamp((e.clientX-r.left)/r.width*2-1,-1,1);this.py=clamp((e.clientY-r.top)/r.height*2-1,-1,1)}
  frame(dt,t){let E=0;if(this.auto&&this.hot){this.px=Math.sin(t/760)*.62;this.py=Math.cos(t/980)*.3}this.sx.to=-this.px;this.sy.to=-this.py;E+=step(this.zoom,dt)+step(this.sx,dt)+step(this.sy,dt);const z=1+.022*this.zoom.x;this.bg.style.transform=`translate3d(${this.sx.x*.7}%,${this.sy.x*.4}%,0) scale(${z})`;let up=0;
    for(const p of this.parts){
      if(p.k==='pack'){p.ry.to=this.hot?this.px*17:0;p.rx.to=this.hot?-this.py*7:0;E+=step(p.lift,dt)+step(p.ry,dt)/20+step(p.rx,dt)/20+step(p.rz,dt)/20;const bob=this.hot?Math.sin(t/620+p.n*1.3)*.09*p.lift.x:0,l=p.lift.x+bob,near=.6+p.n*.35;up=Math.max(up,l);
        p.e.style.transform=`translate3d(${this.px*near*.9}%,${-l*5.2}%,0) rotateX(${p.rx.x}deg) rotateY(${p.ry.x}deg) rotateZ(${p.rz.x}deg) scale(${1+.028*l})`;p.gl.style.opacity=clamp(p.lift.x,0,1);p.gl.style.backgroundPosition=`${50-p.ry.x*4.2-Math.sin(t/900)*10}% 0`}
      else if(p.k!=='drop'){E+=step(p.spin,dt);const u=this.w/100,v=p.spin.x,n=p.n,d=n%2?-1:1;let m;
        /* things cut off by the frame may only move outwards, or their cut edge would show */
        const rim=p.x<.004?-1:p.x+p.w>.996?1:0;
        if(p.k==='fg')m=`translate3d(${-this.sx.x*.7*u*v}px,0,0) scale(${1+.032*v})`;
        else if(p.k==='cloud')m=`translate3d(${(Math.sin(t/1700+n)*1.1+this.px*(.5+n%3*.4))*u*v}px,${Math.cos(t/1300+n*2)*.7*u*v}px,0) scale(${1+.09*v})`;
        else if(p.k==='sway')m=`rotate(${(Math.sin(t/900+n)*2.6+this.px*2)*v}deg) scale(${1+.02*v})`;
        else if(p.k==='rest'){E+=step(p.lift,dt)+step(p.rz,dt)/20;const l=Math.max(0,p.lift.x);m=`translate3d(0,${-l*1.1*u}px,0) rotate(${(Math.sin(t/430+n*1.9)*5+this.px*4)*v+p.rz.x}deg) scale(${1+.03*v},${1+.03*v-.02*Math.abs(p.lift.v)*.05})`}
        else if(p.k==='spin'){p.a+=v*24*d*dt;m=`rotate(${p.a}deg) scale(${1+.06*v})`}
        else if(p.k==='sun')m=`translate3d(${-this.sx.x*(1+n*.12)*u*.25}px,${-v*.6*u}px,0) rotate(${(Math.sin(t/700+n)*6+this.px*3)*v*(rim?.35:1)}deg) scale(${1+.07*v})`;
        else{E+=step(p.lift,dt);const l=p.lift.x,b=this.hot?Math.sin(t/560+n*1.7):0,h=Math.min(5.5,2.6+n%4)*1.25;m=`translate3d(${rim?rim*Math.abs(l)*1.2*u:(this.px*(.8+n%3*.7)+d*.5*l)*u}px,${-(l*h+b*.8*v)*u}px,0) rotate(${rim?0:d*(l*13+b*6*v)}deg) scale(${1+.05*l})`}
        p.e.style.transform=m}
      else{/* the drop falls, rests out of sight for a moment, and forms again */
        if(this.hot||p.t>0){p.t=(p.t||0)+dt;const T=p.t%2.6,f=((this.j.fall||.8)-p.cy)*this.h;let y=0,s=1,q=1,o=1;if(T<.62){y=f*(T/.62)**2;q=1+.16*(T/.62);s=1-.10*(T/.62)}else if(T<.9){if(!p.hit){p.hit=1;this.splash(p)}o=0;y=f}else{p.hit=0;const g=clamp((T-.9)/.9,0,1);s=q=1-Math.pow(1-g,3)*Math.cos(g*7);y=-(1-g)*.03*this.h}
          p.e.style.transform=`translate3d(0,${y}px,0) scale(${s},${q})`;p.e.style.opacity=o;if(!this.hot&&T>2.2){p.t=0;p.e.style.transform='';p.e.style.opacity=1}else E+=1}}
    }
    /* a hot pan spits */
    if(this.j.siz&&this.hot&&t>(this.next||0)){this.next=t+240+Math.random()*320;drops(this.set,2,(this.j.siz[0]+(Math.random()-.5)*this.j.siz[2])*this.w,this.j.siz[1]*this.h,this.m*.17)}
    if(this.sh){this.sh.style.opacity=clamp(1-.42*up,.3,1);this.sh.style.transform=`scale(${1+.012*up})`}
    return E>.02}
  splash(p){const y=this.j.fall||.8;drops(this.set,7,p.cx*this.w,y*this.h,this.m*.2);if(!this.j.ring)return;const r=el('ring',this.set),w=this.w*.42;r.style.cssText=`left:${p.cx*this.w}px;top:${(y+.012)*this.h}px;width:${w}px;height:${w*.3}px`;r.animate([{transform:'translate(-50%,-50%) scale(.08)',opacity:.95},{transform:'translate(-50%,-50%) scale(1)',opacity:0}],{duration:800,easing:'cubic-bezier(.1,.6,.3,1)'}).onfinish=()=>r.remove()}
}
/* ---------- a single cut-out ---------- */
class Hop{
  constructor(host,im){Object.assign(this,{host,im,hot:false,px:0,py:0,lift:spr(150,10),rx:spr(90,11),ry:spr(80,10),rz:spr(110,7)})}
  enter(){if(this.hot)return;this.hot=true;this.lift.to=1;this.lift.v+=7;this.rz.v+=95;if(this.im.dataset.hop==='big'){const a=this.host.getBoundingClientRect(),b=this.im.getBoundingClientRect();drops(this.host,13,b.left-a.left+b.width/2,b.top-a.top+b.height*.32,Math.min(b.width*1.3,b.height*.55))}run(this)}
  poke(){if(!this.hot)return this.enter();this.hot=false;this.enter()}
  leave(){this.hot=false;this.px=this.py=0;this.lift.to=0}
  move(e){const r=this.im.getBoundingClientRect();this.px=clamp((e.clientX-r.left)/r.width*2-1,-1.3,1.3);this.py=clamp((e.clientY-r.top)/r.height*2-1,-1.3,1.3)}
  frame(dt,t){if(this.auto&&this.hot){this.px=Math.sin(t/760)*.62;this.py=Math.cos(t/980)*.3}this.ry.to=this.px*16;this.rx.to=-this.py*8;const E=step(this.lift,dt)+(step(this.rx,dt)+step(this.ry,dt)+step(this.rz,dt))/20,l=this.lift.x+(this.hot?Math.sin(t/620)*.08:0),x=this.rx.x,y=this.ry.x,z=this.rz.x,a=Math.hypot(x,y,z);
    const s=this.im.style;s.translate=`0 ${-l*4.5}%`;s.scale=1+.045*l;s.rotate=a>.01?`${x/a} ${y/a} ${z/a} ${a}deg`:'none';if(E<.02&&!this.hot){s.translate=s.scale=s.rotate='';return false}return true}
}
/* every event says whether it came from a mouse, pen, trackpad or finger, so an iPad with a trackpad gets both behaviours */
const touchy=matchMedia('(hover:none),(pointer:coarse)').matches,saver=navigator.connection?.saveData;let last_='mouse';addEventListener('pointerdown',e=>last_=e.pointerType,true);
const finger=e=>e.pointerType==='touch',stop=s=>{clearTimeout(s.tm);s.auto=false},play=(s,ms)=>{stop(s);s.auto=true;s.enter();s.tm=setTimeout(()=>{s.auto=false;s.leave()},ms)};
const ready=s=>s.load&&scenes().then(m=>{const j=m[s.name];if(j)[s.host.dataset?.bg||j.bg,j.sh,...j.l.map(l=>l.f)].forEach(f=>f&&pic(f))});
let turn=0;
const wire=(host,s,area=host,face=host)=>{
  const hot=v=>face.classList.toggle('hot',v);
  area.addEventListener('pointerenter',e=>{if(finger(e))return;stop(s);s.move(e);s.enter();hot(true)});
  area.addEventListener('pointermove',e=>{if(!finger(e)||s.held)s.move(e)});
  area.addEventListener('pointerleave',e=>{if(!finger(e)){s.leave();hot(false)}});
  /* a finger: hop where it lands, tilt while it slides, settle a moment after it lifts. A scroll that starts here is left alone */
  let wait,at;const go=()=>{clearTimeout(wait);if(!at)return;s.held=true;stop(s);s.move(at);s.poke(at);hot(true);at=null};
  area.addEventListener('pointerdown',e=>{if(finger(e)){at=e;wait=setTimeout(go,110)}});
  const up=e=>{if(!finger(e))return;if(e.type==='pointerup')go();else{clearTimeout(wait);at=null}if(s.held){s.held=false;play(s,2400);setTimeout(()=>s.held||hot(false),2400)}};
  area.addEventListener('pointerup',up);area.addEventListener('pointercancel',up);
  /* a tapped link opens once the hop has been seen */
  const a=host.closest('a[href]');if(a)a.addEventListener('click',e=>{if(last_==='touch'&&!e.defaultPrevented&&!e.metaKey&&!e.ctrlKey){e.preventDefault();setTimeout(()=>location.href=a.href,430)}});
  if(s.load)new IntersectionObserver((x,o)=>{if(x.at(-1).isIntersecting){o.disconnect();(window.requestIdleCallback||setTimeout)(()=>ready(s))}},{rootMargin:'200px'}).observe(host);
  /* no mouse to point with: products take turns coming alive as they scroll into view */
  if(touchy&&!saver){let seen=false;new IntersectionObserver(x=>{const r=x.at(-1).intersectionRatio;if(r>=.55&&!seen){seen=true;const n=performance.now(),d=Math.max(180,turn-n);turn=n+d+380;setTimeout(()=>seen&&!s.held&&!s.hot&&play(s,3600),d)}else if(r<.15&&seen){seen=false;if(s.auto){stop(s);s.leave()}}},{threshold:[0,.15,.55,.7]}).observe(area)}
  area.addEventListener('focusin',e=>{if(e.target.matches(':focus-visible')){s.enter();hot(true)}});area.addEventListener('focusout',()=>{s.leave();hot(false)})};
D.querySelectorAll('img[data-live]').forEach(i=>{const h=i.closest('a,.pic')||i.parentNode;h.classList.add('is-live');wire(h,new Scene(h,i,i.dataset.wide&&innerWidth>820?i.dataset.wide:i.dataset.live))});
D.querySelectorAll('img[data-hop]').forEach(i=>{const h=i.closest('.slide,.phero>.wrap,.more a')||i.parentNode;wire(h,new Hop(h,i),i.dataset.hop==='big'?i:h)});
/* catalogue pages: in the book the product sits on the open left page; in the phone's row of pages it is always facing */
const books=new Map;
D.querySelectorAll('.lv').forEach(h=>{const s=new Scene(h,null,h.dataset.live),leaf=h.closest('.leaf');if(!leaf)return wire(h,s);books.set(leaf,s);
  const open=()=>leaf.classList.contains('t')&&leaf.classList.contains('s');
  leaf.addEventListener('pointerenter',e=>{if(!finger(e)&&open()){stop(s);s.move(e);s.enter()}});
  leaf.addEventListener('pointermove',e=>{if(finger(e)&&!s.held)return;s.move(e);if(!s.hot&&open()||s.auto){stop(s);s.enter()}});
  leaf.addEventListener('pointerleave',e=>{if(!finger(e))s.leave()});
  leaf.addEventListener('pointerdown',e=>{if(finger(e)&&open()){s.held=true;stop(s);s.move(e);s.poke(e)}});
  for(const n of['pointerup','pointercancel'])leaf.addEventListener(n,e=>{if(finger(e)&&s.held){s.held=false;play(s,2400)}});
  leaf.addEventListener('click',e=>{if(last_==='touch'&&open())e.stopPropagation();else{stop(s);s.leave()}},true)});
const book=D.querySelector('.book');
book?.addEventListener('opened',()=>{for(const[l,s]of books){const c=l.classList;if(c.contains('s')&&c.contains('t')){if(!s.hot)play(s,3200)}else{if(c.contains('s'))ready(s);if(s.hot){stop(s);s.leave()}}}});
}}
