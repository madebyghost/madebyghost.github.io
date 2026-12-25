const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];

// The app on screen gets the light, the mark in the Dock, and the ghost.
const links=$$('.dock a'); let current=null;
const spy=new IntersectionObserver(es=>{
  for(const e of es){const l=links.find(a=>a.hash==='#'+e.target.id);
    if(e.isIntersecting){links.forEach(a=>a.removeAttribute('aria-current'));current=l||null;l?.setAttribute('aria-current','true');flyTo(e.target)}}
  document.body.dataset.app=current?current.hash.slice(1):'';
},{rootMargin:'-50% 0px -50% 0px'});

// The ghost leaves the header, flies to the app on screen and leans on its pane. Its place is worked out in the window,
// not the page, so it stays in view however fast the page scrolls. Once it lands it moves with the pane.
const ghost=$('.haunt'), arms=$('.arms'), calm=matchMedia('(prefers-reduced-motion:reduce)');
let pane=null, at=null, vel=[0,0,0], flying=0, then, moved=0, bound=0;
const home=()=>{const r=ghost.parentElement.getBoundingClientRect();return {x:r.left+ghost.offsetLeft,y:r.top+ghost.offsetTop,w:ghost.offsetWidth,h:ghost.offsetHeight}};
const seat=h=>{if(!pane)return [h.x,h.y,1];
  const r=pane.getBoundingClientRect(),s=Math.min(140,Math.max(84,innerWidth*.1))/h.w;return [r.right-h.w*s-18,r.top-(h.h-h.w*.3)*s,s]};
const pose=(h,p,tilt)=>{at=p;ghost.style.transform=arms.style.transform=pane||flying?`translate(${p[0]-h.x}px,${p[1]-h.y}px) scale(${p[2]}) translate(50%,50%) rotate(${tilt}deg) translate(-50%,-50%)`:''};
const land=()=>{flying=0;vel=[0,0,0];for(const e of [ghost,arms])e.classList.remove('fly');const h=home();pose(h,seat(h),0)};
const flap=now=>{
  const dt=Math.min(.032,(now-then)/1000);then=now;
  const h=home(),to=seat(h),size=h.w*to[2],far=Math.hypot(to[0]-at[0],to[1]-at[1]);
  if(far<.6&&Math.hypot(vel[0],vel[1])<12&&Math.abs(to[2]-at[2])<.004)return land();
  const goal=[to[0]-Math.min(size*.9,far*.35)*(1+Math.sin(now/190))/2,to[1]-Math.min(size*.45,far*.22),to[2]]; // sways, comes in from above, then sinks behind the glass
  if(now-moved<160&&(to[1]<-size||to[1]>innerHeight-size))goal[1]=innerHeight*(to[1]<0?.06:.5); // still scrolling there: stay in view
  const p=at.map((v,i)=>{vel[i]+=((goal[i]-v)*95-vel[i]*16)*dt;return v+vel[i]*dt});
  for(const e of [ghost,arms])e.classList.toggle('fly',far>size*.3);
  pose(h,p,Math.max(-16,Math.min(16,vel[0]*.022)));flying=requestAnimationFrame(flap)};
function flyTo(section){
  if(bound&&bound!==section)return;bound=0;
  const first=!at,next=$('.demo',section);
  if(!next&&section.id!=='top')return;
  if(next===pane&&!first)return;
  pane=next;
  if(first||calm.matches){cancelAnimationFrame(flying);return land()}
  if(flying)return;
  at=[at[0],Math.max(-ghost.offsetHeight*at[2]*.8,Math.min(innerHeight*.95,at[1])),at[2]]; // left behind off screen: come in from the edge
  then=performance.now();flying=requestAnimationFrame(flap)}
const ride=()=>{if(at&&!flying)land()};
// A link takes off at once and skips the apps in between. If the scroll is interrupted, it goes to wherever the page stopped.
$$('.dock a,.asks a').forEach(a=>a.addEventListener('click',()=>{const s=$(a.hash);bound=0;flyTo(s);bound=s;moved=performance.now();
  clearTimeout(flyTo.t);flyTo.t=setTimeout(()=>{if(bound){bound=0;flyTo(current?$(current.hash):$('#top'))}},2500)}));
addEventListener('scroll',()=>{moved=performance.now();ride()},{passive:true});addEventListener('resize',ride);new ResizeObserver(ride).observe(document.body);
$$('.desk').forEach(s=>spy.observe(s));

