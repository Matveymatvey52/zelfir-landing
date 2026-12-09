/* Лендинг ZELFIR — интерактив (09.12.2026). Без скрипта страница видна и вкладки работают; здесь — то, что оживляет примеры:
   роль на первом экране переключает вкладки ниже и подпись главной кнопки, ролик ставится на паузу и меняет сюжет,
   примеры «Попробуй в своей роли» и кошелёк считают, формы показывают, что будет дальше. Ничего никуда не отправляется. */
(() => {
  'use strict';
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => [...(r || document).querySelectorAll(s)];
  const rub = n => Math.round(n).toLocaleString('ru-RU').replace(/ /g, ' ');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- роль ---------- */
  const CTA = { c: 'Хочу заказывать спокойно', p: 'Хочу клиентов по рекомендации', r: 'Хочу рекомендовать' };
  function setRole(k) {
    const r = $('#role-' + k); if (r) r.checked = true;
    for (const id of ['pt-', 'tt-']) { const t = $('#' + id + k); if (t) t.checked = true; }
    $$('[data-cta]').forEach(e => { e.textContent = CTA[k]; });
    document.documentElement.dataset.role = k;
    $$('.jc input').forEach(i => { if (i.value === k) i.checked = true; });
    track(k === 'c' ? 'all' : k);
  }
  $$('.role-in').forEach(i => i.addEventListener('change', () => setRole(i.value)));
  document.documentElement.dataset.role = 'c';

  /* ---------- шаги в шапке и кнопка внизу на телефоне ---------- */
  const st = $$('.steps-in span'), bar = $('.steps-bar'), dock = $('.dock');
  let ticking = false;
  function onScroll() {
    ticking = false;
    const max = document.documentElement.scrollHeight - innerHeight, y = scrollY;
    if (bar) bar.style.setProperty('--p', (max > 0 ? Math.min(100, y / max * 100) : 0) + '%');
    let cur = 1; for (const s of $$('[data-step]')) if (s.getBoundingClientRect().top < innerHeight * .45) cur = +s.dataset.step;
    st.forEach(e => e.classList.toggle('on', +e.dataset.st <= cur));
    if (dock) { const j = $('#join'), r = j && j.getBoundingClientRect(); dock.classList.toggle('away', y < innerHeight * .5 || (r && r.top < innerHeight * .9)); }
  }
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  addEventListener('resize', onScroll); onScroll();

  /* ---------- появление при прокрутке: один раз ---------- */
  if ('IntersectionObserver' in window && !reduce) {
    const els = $$('.sec-h, .wc, .pc, .allin, .player, .tracks, .dm, .ct, .req, .wallet, .psteps li, .fq, .jb, .jroles, .other, .terms');
    els.forEach(e => { e.classList.add('rv'); const i = e.parentElement ? [...e.parentElement.children].indexOf(e) : 0; e.style.transitionDelay = Math.min(i, 5) * 70 + 'ms'; });
    const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: .08 });
    els.forEach(e => io.observe(e));
  }

  /* ---------- поиск на первом экране: ведёт к заявке с готовым текстом ---------- */
  $$('[data-find]').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault(); const q = (f.querySelector('input').value || '').trim(), r = $('#reqq');
    if (r && q) r.value = q;
    const c = $('#cat'); if (c) c.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
    if (r) setTimeout(() => r.focus({ preventScroll: true }), 600);
  }));

  /* ---------- ролик ---------- */
  const pl = $('[data-player]');
  let t0 = performance.now(), pausedAt = 0;
  function restart(el) { el.style.animation = 'none'; void el.offsetWidth; el.style.animation = ''; }
  function track(k) {
    if (!pl) return; pl.dataset.track = k;
    $$('.tr-b').forEach(b => b.classList.toggle('on', b.dataset.track === k));
    $$('.sc, .pl-prog i, .vf-coin', pl).forEach(restart); t0 = performance.now(); pl.classList.remove('paused', 'auto');
  }
  if (pl) {
    $$('.tr-b').forEach(b => b.addEventListener('click', () => track(b.dataset.track)));
    const play = $('[data-play]', pl), time = $('.pl-time', pl);
    play.addEventListener('click', () => {
      const p = pl.classList.toggle('paused'); pl.classList.remove('auto'); play.setAttribute('aria-label', p ? 'Смотреть' : 'Пауза');
      if (p) pausedAt = performance.now(); else t0 += performance.now() - pausedAt;
    });
    (function loop(now) { if (!pl.classList.contains('paused')) { const left = 40 - Math.floor(((now - t0) / 1000) % 40); time.textContent = '0:' + String(left).padStart(2, '0'); } requestAnimationFrame(loop); })(performance.now());
    /* за пределами экрана ролик стоит и продолжает с того же места */
    if ('IntersectionObserver' in window) new IntersectionObserver(es => es.forEach(x => {
      if (!x.isIntersecting && !pl.classList.contains('paused')) { pl.classList.add('paused', 'auto'); pausedAt = performance.now(); }
      else if (x.isIntersecting && pl.classList.contains('auto')) { pl.classList.remove('paused', 'auto'); t0 += performance.now() - pausedAt; }
    }), { threshold: .2 }).observe(pl);
  }

  /* ---------- пример заказчика: пять шагов ---------- */
  const dc = $('[data-demo-c]');
  if (dc) {
    const FMT = { live: ['Генеральная уборка', 'Марина · ★ 4,9 · 1,8 км', 3500], online: ['Логотип для кофейни', 'Кирилл, дизайнер · ★ 4,8 · онлайн', 6000] };
    const S = [
      ['Договорились об условиях', 'Состав работы, срок и цена записаны в заказе. Ты и исполнитель видите одно и то же.', 'Оплатить в резерв', 'none'],
      ['{p} ₽ ждут в резерве', 'Деньги списались, но исполнитель их пока не получил. Он видит, что оплата есть, и спокойно берётся за работу.', 'Исполнитель начал работу', 'res'],
      ['Работа идёт', 'Сообщения, фото и файлы — внутри заказа. Если что-то меняется, доплату согласуешь в один клик.', 'Исполнитель сдал работу', 'res'],
      ['Проверь результат', 'Всё хорошо — принимаешь. Нет — просишь доработку или открываешь спор. Деньги остаются в резерве.', 'Принять работу', 'res'],
      ['Готово: оплата у исполнителя', 'Ты принял работу, и деньги ушли исполнителю. Осталось оставить отзыв.', 'Пройти ещё раз', 'done'],
    ];
    let s = 0, fmt = 'live';
    const flow = $('.dm-flow', dc);
    function draw() {
      const f = FMT[fmt], p = rub(f[2]);
      $('[data-fmt-t]', dc).textContent = f[0]; $('[data-fmt-s]', dc).textContent = f[1]; $('[data-fmt-p]', dc).textContent = p + ' ₽';
      $('.vf-res b', dc).textContent = p + ' ₽';
      $('[data-say-t]', dc).textContent = S[s][0].replace('{p}', p); $('[data-say-p]', dc).textContent = S[s][1];
      $('[data-next]', dc).textContent = S[s][2];
      flow.classList.remove('s-none', 's-res', 's-done'); flow.classList.add('s-' + S[s][3]);
      $$('.dm-steps li', dc).forEach((li, i) => { li.classList.toggle('on', i === s && s < 4); li.classList.toggle('done', i < s || s === 4); });
      dc.classList.toggle('online', fmt === 'online');
    }
    $('[data-next]', dc).addEventListener('click', () => { s = s >= 4 ? 0 : s + 1; draw(); });
    $('[data-reset]', dc).addEventListener('click', () => { s = 0; draw(); });
    $$('[data-fmt]', dc).forEach(b => b.addEventListener('click', () => { fmt = b.dataset.fmt; $$('[data-fmt]', dc).forEach(x => x.classList.toggle('on', x === b)); draw(); }));
    draw();
  }

  /* ---------- пример исполнителя: сколько отдать за рекомендацию ---------- */
  const dp = $('[data-demo-p]');
  if (dp) {
    const r = $('[data-pct]', dp), PRICE = 5000;
    const draw = () => { const p = +r.value, rec = PRICE * p / 100;
      $('[data-pct-o]', dp).textContent = p + ' %'; $('[data-sp-you]', dp).textContent = rub(PRICE - rec) + ' ₽'; $('[data-sp-rec]', dp).textContent = rub(rec) + ' баллов';
      $('[data-sp-bar-you]', dp).style.width = (100 - p) + '%'; $('[data-sp-bar-rec]', dp).style.width = p + '%'; };
    r.addEventListener('input', draw); draw();
  }

  /* ---------- пример партнёра: калькулятор баллов ---------- */
  const dr = $('[data-demo-r]');
  if (dr) {
    const n = $('[data-n]', dr), sum = $('[data-s]', dr);
    const draw = () => { $('[data-n-o]', dr).textContent = n.value; $('[data-s-o]', dr).textContent = rub(+sum.value) + ' ₽'; $('[data-res]', dr).textContent = rub(+n.value * +sum.value * .05); };
    n.addEventListener('input', draw); sum.addEventListener('input', draw); draw();
  }

  /* ---------- кошелёк ---------- */
  const w = $('[data-wallet]');
  if (w) {
    const PRICE = 3200, START = 3200;
    let pts = START, rr = 0;
    const share = $('[data-w-share]', w), log = $('[data-w-log]', w), logStart = log.innerHTML;
    const add = (t, v, neg) => { const li = document.createElement('li'); li.innerHTML = `<span>${t}</span><b${neg ? ' class="neg"' : ''}>${v}</b>`; log.prepend(li); while (log.children.length > 4) log.lastElementChild.remove(); };
    function draw() {
      const p = +share.value, byPts = Math.min(pts, Math.round(PRICE * p / 100));
      $('[data-w-pts]', w).textContent = rub(pts); $('[data-w-rub]', w).textContent = rub(rr) + ' ₽';
      $('[data-w-o]', w).textContent = p ? p + ' % баллами' : 'без баллов';
      $('[data-w-txt]', w).textContent = p ? `${rub(byPts)} баллами и ${rub(PRICE - byPts)} ₽ картой или по СБП` : `${rub(PRICE)} ₽ картой или по СБП`;
      $('[data-w-conv]', w).disabled = pts < 1000; $('[data-w-out]', w).disabled = rr <= 0;
    }
    share.addEventListener('input', draw);
    $('[data-w-pay]', w).addEventListener('click', () => { const byPts = Math.min(pts, Math.round(PRICE * +share.value / 100)); pts -= byPts; add(byPts ? 'Оплатил услугу баллами' : 'Оплатил услугу картой', byPts ? '−' + rub(byPts) : rub(PRICE) + ' ₽', true); draw(); });
    $('[data-w-conv]', w).addEventListener('click', () => { if (pts < 1000) return; pts -= 1000; rr += 1000; add('Обменял баллы на рубли', '−1 000', true); draw(); });
    $('[data-w-out]', w).addEventListener('click', () => { if (rr <= 0) return; add('Вывел на свои реквизиты', rub(rr) + ' ₽', true); rr = 0; draw(); });
    $('[data-w-reset]', w).addEventListener('click', () => { pts = START; rr = 0; share.value = 50; log.innerHTML = logStart; draw(); });
    draw();
  }

  /* ---------- заявка в каталоге ---------- */
  const req = $('[data-req]');
  if (req) {
    const inp = $('#reqq'), ok = $('[data-req-ok]', req);
    $$('[data-ex]', req).forEach(b => b.addEventListener('click', () => { inp.value = b.textContent; inp.focus(); }));
    req.addEventListener('submit', e => { e.preventDefault(); const q = inp.value.trim();
      ok.hidden = false; ok.textContent = q ? `Заявка «${q}» появится у исполнителей после входа в ZELFIR. Это макет: никуда не отправлено.` : 'Сначала опиши задачу: одной фразы хватит.'; });
  }

  /* ---------- вход ---------- */
  const okMsg = (box, t) => { const o = $('[data-ok]', box); o.hidden = false; o.textContent = t; };
  const fc = $('[data-j-code]');
  if (fc) fc.addEventListener('submit', e => { e.preventDefault(); const c = ($('[data-code]', fc).value || '').trim().toUpperCase();
    okMsg(fc, /^ZF-?\w{3,}$/.test(c) ? `Код ${c} подходит. На запуске здесь откроется регистрация.` : 'Код выглядит так: ZF-4821. Проверь приглашение.'); });
  const cp = $('[data-copy]');
  if (cp) cp.addEventListener('click', () => { const t = $('[data-msg]').textContent, box = cp.closest('.jb');
    const done = () => okMsg(box, 'Скопировано. Вставь в чат со знакомым.');
    if (navigator.clipboard) navigator.clipboard.writeText(t).then(done, () => okMsg(box, 'Не получилось скопировать. Выдели текст и скопируй вручную.')); else okMsg(box, 'Выдели текст и скопируй вручную.'); });
  const fr = $('[data-j-req]');
  if (fr) fr.addEventListener('submit', e => { e.preventDefault(); const roles = $$('.jc input:checked').map(i => i.nextElementSibling.textContent.toLowerCase());
    okMsg(fr, `Готово. Подберём партнёра${roles.length ? ' для роли: ' + roles.join(', ') : ''}. Это макет: заявка никуда не ушла.`); });
})();
