/* Pictures that are alive. Each picture marked data-live is swapped, as it comes on screen, for the same scene in layers (backdrop,
   shadow, packs, food, flowers) and moved with springs: gently on its own, fully under a mouse or finger. Pieces near the pointer dodge it,
   and a touch bursts out whatever the scene is made of. Pictures marked data-hop are single cut-outs that hop and tilt.
   Layers are fetched only as a picture comes near the screen. "Animations off" in the display settings stills everything. */
{
const D=document,root=D.documentElement;
if(!root.classList.contains('calm')){
const base=(root.dataset.base||'')+'assets/live/',V=root.dataset.lv?'?v='+root.dataset.lv:'',clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),el=(c,p)=>{const e=D.createElement('div');e.className=c;p?.append(e);return e};
let map;const scenes=()=>map??=fetch(base+'live.json'+V).then(r=>r.ok?r.json():Promise.reject()).catch(()=>{map=null;return{}});
const files={},pic=f=>files[f]??=new Promise(ok=>{const i=new Image;i.onload=()=>i.decode().then(()=>ok(1),()=>ok(1));i.onerror=()=>{delete files[f];ok(0)};i.src=base+f+V});
/* a spring: x follows to, with weight */
const spr=(k=120,c=13)=>({x:0,v:0,to:0,k,c}),step=(s,dt)=>{s.v+=((s.to-s.x)*s.k-s.v*s.c)*dt;s.x+=s.v*dt;return Math.abs(s.v)+Math.abs(s.to-s.x)};
const on=new Set;let raf=0,last=0;
const tick=t=>{const dt=Math.min(.024,(t-last)/1000||.016);last=t;wind*=.93;for(const s of on)if(!s.frame(dt,t)&&!s.hot)on.delete(s);raf=on.size?requestAnimationFrame(tick):0};
const run=s=>{on.add(s);if(!raf){last=performance.now();raf=requestAnimationFrame(tick)}};
/* scrolling stirs the air a little */
let wind=0,sy0=scrollY;addEventListener('scroll',()=>{wind=clamp(wind+(scrollY-sy0)/220,-1,1);sy0=scrollY},{passive:true});
const paused=()=>root.classList.contains('paused');
/* a burst: oil drops, or the things the scene is made of, thrown up from a point; they fall, bounce once or twice and fade */
const burst=(box,n,x,y,w,kinds,floor=1e5)=>{kinds=kinds?.length?kinds:['oil'];if(box.querySelectorAll('.oil').length>70)return;for(let i=0;i<n;i++){const k=kinds[Math.random()*kinds.length|0],oil=k==='oil',R=Math.random,s=w*(oil?.055+R()*.09:.13+R()*.12),d=el('oil',box);
  d.style.cssText=`position:absolute;margin:0;padding:0;grid-area:auto;left:${x}px;top:${y}px;width:${s}px;height:${oil?s*1.42:s}px`+(oil?'':`;background-image:url(${base}b-${k}.webp${V})`);
  let X=0,Y=0,vx=(R()-.5)*w*3.1,vy=-(1.5+R()*1.7)*w,a=oil?0:R()*360;const g=w*5.6,sp=oil?vx/w*26:(R()-.5)*900,T=1.25+R()*.55,h=T/26,q=[];
  for(let k=0;k<=26;k++){q.push({transform:`translate(-50%,-50%) translate(${X.toFixed(1)}px,${Y.toFixed(1)}px) rotate(${a.toFixed(0)}deg) scale(${Math.min(1,.2+k/4)})`,opacity:k<21?1:(26-k)/5});X+=vx*h;Y+=vy*h;vy+=g*h;a+=sp*h;if(y+Y+s*.4>floor&&vy>0){Y=floor-y-s*.4;vy*=-.42;vx*=.7}}
  d.animate(q,{duration:T*1000,delay:i*22,easing:'linear',fill:'both'}).onfinish=()=>d.remove()}};

/* ---------- a scene in layers: pack, fg (stands in front), fly (tumbles), rest (rocks where it lies), cloud, sway, sun, spin, drop (falls) ---------- */
class Scene{
  constructor(host,im,name){Object.assign(this,{host,im,name,hot:false,px:0,py:0,ph:Math.random()*6})}
  async load(){const j=(await scenes())[this.name];if(!j)return;const bg=j.bg,top=this.host.dataset?.top,need=[bg,...(top?[top]:[]),...(j.sh?[j.sh]:[]),...j.l.map(l=>l.f)];const ok=await Promise.all(need.map(pic));if(ok.includes(0)){this.busy=null;return}this.build(j,bg);return this.ready=true}
  build(j,bg){this.j=j;this.R=j.r;const w=this.win=el('live-w'),s=this.set=el('live-s',w);this.bg=el('live-b',s);this.bg.style.backgroundImage=`url(${base+bg+V})`;if(j.sh){this.sh=el('live-b live-sh',s);this.sh.style.backgroundImage=`url(${base+j.sh+V})`}
    this.parts=j.l.map((l,i)=>{const e=el('live-p live-'+l.k,s);e.style.cssText=`left:${l.x*100}%;top:${l.y*100}%;width:${l.w*100}%;height:${l.h*100}%;background-image:url(${base+l.f+V})`+(l.k==='sway'?`;transform-origin:${l.w*1>l.h*j.r*1.25?(l.x<.004?'0% 40%':l.x+l.w>.996?'100% 40%':'50% 100%'):'50% 100%'}`:l.k==='fg'?';transform-origin:50% 100%':l.k==='rest'?';transform-origin:50% 94%':l.cx!==undefined?`;transform-origin:${(l.cx-l.x)/l.w*100}% ${(l.cy-l.y)/l.h*100}%`:'');
      const o={...l,e,n:i,lift:l.k==='fly'?spr(70+i%4*14,6.5):spr(150,11),rx:spr(90,11),ry:spr(80,10),rz:spr(110,7),spin:spr(30,8),ox:spr(90,8),oy:spr(90,8),a:0};if(l.k==='pack'){o.gl=el('live-g',e);o.gl.style.webkitMaskImage=o.gl.style.maskImage=`url(${base+l.f+V})`}return o});
    const top=this.host.dataset?.top;if(top)el('live-b live-top',w).style.backgroundImage=`url(${base+top+V})`;this.packs=this.parts.filter(p=>p.k==='pack');this.amb=spr(16,7);this.zoom=spr(60,12);this.sx=spr(60,12);this.sy=spr(60,12);this.im?this.im.after(w):this.host.append(w);this.fit()}
  /* line the layers up with the still picture, however it is cropped */
  fit(){const h=this.host,i=this.im;let x=0,y=0,w=h.clientWidth,H=h.clientHeight;if(i){x=i.offsetLeft;y=i.offsetTop;w=i.offsetWidth;H=i.offsetHeight}const cut=+(i?.dataset.cut||0),R=this.R;let sw=w,sh=w*R,sx=0,sy=-cut*sh;
    if(i&&!cut){const f=getComputedStyle(i),[a,b]=f.objectPosition.split(' ').map(parseFloat);if(f.objectFit==='cover'){const k=Math.max(w,H/R);sw=k;sh=k*R;sx=(w-sw)*a/100;sy=(H-sh)*b/100}}
    this.win.style.cssText=`left:${x}px;top:${y}px;width:${w}px;height:${H}px`;this.set.style.cssText=`left:${sx}px;top:${sy}px;width:${sw}px;height:${sh}px`;this.w=sw;this.h=sh;this.m=Math.min(sw,sh*.75);this.ow=this.host.offsetWidth}
  /* gently alive while on screen */
  async live(v){this.on=v;if(v&&!this.ready&&!(this.busy??=this.load(),await this.busy))return;if(!this.ready)return;if(v&&this.on&&!this.hot)this.fit();this.amb.to=this.on&&!paused()?1:0;run(this)}
  burst(n,x,y,w,k=this.j.b){burst(this.set,n,x,y,w,k,(this.j.fl||.9)*this.h)}
  async enter(){this.want=true;if(!this.ready&&!(this.busy??=this.load(),await this.busy))return;if(!this.want)return;this.fit();if(this.hot)return;this.hot=true;this.zoom.to=1;
    this.packs.forEach((p,i)=>setTimeout(()=>{if(!this.hot)return;p.lift.v+=6.5;p.rz.v+=(i%2?-1:1)*70;p.lift.to=1},i*90));this.parts.forEach(p=>{if(p.k!=='pack')p.spin.to=1;if(p.k==='fly')setTimeout(()=>{if(this.hot){p.lift.to=1;p.lift.v+=5}},40+p.n%6*45);if(p.k==='rest')setTimeout(()=>{p.lift.v+=7;p.rz.v+=(p.n%2?-1:1)*110},60+p.n%6*55);if(p.k==='drop')p.t=0});
    const m=this.packs[this.packs.length-1];setTimeout(()=>this.hot&&(m?this.burst(18,(m.x+m.w/2)*this.w,(m.y+m.h*.22)*this.h,this.m*.44):this.burst(18,(this.mx??.5)*this.w,(this.my??.5)*this.h,this.m*.42)),70);run(this)}
  poke(e){if(!this.hot)return this.enter();this.parts.forEach((p,i)=>{if(p.k==='pack'||p.k==='fly'||p.k==='rest'){p.lift.v+=5.5;p.rz.v+=(i%2?-1:1)*60}});this.move(e);this.burst(16,this.mx*this.w,this.my*this.h,this.m*.42)}
  leave(){this.want=this.hot=false;if(!this.ready)return;this.px=this.py=0;this.zoom.to=0;this.parts.forEach(p=>{p.lift.to=0;p.spin.to=0})}
  move(e){const r=this.win?.getBoundingClientRect();if(!r)return;this.px=clamp((e.clientX-r.left)/r.width*2-1,-1,1);this.py=clamp((e.clientY-r.top)/r.height*2-1,-1,1);this.mx=(e.clientX-r.left-this.set.offsetLeft)/this.w;this.my=(e.clientY-r.top-this.set.offsetTop)/this.h}
  /* pieces close to the pointer lean or slide away from it */
  dodge(p,dt){let x=0,y=0;if(this.hot&&!this.auto&&this.mx!==undefined){const dx=p.x+p.w/2-this.mx,dy=(p.y+p.h/2-this.my)*this.R,d=Math.hypot(dx,dy)||.01,r=.17+p.w*.45,f=d<r?1-d/r:0;x=dx/d*f*13;y=dy/d*f*13}p.ox.to=x;p.oy.to=y;return(step(p.ox,dt)+step(p.oy,dt))/20}
  frame(dt,t){let E=0;if(this.hot&&this.host.offsetWidth!==this.ow)this.fit();E+=step(this.amb,dt);const A=this.amb.x,ph=this.ph;if(this.auto&&this.hot){this.px=Math.sin(t/760)*.62;this.py=Math.cos(t/980)*.3}this.sx.to=-this.px;this.sy.to=-this.py;E+=step(this.zoom,dt)+step(this.sx,dt)+step(this.sy,dt);const z=1+.022*this.zoom.x;this.bg.style.transform=`translate3d(${this.sx.x*.7}%,${this.sy.x*.4}%,0) scale(${z})`;let up=0;
    for(const p of this.parts){
      if(p.k==='pack'){p.ry.to=this.hot?this.px*17:Math.sin(t/1500+ph+p.n)*8*A;p.rx.to=this.hot?-this.py*7:0;E+=step(p.lift,dt)+step(p.ry,dt)/20+step(p.rx,dt)/20+step(p.rz,dt)/20;const bob=this.hot?Math.sin(t/620+p.n*1.3)*.09*p.lift.x:(.5+.5*Math.sin(t/900+ph+p.n*1.3))*.26*A,l=p.lift.x+bob,near=.6+p.n*.35;up=Math.max(up,l);
        p.e.style.transform=`translate3d(${this.px*near*.9}%,${-l*5.2}%,0) rotateX(${p.rx.x}deg) rotateY(${p.ry.x}deg) rotateZ(${p.rz.x}deg) scale(${1+.028*l})`;p.gl.style.opacity=clamp(p.lift.x,0,1);p.gl.style.backgroundPosition=`${50-p.ry.x*4.2-Math.sin(t/900)*10}% 0`}
      else if(p.k!=='drop'){E+=step(p.spin,dt)+this.dodge(p,dt);const u=this.w/100,v=Math.max(p.spin.x,A*.6),n=p.n,d=n%2?-1:1,ox=p.ox.x,oy=p.oy.x;let m;
        /* things cut off by the frame may only move outwards, or their cut edge would show */
        const rim=p.x<.004?-1:p.x+p.w>.996?1:0;
        if(p.k==='fg')m=`translate3d(${-this.sx.x*.7*u*v}px,0,0) scale(${1+.032*v})`;
        else if(p.k==='cloud')m=`translate3d(${((Math.sin(t/1700+n)*1.1+this.px*(.5+n%3*.4))*v+(rim?0:ox*.5))*u}px,${(Math.cos(t/1300+n*2)*.7*v+oy*.4+wind*.8)*u}px,0) scale(${1+.09*v})`;
        else if(p.k==='sway'){E+=step(p.rz,dt)/20;m=`translate3d(${rim*1.1*u*v}px,0,0) rotate(${(Math.sin(t/900+n+ph)*4.2+this.px*3)*v*(rim?.6:1)+(ox*1.1+wind*2.4)*(rim?.5:1)+p.rz.x*.25}deg) scale(${1+.035*v},${1+.035*v+Math.sin(t/640+n)*.008*v})`}
        else if(p.k==='rest'){E+=step(p.lift,dt)+step(p.rz,dt)/20;const l=Math.max(0,p.lift.x);m=`translate3d(${rim?0:ox*.35*u}px,${-l*1.1*u}px,0) rotate(${(Math.sin(t/430+n*1.9)*5+this.px*4)*v+p.rz.x+ox*1.4}deg) scale(${1+.03*v},${1+.03*v-.02*Math.abs(p.lift.v)*.05})`}
        else if(p.k==='spin'){p.a+=v*24*d*dt;m=`rotate(${p.a}deg) scale(${1+.06*v})`}
        else if(p.k==='sun')m=`translate3d(${-this.sx.x*(1+n*.12)*u*.25}px,${-v*.6*u}px,0) rotate(${(Math.sin(t/700+n)*6+this.px*3)*v*(rim?.35:1)+(ox*1.5+wind*3)*(rim?.3:1)}deg) scale(${1+.07*v})`;
        else{E+=step(p.lift,dt);const l=p.lift.x,b=Math.sin(t/(this.hot?560:820)+n*1.7+ph),h=Math.min(5.5,2.6+n%4)*1.25;m=`translate3d(${rim?rim*Math.abs(l)*1.2*u:(this.px*(.8+n%3*.7)+d*.5*l+ox)*u}px,${(-l*h-b*1.5*v+(rim?0:oy)+wind*(1.4+n%3))*u}px,0) rotate(${rim?0:d*(l*16+b*9*v+ox*2.2)}deg) scale(${1+.05*l})`}
        p.e.style.transform=m}
      else{/* the drop falls, rests out of sight for a moment, and forms again */
        const go=this.hot||this.on&&A>.5;if(go||p.t>0){p.t=(p.t||0)+dt;const T=p.t,f=((this.j.fall||.8)-p.cy)*this.h;let y=0,s=1,q=1,o=1;if(T<.62){y=f*(T/.62)**2;q=1+.16*(T/.62);s=1-.10*(T/.62)}else if(T<.9){if(!p.hit){p.hit=1;this.splash(p)}o=0;y=f}else{const g=clamp((T-.9)/.9,0,1);s=q=1-Math.pow(1-g,3)*Math.cos(g*7);y=-(1-g)*.03*this.h}
          if(T>(this.hot?2.4:4.6)){p.t=p.hit=0;y=0;s=q=o=1}p.e.style.transform=`translate3d(0,${y}px,0) scale(${s},${q})`;p.e.style.opacity=o;E+=1}}
    }
    /* a hot pan spits */
    if(this.j.siz&&(this.hot||A>.5)&&t>(this.next||0)){this.next=t+(this.hot?240:900)+Math.random()*320;this.burst(2,(this.j.siz[0]+(Math.random()-.5)*this.j.siz[2])*this.w,this.j.siz[1]*this.h,this.m*.17,['oil'])}
    if(this.sh){this.sh.style.opacity=clamp(1-.42*up,.3,1);this.sh.style.transform=`scale(${1+.012*up})`}
    return E>.02||A>.01}
  splash(p){const y=this.j.fall||.8;this.burst(7,p.cx*this.w,y*this.h,this.m*.2,['oil']);if(!this.j.ring)return;const r=el('ring',this.set),w=this.w*.42;r.style.cssText=`left:${p.cx*this.w}px;top:${(y+.012)*this.h}px;width:${w}px;height:${w*.3}px`;r.animate([{transform:'translate(-50%,-50%) scale(.08)',opacity:.95},{transform:'translate(-50%,-50%) scale(1)',opacity:0}],{duration:800,easing:'cubic-bezier(.1,.6,.3,1)'}).onfinish=()=>r.remove()}
}
/* ---------- a single cut-out ---------- */
class Hop{
  constructor(host,im){Object.assign(this,{host,im,hot:false,px:0,py:0,lift:spr(150,10),rx:spr(90,11),ry:spr(80,10),rz:spr(110,7)})}
  enter(){if(this.hot)return;this.hot=true;this.lift.to=1;this.lift.v+=7;this.rz.v+=95;if(this.im.dataset.hop==='big'){const a=this.host.getBoundingClientRect(),b=this.im.getBoundingClientRect();burst(this.host,15,b.left-a.left+b.width/2,b.top-a.top+b.height*.32,Math.min(b.width*1.3,b.height*.5),this.im.dataset.bits?.split(' '),b.bottom-a.top)}run(this)}
  poke(){if(!this.hot)return this.enter();this.hot=false;this.enter()}
  leave(){this.hot=false;this.px=this.py=0;this.lift.to=0}
  move(e){const r=this.im.getBoundingClientRect();this.px=clamp((e.clientX-r.left)/r.width*2-1,-1.3,1.3);this.py=clamp((e.clientY-r.top)/r.height*2-1,-1.3,1.3)}
  frame(dt,t){if(this.auto&&this.hot){this.px=Math.sin(t/760)*.62;this.py=Math.cos(t/980)*.3}this.ry.to=this.px*16;this.rx.to=-this.py*8;const E=step(this.lift,dt)+(step(this.rx,dt)+step(this.ry,dt)+step(this.rz,dt))/20,l=this.lift.x+(this.hot?Math.sin(t/620)*.08:0),x=this.rx.x,y=this.ry.x,z=this.rz.x,a=Math.hypot(x,y,z);
    const s=this.im.style;s.translate=`0 ${-l*4.5}%`;s.scale=1+.045*l;s.rotate=a>.01?`${x/a} ${y/a} ${z/a} ${a}deg`:'none';if(E<.02&&!this.hot){s.translate=s.scale=s.rotate='';return false}return true}
}
/* every event says whether it came from a mouse, pen, trackpad or finger, so an iPad with a trackpad gets both behaviours */
const touchy=matchMedia('(hover:none),(pointer:coarse)').matches,saver=navigator.connection?.saveData;let last_='mouse';addEventListener('pointerdown',e=>last_=e.pointerType,true);
const finger=e=>e.pointerType==='touch',stop=s=>{clearTimeout(s.tm);s.auto=false},play=(s,ms)=>{stop(s);s.auto=true;s.enter();s.tm=setTimeout(()=>{s.auto=false;s.leave()},ms)};
const ready=s=>s.load&&scenes().then(m=>{const j=m[s.name];if(j)[j.bg,s.host.dataset?.top,j.sh,...j.l.map(l=>l.f)].forEach(f=>f&&pic(f))});
let turn=0;
const living=new Map,alive=new IntersectionObserver(x=>x.forEach(e=>living.get(e.target)?.live(e.isIntersecting&&!saver)),{threshold:.12});
root.addEventListener('motion',()=>{for(const s of living.values())if(s.ready){s.amb.to=s.on&&!paused()?1:0;run(s)}});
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
  else area.addEventListener('pointerdown',e=>{if(!finger(e)&&e.button===0){s.move(e);s.poke(e)}});
  const quiet=s.im?.dataset.quiet!==undefined;/* in a long list, only the one pointed at wakes up */
  if(s.live&&!quiet)alive.observe(host),living.set(host,s);
  if(s.load&&!quiet)new IntersectionObserver((x,o)=>{if(x[x.length-1].isIntersecting){o.disconnect();(window.requestIdleCallback||setTimeout)(()=>ready(s))}},{rootMargin:'200px'}).observe(host);
  /* no mouse to point with: products take turns coming alive as they scroll into view */
  if(touchy&&!saver&&!quiet){let seen=false;new IntersectionObserver(x=>{const r=x[x.length-1].intersectionRatio;if(r>=.55&&!seen&&!paused()){seen=true;const n=performance.now(),d=Math.max(180,turn-n);turn=n+d+380;setTimeout(()=>seen&&!s.held&&!s.hot&&play(s,3600),d)}else if(r<.15&&seen){seen=false;if(s.auto){stop(s);s.leave()}}},{threshold:[0,.15,.55,.7]}).observe(area)}
  area.addEventListener('focusin',e=>{if(e.target.matches(':focus-visible')){s.enter();hot(true)}});area.addEventListener('focusout',()=>{s.leave();hot(false)})};
