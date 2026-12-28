/* Movement. Rule for the whole app: something moves only to show where it went, what changed, or what you can do.
   Everything here does nothing when the phone is set to reduce motion. */
const M={
 ease:'cubic-bezier(.2,.8,.2,1)',spring:'cubic-bezier(.3,1.45,.5,1)',
 off:()=>matchMedia('(prefers-reduced-motion:reduce)').matches,
 an(el,k,o){if(!el||!el.animate||M.off())return{off:1,cancel(){}};const a=el.animate(k,{duration:260,easing:M.ease,fill:'backwards',...o});a.finished.catch(()=>{});return a},
 then(a,f){a.off?f():a.finished.then(f,f)},
 /* Pieces keep their identity (data-k) across a redraw, and travel from where they were to where they are now. */
 flip(root,draw,o={}){if(M.off()||!root)return draw();const was=new Map(),c=e=>{const r=e.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]};
  root.querySelectorAll('[data-k]').forEach(e=>was.set(e.dataset.k,c(e)));draw();
  root.querySelectorAll('[data-k]').forEach((e,i)=>{const p=was.get(e.dataset.k),n=c(e);if(p){const x=p[0]-n[0],y=p[1]-n[1];if(Math.abs(x)+Math.abs(y)>1)M.an(e,[{transform:`translate(${x}px,${y}px)`},{transform:'none'}],{duration:o.ms||340,delay:o.delay||0})}else if(o.enter)M.an(e,[{transform:'translateY(14px) scale(.9)',opacity:0},{transform:'none',opacity:1}],{duration:320,delay:140})})},
 /* A light ripple in reading order. */
 read(els){[...els].forEach((e,i)=>M.an(e,[{transform:'none'},{transform:'translateY(-6px)'},{transform:'none'}],{duration:360,delay:i*70,easing:'ease-in-out',fill:'none'}))},
 count(el,a,b,ms=700,say=v=>v){if(!el)return;if(a==b||M.off()){el.textContent=say(b);return}const t0=performance.now();(function f(t){const p=Math.min(1,Math.max(0,(t-t0)/ms)),e=1-(1-p)**3;el.textContent=say(Math.round(a+(b-a)*e));if(p<1&&el.isConnected)requestAnimationFrame(f)})(t0)},
 /* Runs f with every value on the way from a to b. */
 tween(a,b,ms,f,delay=0){if(M.off()||a==b)return f(b);f(a);const t0=performance.now()+delay;(function go(t){const p=Math.min(1,Math.max(0,(t-t0)/ms)),e=p<.5?4*p**3:1-(2-2*p)**3/2;if(f(a+(b-a)*e)!==false&&p<1)requestAnimationFrame(go)})(t0-delay)},
 /* Screens sit side by side: forward comes in from the right, back from the left. The old screen leaves as a still copy. */
 screen(main,view,draw,dir,from=0){if(M.off())return draw();const b=main.getBoundingClientRect(),g=document.createElement('div'),c=view.cloneNode(true);document.querySelectorAll('.ghost').forEach(e=>e.remove());view.style.transform='';c.style.transform='';g.className='ghost';g.setAttribute('aria-hidden','true');g.inert=true;g.style.cssText=`top:${b.top}px;left:${b.left}px;width:${b.width}px;height:${b.height}px`;c.style.marginTop=-main.scrollTop+'px';g.append(c);draw();document.body.append(g);
  const a=M.an(g,[{transform:`translateX(${from}px)`,opacity:1},{transform:`translateX(${dir>0?'-24%':'70%'})`,opacity:0}],{duration:300,fill:'forwards'});M.then(a,()=>g.remove());M.an(view,[{transform:`translateX(${dir>0?'38%':'-18%'})`,opacity:0},{transform:'none',opacity:1}],{duration:340})},
 /* Tabs sit on one level, so a new one rises into place instead of sliding in from the side. */
 rise(els,n=7){[...els].slice(0,n).forEach((e,i)=>M.an(e,[{opacity:0,transform:'translateY(14px)'},{opacity:1,transform:'none'}],{duration:380,delay:i*32}))},
 /* One thing in two screens: it travels from where it was. */
 morph(el,f){if(!el||!f?.width)return;const n=el.getBoundingClientRect();if(!n.width)return;M.an(el,[{transform:`translate(${f.left+f.width/2-n.left-n.width/2}px,${f.top+f.height/2-n.top-n.height/2}px) scale(${f.width/n.width})`},{transform:'none'}],{duration:460})},
 mem:{},
 /* A marker that slides from the old choice to the new one. */
 slide(name,el){if(!el)return;const r=el.getBoundingClientRect(),p=M.mem[name];M.mem[name]={x:r.left,w:r.width};if(p&&r.width&&Math.abs(p.x-r.left)>1)M.an(el,[{transform:`translateX(${p.x-r.left}px) scaleX(${p.w/r.width})`},{transform:'none'}],{duration:280})},
 shake(el){M.an(el,[0,-6,5,-3,0].map(x=>({transform:`translateX(${x}px)`})),{duration:300,easing:'ease-out'})}
};

/* Soft sounds, made on the spot so there's nothing to download. Like small wooden bars: a clear note with a short, high tap on top.
   They follow the phone's silent switch, and Settings has an off switch. Never the only sign of anything. */
const SFX=(()=>{let c=null,out=null;
 const up=()=>{if(SFX.on?.()===false)return 0;if(!c){const A=window.AudioContext||window.webkitAudioContext;if(!A)return 0;try{c=new A()}catch(e){return 0}out=c.createGain();out.gain.value=.55;const f=c.createBiquadFilter();f.type='lowpass';f.frequency.value=4200;out.connect(f);f.connect(c.destination)}if(c.state!='running')c.resume?.().catch(()=>{});return 1};
 const one=(f,t,len,v)=>{const o=c.createOscillator(),g=c.createGain();o.frequency.value=f;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.006);g.gain.exponentialRampToValueAtTime(.0001,t+len);o.connect(g);g.connect(out);o.start(t);o.stop(t+len+.03)};
 const bar=(n,at=0,v=.22,len=.34)=>{const f=440*2**((n-69)/12),t=c.currentTime+.01+at;one(f,t,len,v);one(f*3.93,t,len*.28,v*.16)};
 const play=(name,n=0)=>{if(!up())return;SFX.log?.push(name);try{({
  right(){const k=[0,2,4,7,9,12][Math.min(5,Math.max(0,n-1))];bar(76+k,0,.17,.22);bar(81+k,.075,.2,.36)},   // a little higher with each one in a row
  pair(){bar(79,0,.17,.26)},
  wrong(){bar(57,0,.2,.26);bar(53,.09,.17,.34)},
  done(){[72,76,79,84].forEach((m,i)=>bar(m,i*.095,.19,i==3?.8:.4))},
  level(){[72,79,84,88,91].forEach((m,i)=>bar(m,i*.085,.2,i==4?1.1:.5))}})[name]?.()}catch(e){}};
 return{play}})();
