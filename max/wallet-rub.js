/* Рубли в кошельке (24.12.2026). Максим, 09.12: «я бы тут рубли сделал: баллами только 90%, остальное рублями, а рублей у нас нет».
   На счёте есть рубли; остаток после баллов платится со счёта, картой или СБП; списание видно в обоих балансах. */
{
 const R0=1000,PR=3200;let from='acc';
 W.r=R0;W0.unshift(['Пополнение счёта картой','+1 000 ₽']);wLogSet(W0);
 $('.wpay').insertAdjacentHTML('beforeend','<div class="wrubf"><span id="wRl">Остаток рублями</span><div class="rs" id="wFrom" role="group" aria-label="Откуда списать рубли"><button type="button" data-f="acc">Со счёта</button><button type="button" data-f="card">Картой</button><button type="button" data-f="sbp">СБП</button></div></div>');
 $('#wRub').insertAdjacentHTML('afterend','<span class="waft" id="wAftR"></span>');
 const parts=()=>{const p=Math.round(PR*(+$('#payR').value)/100);return{p,r:PR-p}},NM={acc:'со счёта',card:'картой',sbp:'по СБП'};
 const enough=()=>{const x=parts();return x.p<=W.p&&(from!=='acc'||x.r<=W.r)};
 const top=n=>{W.r+=n;wLog('Пополнение счёта картой','+'+fmt(n)+' ₽');wDraw('#wRub');paySync()};
 drawPay=function(){const{p,r}=parts(),v=+$('#payR').value,bp=$('#payBp'),br=$('#payBr');
  $('#payP').textContent=v+'%';bp.style.width='';br.style.width='';bp.style.flex=v?v+' 1 0':'0 0 0';br.style.flex=(100-v)+' 1 0';bp.style.minWidth=v?'96px':'0';br.style.minWidth='72px';
  bp.textContent=v?fmt(p)+' баллов':'';br.textContent=fmt(r)+' ₽'+(v<50?' '+NM[from]:'');
  $('#payT').innerHTML=(v?`<b>${fmt(p)} баллов</b> + `:'Без баллов: ')+`<b>${fmt(r)} ₽</b> ${NM[from]}.`;
  $$('#wFrom button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.f===from))};
 const oldHint=wHint;
 wHint=function(){oldHint();const{p,r}=parts(),h=$('#wHint'),a=$('#wAftR'),v=+$('#payR').value;
  if(p<=W.p&&from==='acc'&&r>W.r){h.innerHTML=`<span>На счёте ${fmt(W.r)} ₽, нужно ${fmt(r)} ₽. Добавь баллов, пополни счёт или заплати картой.</span><span class="hb2"><button type="button" id="wTop">+ Пополнить на ${fmt(Math.ceil((r-W.r)/500)*500)} ₽</button></span>`;h.classList.add('on');$('#wTop').onclick=()=>top(Math.ceil((r-W.r)/500)*500)}
  const show=from==='acc'&&v>0;a.className='waft'+(show?' on'+(r>W.r?' neg':''):'');
  a.innerHTML=!show?'':r>W.r?`не хватает ${fmt(r-W.r)} ₽`:`−${fmt(r)} → останется <b>${fmt(W.r-r)} ₽</b>`;$('#wRub').classList.toggle('dim',show)};
 const oldDraw=wDraw;wDraw=function(fl){oldDraw(fl);$('#aPay').disabled=!enough()};
 paySync=function(){const{p,r}=parts();drawPay();$('#aPayS').textContent=p?fmt(p)+' б. + '+fmt(r)+' ₽':fmt(r)+' ₽ '+NM[from];wHint();$('#aPay').disabled=!enough()};
 $('#payR').oninput=()=>{paySync();award('pay2','Ты попробовал оплату баллами')};
 $('#payR').addEventListener('input',()=>paySync());       /* после старых подписок кошелька */
 $$('#wFrom button').forEach(b=>b.onclick=()=>{from=b.dataset.f;paySync()});
 $('#aPay').onclick=()=>{if(!enough())return;const{p,r}=parts();convSum=0;W.p-=p;if(from==='acc')W.r-=r;
  wLog('Оплачена услуга: '+(p?fmt(p)+' баллов + ':'')+fmt(r)+' ₽ '+NM[from],p?'−'+fmt(p):'−'+fmt(r)+' ₽');stOn(1);wDraw(p?'#wPts':'#wRub');paySync();award('pay',p?'Ты оплатил услугу баллами':'Ты оплатил услугу')};
 $('#wReset').onclick=()=>{W={p:3200,r:R0};from='acc';convSum=0;earnI=0;wLogSet(W0);$('#payR').value=0;stOn(0);wDraw();paySync()};
 wDraw();paySync();
}