D.querySelectorAll('img[data-live]').forEach(i=>{const h=i.closest('a,.pic')||i.parentNode;h.classList.add('is-live');wire(h,new Scene(h,i,i.dataset.wide&&innerWidth>820?i.dataset.wide:i.dataset.live))});
D.querySelectorAll('img[data-hop]').forEach(i=>{const h=i.closest('.slide,.phero>.wrap,.more a')||i.parentNode;wire(h,new Hop(h,i),i.dataset.hop==='big'?i:h)});
/* catalogue pages. In the book a scene sits on the back of a leaf (the left page once turned) or on its front (the right page); in the phone's row of pages every page faces the reader */
const pagesOf=[];
D.querySelectorAll('.lv').forEach(h=>{const s=new Scene(h,null,h.dataset.live),leaf=h.closest('.leaf');if(!leaf)return wire(h,s);const front=h.classList.contains('fr'),open=()=>{const c=leaf.classList;return c.contains('s')&&c.contains('t')!==front};pagesOf.push([s,open,leaf]);
  leaf.addEventListener('pointerenter',e=>{if(!finger(e)&&open()){stop(s);s.move(e);s.enter()}});
  leaf.addEventListener('pointermove',e=>{if(finger(e)&&!s.held||!open())return;s.move(e);if(!s.hot||s.auto){stop(s);s.enter()}});
  leaf.addEventListener('pointerleave',e=>{if(!finger(e))s.leave()});
  leaf.addEventListener('pointerdown',e=>{if(finger(e)&&open()){s.held=true;stop(s);s.move(e);s.poke(e)}});
  for(const n of['pointerup','pointercancel'])leaf.addEventListener(n,e=>{if(finger(e)&&s.held){s.held=false;play(s,2400)}});
  leaf.addEventListener('click',e=>{if(last_==='touch'&&open()&&!(front&&!leaf.previousElementSibling))e.stopPropagation();/* the cover opens when tapped */else if(open()){stop(s);s.leave()}},true)});