// AgentPulse: the same limits and colours the app uses (30% left is amber, 10% is red).
{const d=$('.pulse-demo'),r=$('input',d),bar=$('.bar',d);
 const draw=()=>{const left=100-r.value,level=left<=10?'critical':left<=30?'low':'ok';
  bar.dataset.level=level;$('.pct',d).textContent=left+'%';$('.fill',d).style.width=left+'%';
  const text=left===0?'Used up. It resets in 2h 5m.':level==='critical'?'Almost out. Time to wrap up.':level==='low'?'Running low. You may not reach the reset.':"You're fine until the reset.";
  if($('.say',d).textContent!==text)$('.say',d).textContent=text};
 r.addEventListener('input',draw);draw()}

// Cleaner: only the blocks marked safe go.
{const d=$('.clean-demo'),b=$('button',d),s=$('.say',d);let done=false;
 b.addEventListener('click',()=>{done=!done;d.classList.toggle('done',done);
  s.innerHTML=done?'<b>765 MB</b> freed. Your files are untouched.':'<b>765 MB</b> is safe to clean.';b.textContent=done?'Start again':'Clean it'})}

// SwitchSSH: opening a repository swaps the identity.
{const d=$('.ssh-demo'),bs=$$('button',d),dl=$('dl',d);
 bs.forEach(b=>b.addEventListener('click',()=>{bs.forEach(x=>x.setAttribute('aria-pressed',x===b));
  $$('dd',d).forEach(f=>f.textContent=b.dataset[f.dataset.f]);
  dl.classList.remove('swap');void dl.offsetWidth;dl.classList.add('swap')}))}

// TVScope: the remote opens an app, and the readings and log show what it did.
// Games needs more memory than is left until the idle apps are freed.
{const d=$('.tv-demo'),pad=$('.pad',d),tiles=$$('.tile',d),tv=$('.tv',d),log=$('.log',d),say=$('.say',d);
 const cost=[12,6,8,20];let at=1,open=-1,idle=34,cpu=12,hist=Array(30).fill(12),crash;
 const note=(t,bad)=>{const li=document.createElement('li');li.textContent=t;li.classList.toggle('bad',!!bad);log.prepend(li);while(log.children.length>3)log.lastChild.remove()};
 const draw=()=>{const use=22+(open<0?0:cost[open]),free=Math.max(0,100-30-idle-use);
  $('.mem .use',d).style.width=use+'%';$('.mem .idle',d).style.width=idle+'%';$('.mem .sys',d).style.width='30%';
  $('.free',d).textContent=Math.round(free*20.48)+' MB free';$('.cpu',d).textContent=hist.at(-1)+'%';
  $('polyline',d).setAttribute('points',hist.map((v,i)=>i*100/29+','+(39-v*.38)).join(' '));
  tiles.forEach((t,n)=>t.classList.toggle('on',n===at));tv.classList.toggle('playing',open>=0)};
 const tick=()=>{hist.push(Math.round(Math.max(4,cpu+Math.random()*10-5)));hist.shift();draw()};
 const close=()=>{clearTimeout(crash);idle=Math.min(34,idle+cost[open]);open=-1;cpu=12};
 const press=()=>{
  if(open>=0){note(tiles[open].textContent+' closed, now idle');close()}
  else{open=at;cpu=30+cost[at]*2;const name=tiles[at].textContent;note(name+' started');
   if(30+idle+22+cost[at]>100)crash=setTimeout(()=>{close();note(name+' crashed: out of memory',true);say.textContent='Idle apps filled the memory. Free them, then try Games again.';tick()},1100);
   else if(at===3)say.textContent='Fixed. Games is running.'}
  tick()};
 const go=i=>{if(open<0&&i!==at){at=i;draw()}};
 const point=e=>{const r=pad.getBoundingClientRect();go(Math.min(3,Math.max(0,Math.floor((e.clientX-r.left)/r.width*4))))};
 pad.addEventListener('pointermove',point);pad.addEventListener('pointerdown',point);pad.addEventListener('click',press);
 pad.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();press()}
  else if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();go(Math.min(3,Math.max(0,at+(e.key==='ArrowRight'?1:-1))))}});
 $('button',d).addEventListener('click',()=>{note(idle>4?'Freed '+Math.round((idle-4)*20.48)+' MB from idle apps':'Nothing idle to free');idle=4;if(open<0)say.textContent='Memory is clear. Try Games again.';tick()});
 note('Watching Living room TV');draw();
 if(!matchMedia('(prefers-reduced-motion:reduce)').matches){let t;new IntersectionObserver(([e])=>{clearInterval(t);if(e.isIntersecting)t=setInterval(tick,900)}).observe(d)}}

