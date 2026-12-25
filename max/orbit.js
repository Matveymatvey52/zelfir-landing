/* Круг ролей (24.12.2026): фото едут по орбите вокруг ZELFIR. Меняется текст первого экрана — нужная роль сама
   поднимается наверх и увеличивается; нажал на фото — роль выбрана везде; нажал ZELFIR — снова «Кто ты сегодня?».
   Вставляется сборкой внутрь скрипта Максима сразу после его drawOrbit и заменяет только её. */
{
 const PH={client:'img/role-client.webp',pro:'img/role-pro.webp',partner:'img/role-partner.webp'};
 const OFF={client:0,pro:120,partner:240},KS=Object.keys(OFF),RAD=130,CX=200,CY=200;
 const calm=matchMedia('(prefers-reduced-motion:reduce)');
 let A=0,V=0,T=0,cur=null,made=false,seen=true,raf=0,last=0,clock=0;const N={};
 const near=(a,b)=>b+360*Math.round((a-b)/360);            /* ближайший поворот к тому же положению */
 function make(){made=true;
  const svg=$('.orbit svg');svg.setAttribute('role','group');
  svg.querySelector('defs').insertAdjacentHTML('beforeend','<clipPath id="zfclip"><circle r="34.5"/></clipPath>');
  $('#links').innerHTML=KS.map(k=>`<line x1="${CX}" y1="${CY}" x2="${CX}" y2="${CY}" stroke="${R[k].c}" stroke-width="2" class="flow" data-l="${k}"/>`).join('');
  $('#nodes').innerHTML=KS.map(k=>`<g class="node" data-role="${k}"><g class="nb"><circle class="halo" r="48" fill="${R[k].c}" opacity="0"/><circle class="body" r="38" fill="${R[k].c}"/><image href="${PH[k]}" x="-38" y="-38" width="76" height="76" preserveAspectRatio="xMidYMid slice" clip-path="url(#zfclip)"/><circle class="zf-badge" cx="27" cy="27" r="15" fill="${R[k].c}"/><g transform="translate(27 27) scale(.62)">${icons[k]}</g></g><text text-anchor="middle">${R[k].n}</text></g>`).join('');
  KS.forEach(k=>{const g=$(`#nodes [data-role=${k}]`);N[k]={g,b:g.querySelector('.nb'),t:g.querySelector('text'),h:g.querySelector('.halo'),l:$(`#links [data-l=${k}]`),s:1};
   g.onclick=()=>setRole(k,true)});
  const core=svg.querySelectorAll('circle.glow,circle[fill="url(#g1)"]');[...core,svg.querySelector(':scope>text')].forEach(e=>{e.classList.add('core');e.addEventListener('click',()=>setRole(null,false))});
  new MutationObserver(sync).observe(document.body,{attributes:true,attributeFilter:['data-pv','data-role']});
  new IntersectionObserver(es=>{seen=es[es.length-1].isIntersecting;wake()}).observe(svg);
  document.addEventListener('visibilitychange',wake);
 }
 function place(){KS.forEach(k=>{const n=N[k],a=(A+OFF[k]-90)*Math.PI/180,x=CX+RAD*Math.cos(a),y=CY+RAD*Math.sin(a),up=Math.sin(a)+.55;
   n.g.setAttribute('transform',`translate(${x.toFixed(2)} ${y.toFixed(2)})`);n.b.setAttribute('transform',`scale(${n.s.toFixed(3)})`);
   n.t.setAttribute('y',(up<0?-38*n.s-12:38*n.s+22).toFixed(1));n.t.style.opacity=Math.abs(up)<.16?Math.max(0,(Math.abs(up)-.05)/.11):'';
   n.l.setAttribute('x2',x.toFixed(2));n.l.setAttribute('y2',y.toFixed(2))})}
 const want=k=>cur===null?1:cur===k?1.26:.92;
 function sync(){const k=document.body.dataset.pv||document.body.dataset.role||null;if(k===cur&&N.client.set)return;
  if(cur===null||k!==cur)T=k?near(A,-OFF[k]):A;cur=k;N.client.set=1;
  KS.forEach(x=>{const n=N[x];n.g.classList.toggle('off',!!k&&x!==k);n.h.setAttribute('opacity',x===k?.28:0);n.l.setAttribute('stroke-width',x===k?4:2);n.l.setAttribute('opacity',k&&x!==k?.35:.9)});
  $('.orbit .pulse').setAttribute('stroke',k?R[k].c:'#3DDC97');
  if(calm.matches){A=T;KS.forEach(x=>N[x].s=want(x));place()}else wake()}
 function step(t){raf=0;let left=Math.min(.3,(t-last)/1000||0);last=t;
  while(left>0){const dt=Math.min(.016,left);left-=dt;clock+=dt;   /* мелкими шагами: на слабом компьютере скорость та же */
   if(cur===null)T-=9*dt;                                     /* никто не выбран — круг медленно едет */
   const goal=cur===null?T:T+2.5*Math.sin(clock*.9);          /* выбран — встал наверх и чуть дышит */
   V+=(20*(goal-A)-8.6*V)*dt;A+=V*dt;
   KS.forEach(k=>{N[k].s+=(want(k)-N[k].s)*Math.min(1,dt*7)})}
  place();wake()}
 function wake(){if(raf||!seen||document.hidden||calm.matches)return;if(!last||performance.now()-last>400)last=performance.now();raf=requestAnimationFrame(step)}
 drawOrbit=function(){if(!made){make();place()}sync()};
}