const book=D.querySelector('.book');
book?.addEventListener('opened',()=>{for(const[s,open,leaf]of pagesOf)if(open()){if(!s.hot&&!paused())play(s,2600);s.live(true)}else{if(leaf.classList.contains('s')||leaf.previousElementSibling?.classList.contains('s'))ready(s);if(s.hot){stop(s);s.leave()}if(s.on)s.live(false)}});
root.addEventListener('motion',()=>{for(const[s]of pagesOf)if(s.ready){s.amb.to=s.on&&!paused()?1:0;run(s)}});

/* "What are you cooking?": a dish that has just been chosen shows off */
D.querySelectorAll('.dish').forEach(p=>p.addEventListener('shown',()=>{const s=living.get(p.querySelector('.is-live'));if(s&&!paused()){s.live(true);play(s,2600)}}));

/* the whole range in a row: a wave follows the pointer or finger, and rolls through once by itself */
D.querySelectorAll('.lineup').forEach(row=>{const it=[...row.children].map((e,n)=>({e,n,im:e.querySelector('img'),l:spr(130,9),r:spr(110,8)}));let mx=null,mark=null;
  const r={hot:false,frame(dt,t){let E=0;const b=row.getBoundingClientRect(),W=Math.min(b.width,innerWidth)*.13+36;if(mark!==null){mark+=dt*1.15;if(mark>1.25)mark=null}const x=mx??(mark!==null?b.left+(mark-.1)*b.width:null);
    for(const p of it){const q=p.c-row.scrollLeft+b.left,d=x===null?9:(q-x)/W,g=Math.exp(-d*d);p.l.to=x===null?0:g;p.r.to=x===null?0:d*g*-13;E+=step(p.l,dt)+step(p.r,dt)/20;p.im.style.transform=`translateY(${-p.l.x*17}%) rotate(${p.r.x}deg) scale(${1+.16*p.l.x})`;p.e.style.zIndex=p.l.x>.5?9:''}
    return E>.02||mx!==null||mark!==null}};
  const meet=()=>{it.forEach(p=>p.c=p.e.offsetLeft+p.e.offsetWidth/2);row.style.touchAction=row.scrollWidth>row.clientWidth+2?'pan-x pan-y':'pan-y'};let slid;meet();addEventListener('resize',meet);addEventListener('load',meet);
  row.addEventListener('pointermove',e=>{mx=e.clientX;mark=null;run(r)});row.addEventListener('pointerdown',e=>{meet();mx=e.clientX;run(r)});for(const n of['pointerleave','pointercancel'])row.addEventListener(n,()=>{mx=null});row.addEventListener('pointerup',e=>{if(finger(e))setTimeout(()=>mx=null,500)});
  /* a phone scrolls the row: whatever passes the middle rises */
  row.addEventListener('scroll',()=>{mx=innerWidth/2;mark=null;clearTimeout(slid);slid=setTimeout(()=>mx=null,450);run(r)},{passive:true});
  new IntersectionObserver(x=>{if(x[x.length-1].isIntersecting&&!paused()&&mx===null){meet();mark=0;run(r)}},{threshold:.5}).observe(row)});
}}