// Myra: fill the evening with the set of titles that uses the most of it.
{const d=$('.myra-demo'),r=$('input',d),row=$('.evening',d);
 const films=[['Paper Moons',96,'#ffca6b'],['Dusk',48,'#8cc2ff'],['The Long Orbit',132,'#6fe0ae'],['Salt',42,'#ffb3cf']];
 row.innerHTML=films.map(([n,m,c])=>`<i style="--c:${c}"><span>${n}<br>${m} min</span></i>`).join('');
 const clock=m=>{const h=20+Math.floor(m/60);return ((h+11)%12+1)+':'+String(m%60).padStart(2,'0')+(h<24?' PM':' AM')};
 const draw=()=>{let best=0,total=0;
  for(let s=1;s<16;s++){const t=films.reduce((a,f,i)=>a+(s>>i&1?f[1]:0),0);if(t<=r.value&&t>total){best=s;total=t}}
  [...row.children].forEach((e,i)=>{e.style.width=best>>i&1?films[i][1]/240*100+'%':'0'});
  const n=films.filter((f,i)=>best>>i&1).length;
  $('.by',d).textContent=clock(+r.value);
  const text=n?(n===1?'One title fits':n+' titles fit')+', done by '+clock(total)+'.':'Nothing fits. Try a later finish.';
  if($('.say',d).textContent!==text)$('.say',d).textContent=text};
 r.addEventListener('input',draw);draw()}

// Pointing at a question lights the page in that app's colour, and the ghost looks that way.
$$('.asks a').forEach(a=>{const lit=()=>document.body.dataset.app=a.hash.slice(1),off=()=>document.body.dataset.app=current?current.hash.slice(1):'';
 a.addEventListener('pointerenter',lit);a.addEventListener('focus',lit);a.addEventListener('pointerleave',off);a.addEventListener('blur',off)});
// The ghost watches the pointer through half-closed eyes, wakes up when you point at an app, and naps when nothing moves.
{const h=$('.haunt');let nap;
 const rest=()=>{h.classList.remove('nap');clearTimeout(nap);nap=setTimeout(()=>h.classList.add('nap'),6000)};
 addEventListener('pointermove',e=>{const r=h.getBoundingClientRect(),x=e.clientX-r.left-r.width/2,y=e.clientY-r.top-r.height*.42,l=Math.hypot(x,y)||1,k=Math.min(1,l/200);
  h.style.setProperty('--ex',x/l*k*6-3+'px');h.style.setProperty('--ey',y/l*k*5+'px');rest()},{passive:true});
 $$('.asks a').forEach(a=>{for(const t of ['pointerenter','focus'])a.addEventListener(t,()=>{h.classList.add('up');rest()});for(const t of ['pointerleave','blur'])a.addEventListener(t,()=>h.classList.remove('up'))});
 rest()}

// Point each download at the newest DMG as its section comes near. If the lookup fails, open the newest release's page instead of an old build.
{const io=new IntersectionObserver(es=>es.forEach(async e=>{if(!e.isIntersecting)return;io.unobserve(e.target);
 const repo=e.target.href.match(/^https:\/\/github\.com\/([\w.-]+\/[\w.-]+)\/releases\//)[1];
 let dmg;try{const r=await fetch(`https://api.github.com/repos/${repo}/releases/latest`);
  dmg=(await r.json()).assets.map(a=>a.browser_download_url).find(u=>u.startsWith(`https://github.com/${repo}/releases/download/`)&&u.endsWith('.dmg'))}catch{}
  $$(`a.get[href^="https://github.com/${repo}/releases/"]`).forEach(a=>a.href=dmg||`https://github.com/${repo}/releases/latest`)}),{rootMargin:'50%'});
 $$('.desk a.get[href$=".dmg"]').forEach(a=>io.observe(a))}

// README text becomes page elements, never HTML, so nothing in a README can run here. Links and pictures must be https.
// shortcut: covers the Markdown these READMEs use. Nested lists come out flat; use a library if one needs more.
const md=(text,repo)=>{
 const make=(tag,to)=>to.appendChild(document.createElement(tag));
 const url=(u,base)=>{try{const x=new URL(u,`https://${base}/`);return x.protocol==='https:'?x.href:''}catch{return ''}};
 const write=(el,t)=>{let at=0;
  for(const m of t.matchAll(/`([^`]+)`|!\[([^\]]*)\]\(([^)\s]+)\)|\[([^\]]+)\]\(([^)\s]+)\)|\*\*(.+?)\*\*|\*([^*\s][^*]*)\*/g)){
   el.append(t.slice(at,m.index));at=m.index+m[0].length;
   if(m[1])make('code',el).textContent=m[1];
   else if(m[3]){const i=make('img',el);i.loading='lazy';i.alt=m[2];i.src=url(m[3],`raw.githubusercontent.com/${repo}/HEAD`)}
   else if(m[5]){const a=make('a',el);a.href=url(m[5],`github.com/${repo}/blob/HEAD`);write(a,m[4])}
   else write(make(m[6]?'strong':'em',el),m[6]||m[7])}
  el.append(t.slice(at));return el};
 const cells=l=>l.replace(/^\||\|$/g,'').split('|').map(c=>c.trim());
 // Left out: notes for whoever builds the app, and Myra's experimental torrent section
 const inside=/^(development|code$|commands|build|workerslab|signed and|adding a|credits|license|experimental torrent)/i;
 const out=document.createDocumentFragment(),rows=text.split(/\r?\n/).map(l=>l.trim());let box=out,skip=false,open=null;
 for(let i=0;i<rows.length;i++){const l=rows[i];let m;
  if(l.startsWith('```')){const code=[];while(++i<rows.length&&!rows[i].startsWith('```'))code.push(rows[i]);if(!skip)make('code',make('pre',box)).textContent=code.join('\n');open=null}
  else if(m=l.match(/^(#{1,6}) +(.+)/)){open=null;const n=m[1].length;if(n<3){skip=n===2&&inside.test(m[2]);box=out}if(n>1&&!skip)write(make(n===2?'h3':'h4',box),m[2])}
  else if(skip)continue;
  else if(!l||/^-{3,}$/.test(l))open=null;
  else if(l==='<details>'){box=make('details',out);open=null}
  else if(l==='</details>'){box=out;open=null}
  else if(m=l.match(/^<summary>(.*)<\/summary>$/))write(make('summary',box),m[1]);
  else if(l[0]==='|'&&/^\|[-: |]+\|$/.test(rows[i+1]||'')){const t=make('table',box),h=make('tr',make('thead',t)),b=make('tbody',t);cells(l).forEach(c=>write(make('th',h),c));
   for(i+=2;rows[i]?.[0]==='|';i++){const tr=make('tr',b);cells(rows[i]).forEach(c=>write(make('td',tr),c))}i--;open=null}
  else if(m=l.match(/^(?:[-*]|(\d+)\.) +(.+)/)){const tag=m[1]?'ol':'ul',last=box.lastElementChild;open=write(make('li',last?.localName===tag?last:make(tag,box)),m[2])}
  else if(open)write(open,' '+l);
  else open=write(make('p',box),l)}
 return out};

// Details: a dialog per app. Without this script the button is a link to the README.
$$('[data-about]').forEach(b=>b.addEventListener('click',async e=>{
 if(e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();
 const d=$('#about-'+b.dataset.about),to=$('.readme',d),state=$('.state',d),repo=d.dataset.repo;d.showModal();$('.body',d).scrollTop=0;
 if(to.dataset.state)return;to.dataset.state='busy';state.textContent='Fetching the rest. No rush.';
 try{const r=await fetch(`https://raw.githubusercontent.com/${repo}/HEAD/README.md`,{signal:AbortSignal.timeout(10000)});if(!r.ok)throw r.status;
  to.replaceChildren(md(await r.text(),repo));state.textContent='';to.dataset.state='done'}
 catch{state.textContent="GitHub didn't answer. The link below has the rest.";to.dataset.state=''}}));
$$('.about').forEach(d=>d.addEventListener('click',e=>{if(e.target===d)d.close()}));
$$('.cmd button').forEach(b=>b.addEventListener('click',async()=>{const c=b.previousElementSibling;
 try{await navigator.clipboard.writeText(c.textContent);b.textContent='Copied'}catch{getSelection().selectAllChildren(c);b.textContent='Selected'}
 setTimeout(()=>b.textContent='Copy',2000)}));
