#!/usr/bin/env python3
"""Лендинг ZELFIR — три варианта оформления на одной концепции Максима (09.12.2026).

Концепция и порядок блоков — из его файла «ZELFIR_glavnaya.05.12.html»: «Кто ты сегодня?» с тремя ролями,
«Узнаёшь себя?», «Почему ZELFIR», ролик «ZELFIR за 40 секунд», демо в своей роли, каталог, «1 балл = 1 ₽»,
вопросы, вход по приглашению. Тексты переписаны, оформление — заново.

Один набор текстов и интерактива (assets/zf.js, assets/base.css), три оформления (a.css, b.css, c.css) и три первых экрана.
Телефон и компьютер — разные раскладки одной страницы: на телефоне короче тексты (класс only-d прячет длинные части),
блоки листаются вбок, внизу закреплена кнопка «Получить приглашение».

Запуск: python3 build.py  →  a/index.html, b/index.html, c/index.html и index.html (выбор варианта с видом телефона и компьютера).
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
APP = 'https://zelfir-production.up.railway.app/'


def img(name, alt='', cls='', pos='', eager=False):
    """Фото: на телефоне — версия 820 px, на компьютере — 1800 px."""
    st = f' style="object-position:{pos}"' if pos else ''
    lazy = '' if eager else ' loading="lazy"'
    return (f'<img class="{cls}" src="../assets/img/{name}-m.webp" srcset="../assets/img/{name}-m.webp 820w, ../assets/img/{name}.webp 1800w" '
            f'sizes="(max-width: 860px) 100vw, 50vw" alt="{alt}"{st}{lazy} decoding="async">')


ICON = {
    'shield': '<path d="M12 3 5 6v5.5c0 4.2 2.9 8 7 9.5 4.1-1.5 7-5.3 7-9.5V6l-7-3Z"/><path d="m9 12 2 2 4-4"/>',
    'lock': '<rect x="5" y="10" width="14" height="10" rx="2.5"/><path d="M8 10V7.5a4 4 0 0 1 8 0V10"/>',
    'check': '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    'x': '<path d="M6 6l12 12M18 6 6 18"/>',
    'tool': '<path d="M14.5 6.5a4 4 0 0 0-5.2 5.2L4 17l3 3 5.3-5.3a4 4 0 0 0 5.2-5.2l-2.4 2.4-2.6-.6-.6-2.6 2.6-2.2Z"/>',
    'users': '<circle cx="9" cy="8.5" r="3.2"/><path d="M3.5 19c.6-3.2 2.8-5 5.5-5s4.9 1.8 5.5 5"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.2c2.4.1 4 1.6 4.5 4.3"/>',
    'play': '<path d="M8 5.5v13l10.5-6.5L8 5.5Z" fill="currentColor" stroke="none"/>',
    'pause': '<path d="M8 5v14M16 5v14" stroke-width="3"/>',
    'search': '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/>',
    'arrow': '<path d="M5 12h13M13 6l6 6-6 6"/>',
    'star': '<path d="m12 3.5 2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9 6.8 19.6l1-5.8L3.5 9.7l5.9-.9L12 3.5Z" fill="currentColor" stroke="none"/>',
    'gift': '<rect x="4" y="9" width="16" height="11" rx="2"/><path d="M4 13h16M12 9v11M12 9c-1.5-3.5-6-3.5-5 0M12 9c1.5-3.5 6-3.5 5 0"/>',
    'coin': '<circle cx="12" cy="12" r="8"/><path d="M10 8.5h3a2.2 2.2 0 0 1 0 4.4h-3V8.5Zm0 4.4V16m-1.5-1.5H13"/>',
    'card': '<rect x="3.5" y="6" width="17" height="12" rx="2.5"/><path d="M3.5 10h17"/>',
    'send': '<path d="M20 4 3.5 11l6.5 2.5L12.5 20 20 4Z"/><path d="m10 13.5 4-4"/>',
    'key': '<circle cx="8" cy="15" r="3.5"/><path d="m10.5 12.5 8-8M16 7l2 2M14 9l1.5 1.5"/>',
    'chat': '<path d="M5 18.5 4 21l3.2-1.3A8 8 0 1 0 4.6 15"/>',
    'pin': '<path d="M12 21s6.5-6 6.5-11a6.5 6.5 0 0 0-13 0c0 5 6.5 11 6.5 11Z"/><circle cx="12" cy="10" r="2.3"/>',
    'globe': '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.5 2.6 3.5 5.5 3.5 8.5s-1 5.9-3.5 8.5c-2.5-2.6-3.5-5.5-3.5-8.5s1-5.9 3.5-8.5Z"/>',
    'refresh': '<path d="M19 12a7 7 0 1 1-2.1-5"/><path d="M19 4.5V9h-4.5"/>',
}


def ic(n, s=20, w=1.8):
    return f'<svg class="ic" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[n]}</svg>'


ROLES = [  # ключ, чего хочет, кто, подпись, фото
    ('c', 'Мне нужна услуга', 'Заказчик', 'Найду исполнителя по совету и заплачу через резерв', 'client'),
    ('p', 'Я оказываю услуги', 'Исполнитель', 'Получаю клиентов по рекомендации, без абонентской платы', 'pro'),
    ('r', 'Я рекомендую', 'Партнёр', 'Советую проверенных людей и получаю баллы', 'partner'),
]

# ---------- первый экран: роли (общая часть всех вариантов) ----------

def role_inputs():
    # переключатель роли стоит в начале страницы: по нему без скрипта меняются картинки первого экрана
    return ''.join(f'<input class="role-in" type="radio" name="role" id="role-{k}" value="{k}"{" checked" if k == "c" else ""} aria-label="{w}">' for k, w, *_ in ROLES)


def role_cards(cls='roles'):
    return f'<div class="{cls}" role="radiogroup" aria-label="Кто ты сегодня">' + ''.join(
        f'<label class="role role-{k}" for="role-{k}"><span class="role-n">{i + 1}</span><span class="role-t"><b>{w}</b><small>{d}</small></span><span class="role-who">{who}</span></label>'
        for i, (k, w, who, d, _) in enumerate(ROLES)) + '</div>'


def find_form(cls='find'):
    return f'''<form class="{cls}" action="#cat" data-find><label class="sr" for="findq">Что нужно сделать</label>
      <span class="find-i">{ic('search', 20)}</span><input id="findq" name="q" type="search" placeholder="Что нужно сделать? Например, собрать шкаф" autocomplete="off" enterkeyhint="search">
      <button class="btn pri" type="submit">Найти</button></form>'''


def hero_cta():
    return f'''<div class="cta"><a class="btn pri lg" href="#join"><span data-cta>Получить приглашение</span>{ic('arrow', 18, 2)}</a>
      <a class="btn ghost lg" href="#video">{ic('play', 16)}ZELFIR за 40 секунд</a></div>'''


LEAD = 'Услуги по совету знакомых. <span class="only-d">Заказывай, работай на себя или рекомендуй — в одном аккаунте. </span>Деньги ждут в резерве, пока ты не примешь работу.'

# ---------- три первых экрана ----------

def hero_a():
    return f'''<section class="hero hero-a" data-step="1">
  <div class="hero-bg" aria-hidden="true"><i class="glow g1"></i><i class="glow g2"></i></div>
  <div class="wrap hero-g">
    <div class="hero-txt">
      <p class="badge"><i></i>Вход по приглашению</p>
      <h1>Кто ты <span class="br">сегодня?</span></h1>
      <p class="lead">{LEAD}</p>
      {role_cards()}
      {find_form()}
      {hero_cta()}
      <p class="note only-d">Роли можно совмещать: аккаунт один.</p>
    </div>
    <div class="orbit" aria-hidden="true">
      <i class="ring r1"></i><i class="ring r2"></i><i class="ring r3"></i>
      <svg class="paths" viewBox="0 0 600 600" preserveAspectRatio="none"><path d="M300 300 L118 150"/><path d="M300 300 L488 168"/><path d="M300 300 L300 520"/></svg>
      <div class="core"><span class="core-l">{ic('lock', 26, 1.8)}</span><b>Резерв</b><small>3 500 ₽</small></div>
      <figure class="node n-c">{img('client', '', '', '50% 18%', True)}<figcaption>Заказчик</figcaption></figure>
      <figure class="node n-p">{img('pro', '', '', '58% 32%', True)}<figcaption>Исполнитель</figcaption></figure>
      <figure class="node n-r">{img('partner', '', '', '58% 40%', True)}<figcaption>Партнёр</figcaption></figure>
      <span class="coin c1">₽</span><span class="coin c2">₽</span>
      <div class="chip ch1">{ic('lock', 16)}<span><b>Оплата в резерве</b><small>исполнитель видит, что деньги есть</small></span></div>
      <div class="chip ch2">{ic('check', 16, 2.4)}<span><b>Работа принята</b><small>оплата ушла исполнителю</small></span></div>
      <div class="chip ch3">{ic('gift', 16)}<span><b>+175 баллов</b><small>Аня посоветовала исполнителя</small></span></div>
    </div>
  </div>
</section>'''


def hero_b():
    pos = {'c': '50% 18%', 'p': '58% 32%', 'r': '60% 40%'}
    panels = ''.join(f'''<label class="tri tri-{k}" for="role-{k}">{img(ph, '', '', pos[k], True)}
        <span class="tri-shade"></span><span class="tri-n">{i + 1}</span>
        <span class="tri-t"><small>{who}</small><b>{w}</b><span class="tri-d">{d}</span></span></label>''' for i, (k, w, who, d, ph) in enumerate(ROLES))
    return f'''<section class="hero hero-b" data-step="1">
  <div class="wrap">
    <div class="hb-top">
      <div><p class="badge"><i></i>Вход по приглашению</p><h1>Кто ты сегодня?</h1></div>
      <p class="lead">{LEAD}</p>
    </div>
    <div class="trip" role="radiogroup" aria-label="Кто ты сегодня">{panels}</div>
    <div class="hb-bot">{find_form()}{hero_cta()}</div>
  </div>
</section>'''


def hero_c():
    return f'''<section class="hero hero-c" data-step="1">
  <div class="hc-panel">
    <div class="hero-bg" aria-hidden="true"><i class="glow g1"></i><i class="glow g2"></i><i class="gridl"></i></div>
    <div class="wrap hero-g">
      <div class="hero-txt">
        <p class="badge"><i></i>Вход по приглашению</p>
        <h1>Кто ты сегодня?</h1>
        <p class="lead">{LEAD}</p>
        {role_cards('roles seg3')}
        {hero_cta()}
        <p class="note only-d">Роли можно совмещать: аккаунт один. Справа — настоящие экраны ZELFIR.</p>
      </div>
      <div class="hc-stage" aria-hidden="true">
        <div class="phone"><i class="notch"></i>
          <img class="scr scr-c" src="../assets/img/app-c_home.webp" alt="" decoding="async">
          <img class="scr scr-p" src="../assets/img/app-e_home.webp" alt="" decoding="async">
          <img class="scr scr-r" src="../assets/img/app-p_home.webp" alt="" decoding="async">
        </div>
        <div class="fl f1 fl-c">{ic('lock', 18)}<span><b>3 780 ₽ ждут в резерве</b><small>получит исполнитель, когда примешь работу</small></span></div>
        <div class="fl f2 fl-c">{ic('check', 18, 2.4)}<span><b>Работа принята</b><small>Шинный центр «Колесо» · ★ 4,9</small></span></div>
        <div class="fl f1 fl-p">{ic('users', 18)}<span><b>Новый клиент по совету</b><small>Ольга · советует Аня</small></span></div>
        <div class="fl f2 fl-p">{ic('lock', 18)}<span><b>Оплата уже в резерве</b><small>можно спокойно ехать на заказ</small></span></div>
        <div class="fl f1 fl-r">{ic('gift', 18)}<span><b>+1 200 баллов</b><small>Аня заказала уборку</small></span></div>
        <div class="fl f2 fl-r">{ic('coin', 18)}<span><b>1 балл = 1 ₽</b><small>у любого исполнителя</small></span></div>
      </div>
    </div>
    <div class="wrap hc-findw">{find_form('find hc-find')}</div>
  </div>
  <svg class="curve" viewBox="0 0 1440 80" preserveAspectRatio="none" aria-hidden="true"><path d="M0 0h1440v20C1080 80 360 80 0 20Z"/></svg>
</section>'''


# ---------- общие блоки ----------

TICK = ['Маникюр', 'Уборка после ремонта', 'Логотип', 'Репетитор по английскому', 'Фотосессия', 'Груминг', 'Настройка ИИ', 'Ремонт ванной',
        'Психолог онлайн', 'Сайт под ключ', 'Сборка мебели', 'Ремонт стиральной машины', 'Стрижка', 'Перевод документов']


def ticker():
    row = ''.join(f'<span>{t}</span>' for t in TICK)
    return f'<div class="tick" aria-hidden="true"><div class="tick-in">{row}{row}</div></div>'


PAINS = {
    'c': [('«Отдал предоплату — исполнитель пропал»', 'Деньги ждут в резерве', 'Исполнитель получит их, только когда ты примешь работу. Не сделали — вернём.'),
          ('«Неделю ищешь исполнителя по чатам»', 'Исполнителей советуют знакомые', 'Цена, сроки и отзывы видны сразу. Переписываться с десятью людьми не нужно.'),
          ('«В конце цена оказалась другой»', 'Цена записана в заказе', 'Доплата появится, только если ты сам её согласовал.')],
    'p': [('«Платишь за рекламу, а клиентов нет»', 'Без абонентской платы', 'Комиссия — только с оплаченного заказа. Нет заказов — нет расходов.'),
          ('«Сделал работу, а клиент не платит»', 'Оплата в резерве до начала', 'Ты видишь, что деньги есть, ещё до выезда. Сдал работу — получил.'),
          ('«Сарафана не хватает»', 'Сарафан работает за тебя', 'Тебя советуют знакомые клиентов. Сколько отдать за рекомендацию, решаешь ты.')],
    'r': [('«Советуешь хороших людей — и ничего»', 'Рекомендация приносит баллы', 'С каждого оплаченного заказа тех, кого ты привёл. 1 балл = 1 ₽.'),
          ('«Неловко советовать: вдруг подведут»', 'Деньги друга под защитой', 'Оплата в резерве до приёмки. Если работа не сделана, друг получит деньги обратно.'),
          ('«Все контакты — в заметках телефона»', 'Свои люди в одном месте', 'Собери специалистов, которым доверяешь, и делись ссылкой на них.')],
}


def pain():
    tabs = ''.join(f'<input class="tab-in" type="radio" name="pt" id="pt-{k}"{" checked" if k == "c" else ""}><label class="tab" for="pt-{k}">{who}</label>' for k, _, who, *_ in ROLES)
    panels = ''
    for k, *_ in ROLES:
        cards = ''.join(f'''<label class="pc"><input type="checkbox"><span class="pc-q"><span class="pc-x">{ic('x', 16, 2.2)}</span><b>{q}</b><span class="pc-btn">Да, это я</span></span>
          <span class="pc-a"><span class="pc-ok">{ic('check', 16, 2.4)}</span><b>{t}</b><span>{a}</span><span class="pc-back">Свернуть</span></span></label>''' for q, t, a in PAINS[k])
        panels += f'<div class="tp tp-{k}">{cards}</div>'
    return f'''<section class="sec pain" id="pain" data-step="1"><div class="wrap">
  <div class="sec-h"><h2>Узнаёшь себя?</h2><p class="lead">Нажми на то, что знакомо, — покажем, как это решается в ZELFIR.</p></div>
  <div class="tabs">{tabs}<div class="tab-panels">{panels}</div></div>
  <a class="other" href="#cat"><span class="other-i">?</span><span><b>Не нашёл себя?</b><small>ZELFIR шире трёх карточек. Загляни в каталог: там больше двухсот направлений.</small></span>{ic('arrow', 18, 2)}</a>
</div></section>'''


WHY = [('c', 'Заказчику', 'Безопасная сделка', 'Вживую и онлайн — одинаково', 'Оплата ждёт в резерве до приёмки: от маникюра до ремонта под ключ. Не сделали — возврат.', 'shield'),
       ('all', 'Всем', 'Свои люди', 'Вход по приглашению', 'За каждого участника кто-то поручился. Это сообщество, а не доска объявлений.', 'users'),
       ('p', 'Исполнителю', 'Сарафан', 'Клиенты по рекомендации', 'Тебя советуют. Абонентской платы нет: комиссия только с оплаченного заказа.', 'tool'),
       ('r', 'Партнёру', '1 балл = 1 ₽', 'За рекомендации', 'Баллы с оплаченных заказов тех, кого ты привёл. Тратишь у любого исполнителя.', 'gift')]
ALL_IN = ['Услуги в городе, по записи, онлайн и большие проекты', 'Один аккаунт: заказывай, работай, рекомендуй', 'Запись без переписки, напоминания приходят сами',
          'Сообщения, файлы и этапы — внутри заказа', 'Самозанятые, ИП и компании с командой', 'Оплата картой, по СБП и баллами']


def why():
    cards = ''.join(f'''<article class="wc wc-{k}"><span class="wc-tag">{tag}</span><span class="wc-i">{ic(i, 24)}</span><h3>{t}</h3><p class="wc-s">{s}</p><p>{x}</p></article>''' for k, tag, t, s, x, i in WHY)
    lst = ''.join(f'<li>{ic("check", 16, 2.4)}{x}</li>' for x in ALL_IN)
    return f'''<section class="sec why" id="why" data-step="2"><div class="wrap">
  <div class="sec-h"><h2>Почему ZELFIR</h2><p class="lead">Четыре причины быть здесь.</p></div>
  <div class="wgrid scroller">{cards}</div>
  <div class="allin"><h3>И всё это в одном аккаунте</h3><ul>{lst}</ul><p class="fine">Плата сервиса и порядок возврата — в публичной оферте.</p></div>
</div></section>'''


# ролик «ZELFIR за 40 секунд»: четыре сцены по 10 секунд, у каждой роли свой сюжет
def v_person(name, role, tag, ph, pos='55% 30%'):
    return f'<div class="vv vv-person"><span class="vv-ph">{img(ph, "", "", pos)}</span><span class="vv-pt"><b>{name}</b><small>{role} · {ic("star", 13)} 4,9</small><em>{tag}</em></span></div>'


def v_flow(state, amount='3 500 ₽'):
    return f'''<div class="vv vv-flow s-{state}"><span class="vf vf-you">{ic('card', 20)}<small>Ты</small></span><i class="vf-l l1"></i>
      <span class="vf vf-res">{ic('lock', 22)}<small>Резерв</small><b>{amount}</b></span><i class="vf-l l2"></i><span class="vf vf-pro">{ic('check', 20, 2.4)}<small>Исполнитель</small></span><span class="vf-coin">₽</span></div>'''


def v_points(n, cap):
    return f'<div class="vv vv-pts"><b>+{n}</b><span>баллов</span><small>{cap}</small></div>'


def v_list(items):
    return '<div class="vv vv-list">' + ''.join(f'<span>{ic("check", 15, 2.4)}{x}</span>' for x in items) + '</div>'


def v_compare():
    rows = [('Марина', '3 500 ₽', 'завтра'), ('Олег', '4 200 ₽', 'сегодня'), ('Студия «Чисто»', '3 900 ₽', 'в пятницу')]
    return '<div class="vv vv-cmp">' + ''.join(f'<span><b>{a}</b><i>{ic("star", 12)} 4,{9 - i}</i><em>{b}</em><small>{c}</small></span>' for i, (a, b, c) in enumerate(rows)) + '</div>'


TRACKS = {
    'all': ('ZELFIR за 40 секунд', [
        ('Нашёл исполнителя по совету знакомых', v_person('Марина', 'уборка', 'Советует Аня', 'cleanflat', '60% 40%')),
        ('Оплатил — деньги ждут в резерве', v_flow('res')),
        ('Принял работу — исполнитель получил оплату', v_flow('done')),
        ('Аня получила баллы за рекомендацию', v_points(175, '1 балл = 1 ₽ · тратит у любого исполнителя'))]),
    'c': ('Заказчику', [
        ('Опиши задачу или выбери готовую услугу', v_list(['Генеральная уборка, 2 комнаты', 'Завтра, после 10:00', 'Дома кот'])),
        ('Сравни цену, срок и отзывы', v_compare()),
        ('Оплати — деньги ждут в резерве', v_flow('res')),
        ('Прими работу — только тогда исполнитель получит деньги', v_flow('done'))]),
    'p': ('Исполнителю', [
        ('Тебя посоветовали — пришёл заказ', v_person('Ольга', 'новый клиент', 'По совету Ани', 'client', '50% 18%')),
        ('Заказ оплачен: деньги в резерве ещё до выезда', v_flow('res', '4 800 ₽')),
        ('Сдал работу — получил оплату', v_flow('done', '4 800 ₽')),
        ('Без абонентской платы', v_list(['Комиссия — только с оплаченного заказа', 'Сколько дать за рекомендацию — решаешь ты', 'Цена для клиента не меняется']))]),
    'r': ('Партнёру', [
        ('Советуешь специалиста, которому доверяешь', v_person('Марина', 'уборка', 'Ты советуешь', 'cleanflat', '60% 40%')),
        ('Друг заказал уборку и принял работу', v_flow('done')),
        ('Тебе — баллы за рекомендацию', v_points(175, 'с оплаченного и принятого заказа')),
        ('Тратишь у любого исполнителя или выводишь в рубли', v_list(['До 90 % цены заказа баллами', '1 балл = 1 ₽', 'Вывод — самозанятым, ИП и компаниям']))]),
}


def video():
    tracks = ''
    for k, (name, scenes) in TRACKS.items():
        sc = ''.join(f'<div class="sc"><p class="sc-t"><span class="sc-n">{i + 1}</span>{t}</p>{v}</div>' for i, (t, v) in enumerate(scenes))
        tracks += f'<div class="trk trk-{k}" data-trk="{k}">{sc}</div>'
    btns = ''.join(f'<button class="tr-b{" on" if k == "all" else ""}" type="button" data-track="{k}"><b>{name}</b><small>{"с чего начать" if k == "all" else "сюжет на 40 секунд"}</small></button>' for k, (name, _) in TRACKS.items())
    return f'''<section class="sec vid" id="video" data-step="2"><div class="wrap">
  <div class="sec-h"><h2>Как это работает</h2><p class="lead">Заказ от выбора до оплаты — за 40 секунд. <span class="only-d">Выбери свою роль: сюжет поменяется.</span></p></div>
  <div class="vid-g">
    <div class="player" data-player data-track="all">
      <div class="pl-screen">{tracks}</div>
      <div class="pl-bar"><button class="pl-play" type="button" aria-label="Пауза" data-play><span class="i-pause">{ic('pause', 18)}</span><span class="i-play">{ic('play', 18)}</span></button>
        <span class="pl-prog"><i></i></span><span class="pl-time">0:40</span></div>
    </div>
    <div class="tracks scroller">{btns}</div>
  </div>
</div></section>'''


def demo():
    tabs = ''.join(f'<input class="tab-in" type="radio" name="tt" id="tt-{k}"{" checked" if k == "c" else ""}><label class="tab" for="tt-{k}">{who}</label>' for k, _, who, *_ in ROLES)
    steps = ['Условия', 'Оплата', 'Работа', 'Сдача', 'Приёмка']
    c = f'''<div class="tp tp-c"><div class="dm dm-c" data-demo-c data-s="0">
      <div class="dm-side"><p class="kick">Твой путь · заказчик</p><h3>От задачи до результата</h3><p class="only-d">Найди услугу, договорись и прими работу. Всё это время деньги ждут в резерве.</p>
        <ol class="dm-steps">{''.join(f'<li data-i="{i}"><b>{s}</b></li>' for i, s in enumerate(steps))}</ol></div>
      <div class="dm-main">
        <div class="seg2" role="group" aria-label="Формат"><button type="button" class="on" data-fmt="live">{ic('pin', 15)}Вживую</button><button type="button" data-fmt="online">{ic('globe', 15)}Онлайн</button></div>
        <div class="dm-card"><span class="dm-ph"><span class="ph-live">{img('cleanflat', '', '', '60% 45%')}</span><span class="ph-online">{img('design', '', '', '50% 50%')}</span></span><span class="dm-ct"><b data-fmt-t>Генеральная уборка</b><small data-fmt-s>Марина · ★ 4,9 · 1,8 км</small></span><b class="dm-price" data-fmt-p>3 500 ₽</b></div>
        {v_flow('none').replace('vv vv-flow', 'vv vv-flow dm-flow')}
        <div class="dm-say"><b data-say-t>Договорились об условиях</b><p data-say-p>Состав работы, срок и цена записаны в заказе. Ты и исполнитель видите одно и то же.</p></div>
        <div class="dm-act"><button class="btn pri" type="button" data-next>Оплатить в резерв</button><button class="lnk" type="button" data-reset>Начать заново</button></div>
      </div></div></div>'''
    p = f'''<div class="tp tp-p"><div class="dm dm-p" data-demo-p>
      <div class="dm-side"><p class="kick">Твой путь · исполнитель</p><h3>Сколько дать за рекомендацию — решаешь ты</h3><p class="only-d">Клиент платит обычную цену. Часть её ты отдаёшь тому, кто тебя посоветовал, — баллами.</p>
        <ul class="dm-ul"><li>{ic('check', 15, 2.4)}Без абонентской платы</li><li>{ic('check', 15, 2.4)}Комиссия — только с оплаченного заказа</li><li>{ic('check', 15, 2.4)}Оплата в резерве до начала работы</li></ul></div>
      <div class="dm-main">
        <div class="calc"><label for="pr-pct">За рекомендацию</label><output data-pct-o>10 %</output><input id="pr-pct" type="range" min="0" max="20" step="1" value="10" data-pct></div>
        <div class="split"><span class="sp-bar"><i class="sp-you" data-sp-bar-you style="width:90%"></i><i class="sp-rec" data-sp-bar-rec style="width:10%"></i></span>
          <div class="sp-legend"><span><i class="d-you"></i>Тебе<b data-sp-you>4 500 ₽</b></span><span><i class="d-rec"></i>Партнёру<b data-sp-rec>500 баллов</b></span><span><i class="d-cl"></i>Клиент платит<b>5 000 ₽</b></span></div></div>
        <p class="fine">Пример для заказа на 5 000 ₽. Комиссия сервиса вычитается из твоей части, её размер — в оферте.</p>
      </div></div></div>'''
    r = f'''<div class="tp tp-r"><div class="dm dm-r" data-demo-r>
      <div class="dm-side"><p class="kick">Твой путь · партнёр</p><h3>Посчитай свои баллы</h3><p class="only-d">Баллы приходят, когда люди, которых ты привёл, заказали услугу и приняли работу. Не за регистрацию.</p>
        <ul class="dm-ul"><li>{ic('check', 15, 2.4)}1 балл = 1 ₽</li><li>{ic('check', 15, 2.4)}Тратишь у любого исполнителя</li><li>{ic('check', 15, 2.4)}Выводишь в рубли по правилам программы</li></ul></div>
      <div class="dm-main">
        <div class="calc"><label for="rc-n">Заказов в месяц у твоих людей</label><output data-n-o>6</output><input id="rc-n" type="range" min="1" max="30" step="1" value="6" data-n></div>
        <div class="calc"><label for="rc-s">Средний чек</label><output data-s-o>4 000 ₽</output><input id="rc-s" type="range" min="1000" max="20000" step="500" value="4000" data-s></div>
        <div class="res"><small>Примерно в месяц</small><b data-res>1 200</b><span>баллов</span></div>
        <p class="fine">Для наглядности: исполнители отдают за рекомендацию 5 %. Это пример, а не обещание дохода: начисления зависят только от настоящих заказов.</p>
      </div></div></div>'''
    return f'''<section class="sec try" id="try" data-step="3"><div class="wrap">
  <div class="sec-h"><h2>Попробуй в своей роли</h2><p class="lead">Короткий пример. Ничего не оплачивается и никуда не отправляется.</p></div>
  <div class="tabs">{tabs}<div class="tab-panels">{c}{p}{r}</div></div>
</div></section>'''


CATS = [('repair', 'Ремонт и дом', '124 услуги', '60% 40%'), ('clean', 'Уборка', '48 услуг', '40% 50%'), ('nails', 'Красота', '52 услуги', '50% 50%'),
        ('edu', 'Обучение', '44 услуги', '55% 40%'), ('design', 'Дизайн и digital', '181 услуга', '50% 50%'), ('help', 'Повседневная помощь', '24 услуги', '40% 30%')]


def catalog():
    tiles = ''.join(f'<a class="ct" href="{APP}" target="_blank" rel="noopener">{img(n, "", "", pos)}<span class="ct-t"><b>{t}</b><small>{c}</small></span></a>' for n, t, c, pos in CATS)
    ex = ['Собрать шкаф из ИКЕА', 'Логотип для кофейни', 'Маникюр в пятницу вечером', 'Репетитор по математике']
    return f'''<section class="sec cat" id="cat" data-step="3"><div class="wrap">
  <div class="sec-h row"><div><h2>Найди услугу или оставь заявку</h2><p class="lead">Цены и отзывы видно без регистрации. <span class="only-d">Не нашёл нужное — опиши задачу, исполнители откликнутся сами.</span></p></div>
    <a class="btn ghost only-d" href="{APP}" target="_blank" rel="noopener">Открыть весь каталог{ic('arrow', 16, 2)}</a></div>
  <div class="cgrid scroller">{tiles}</div>
  <form class="req" data-req><div class="req-t"><b>Не нашёл нужное?</b><small>Опиши задачу своими словами — исполнители пришлют цену и срок.</small></div>
    <div class="req-f"><label class="sr" for="reqq">Задача</label><input id="reqq" type="text" placeholder="Например: повесить три полки в субботу" autocomplete="off"><button class="btn pri" type="submit">Оставить заявку</button></div>
    <div class="req-ex">{''.join(f'<button type="button" data-ex>{x}</button>' for x in ex)}</div><p class="req-ok" data-req-ok hidden></p></form>
</div></section>'''


def points():
    return f'''<section class="sec pts" id="pts" data-step="3"><div class="wrap">
  <div class="sec-h"><h2>1 балл = 1 ₽. И работает везде</h2><p class="lead">Баллы за рекомендации — валюта всего ZELFIR. <span class="only-d">Платишь ими у любого исполнителя, меняешь на рубли и выводишь. </span>Попробуй на кошельке.</p></div>
  <div class="pgrid">
    <div class="wallet" data-wallet>
      <div class="w-top"><b>Кошелёк ZELFIR</b><button class="lnk" type="button" data-w-reset>{ic('refresh', 15)}Сначала</button></div>
      <div class="w-bal"><span><small>Баллы</small><b data-w-pts>3 200</b></span><span><small>Рубли на счёте</small><b data-w-rub>0 ₽</b></span></div>
      <div class="w-pay"><div class="w-row"><span>Услуга за 3 200 ₽</span><output data-w-o>50 % баллами</output></div>
        <input type="range" min="0" max="90" step="10" value="50" aria-label="Доля оплаты баллами" data-w-share>
        <p data-w-txt>1 600 баллами и 1 600 ₽ картой или по СБП</p></div>
      <div class="w-btns"><button class="btn pri" type="button" data-w-pay>Оплатить</button><button class="btn ghost" type="button" data-w-conv>1 000 баллов в ₽</button><button class="btn ghost" type="button" data-w-out>Вывести</button></div>
      <ul class="w-log" data-w-log><li><span>Аня заказала уборку</span><b>+1 200</b></li><li><span>Миша заказал логотип</span><b>+2 000</b></li></ul>
    </div>
    <ol class="psteps scroller">
      <li><b>Получаешь</b><span>С оплаченных заказов людей, которых ты привёл. Не за регистрацию.</span></li>
      <li><b>Тратишь</b><span>У любого исполнителя: баллами можно оплатить до 90 % цены.</span></li>
      <li><b>Меняешь на рубли</b><span>Один к одному, когда удобно.</span></li>
      <li><b>Выводишь</b><span>На свои реквизиты: самозанятым, ИП и компаниям.</span></li>
    </ol>
  </div>
  <details class="terms"><summary>Условия программы «Баллы за рекомендации»<i></i></summary><div class="terms-g">
    <p><b>Не за регистрацию.</b> Регистрация, приглашение и участие бесплатны и баллов не дают. Баллы начисляются только за оплаченный и принятый заказ.</p>
    <p><b>Сроки.</b> После приёмки заказа баллы 10 дней на проверке, потом становятся доступны. Сгорают, если 12 месяцев не было активности.</p>
    <p><b>Без взносов.</b> ZELFIR не берёт плату за вход, не требует покупок и не привлекает деньги участников.</p>
    <p><b>Что такое балл.</b> Внутренняя бонусная единица программы, а не деньги и не ценная бумага. Курс 1 балл = 1 ₽ действует при оплате услуг и обмене.</p>
    <p><b>Откуда баллы.</b> Исполнитель сам закладывает в цену своей услуги вознаграждение за клиента. До 40 % — общий потолок на всю цепочку по одной покупке.</p>
    <p><b>Вывод.</b> Самозанятым, ИП и компаниям — на реквизиты получателя, с комиссией площадки по Правилам программы. Налоги платит получатель.</p>
    <p class="fine">Не обещание дохода: начисления зависят только от настоящих покупок. Полные условия — в Правилах программы.</p></div></details>
</div></section>'''


FAQ = [('Почему вход только по приглашению?', 'Так в ZELFIR приходят люди, за которых кто-то готов поручиться. Если никого не знаешь, оставь заявку внизу страницы: подберём партнёра, и он пришлёт приглашение.'),
       ('Можно посмотреть услуги без регистрации?', 'Да. Каталог, цены и отзывы открыты всем. Заказать можно после входа.'),
       ('Сколько стоит ZELFIR исполнителю?', 'Абонентской платы нет. Сервис берёт комиссию только с оплаченного заказа, её размер указан в оферте.'),
       ('Что будет, если работу не сделали?', 'Деньги лежат в резерве до приёмки. Работы нет — вернём. Если вы с исполнителем не договорились, спор разберёт ZELFIR по переписке и фото в заказе.'),
       ('За что начисляются баллы?', 'За оплаченные и принятые заказы людей, которых ты привёл в ZELFIR. За регистрацию и приглашение баллов нет.'),
       ('Где тратить баллы и как их вывести?', 'У любого исполнителя: до 90 % цены заказа. Самозанятые, ИП и компании могут обменять баллы на рубли 1 к 1 и вывести на свои реквизиты.')]


def faq():
    items = ''.join(f'<details class="fq"{" open" if i == 0 else ""}><summary>{q}<i></i></summary><p>{a}</p></details>' for i, (q, a) in enumerate(FAQ))
    return f'''<section class="sec faq" id="faq" data-step="4"><div class="wrap fgrid">
  <div class="sec-h"><h2>Частые вопросы</h2><p class="lead">Коротко о главном, прежде чем просить приглашение.</p></div>
  <div class="fqs">{items}</div>
</div></section>'''


def join():
    chips = ''.join(f'<label class="jc"><input type="checkbox" name="jr" value="{k}"{" checked" if k == "c" else ""}><span>{who}</span></label>' for k, _, who, *_ in ROLES)
    return f'''<section class="sec join" id="join" data-step="4"><div class="wrap">
  <div class="sec-h"><h2>ZELFIR — по приглашению</h2><p class="lead">Так здесь остаются люди, за которых кто-то готов поручиться. Выбери, как удобнее войти.</p></div>
  <div class="jroles"><span>Кем хочешь быть? <small>Можно сразу всеми: аккаунт один.</small></span><div class="jcs">{chips}</div></div>
  <div class="jgrid">
    <form class="jb" data-j-code><span class="jb-i">{ic('key', 22)}</span><h3>Есть код или ссылка</h3><p>Введи код из приглашения. Ссылка откроет регистрацию сама.</p>
      <label class="fl"><span>Код приглашения</span><input type="text" placeholder="ZF-4821" autocomplete="off" autocapitalize="characters" data-code></label>
      <button class="btn pri" type="submit">Продолжить</button><p class="jb-ok" data-ok hidden></p></form>
    <div class="jb"><span class="jb-i">{ic('chat', 22)}</span><h3>Знаю, кто уже в ZELFIR</h3><p>Отправь знакомому готовое сообщение — он пришлёт личную ссылку.</p>
      <p class="msg" data-msg>Привет! Хочу в ZELFIR. Пришли мне, пожалуйста, приглашение.</p>
      <button class="btn ghost" type="button" data-copy>Скопировать сообщение</button><p class="jb-ok" data-ok hidden></p></div>
    <form class="jb" data-j-req><span class="jb-i">{ic('send', 22)}</span><h3>Никого не знаю</h3><p>Оставь заявку: подберём партнёра, и он пришлёт приглашение.</p>
      <label class="fl"><span>Имя</span><input type="text" autocomplete="given-name" placeholder="Анна" required></label>
      <label class="fl"><span>Телефон</span><input type="tel" autocomplete="tel" placeholder="+7 900 000-00-00" required></label>
      <button class="btn pri" type="submit">Оставить заявку</button><p class="jb-ok" data-ok hidden></p></form>
  </div>
</div></section>'''


def footer():
    return f'''<footer class="ft"><div class="wrap ft-g">
  <div><a class="logo" href="#top"><i class="logo-dot"></i>ZELFIR</a><p>Услуги, работа и рекомендации в одном аккаунте.</p></div>
  <nav aria-label="Ссылки внизу"><a href="#why">Почему ZELFIR</a><a href="#video">Как это работает</a><a href="#cat">Каталог</a><a href="#pts">Баллы</a><a href="#faq">Вопросы</a><a href="#join">Получить приглашение</a></nav>
  <p class="fine ft-legal">«Баллы за рекомендации» — бонусная программа лояльности. Баллы начисляются только за оплаченные и принятые заказы, не за регистрацию и приглашение. Участие бесплатное. Баллы не являются денежными средствами, начисления не гарантированы.<br>© 2026 ZELFIR. Макет для согласования: имена в примерах условные, формы ничего не отправляют.</p>
</div></footer>'''


def header():
    return f'''<header class="hd" id="top"><div class="wrap hd-in">
  <a class="logo" href="#top" aria-label="ZELFIR — наверх"><i class="logo-dot"></i>ZELFIR</a>
  <nav class="nav only-d" aria-label="Разделы"><a href="#why">Почему ZELFIR</a><a href="#video">Как это работает</a><a href="#try">Попробовать</a><a href="#cat">Каталог</a><a href="#pts">Баллы</a><a href="#join">Как попасть</a></nav>
  <div class="hd-act"><a class="hd-cat only-m" href="#cat">{ic('search', 18)}Каталог</a><a class="btn ghost sm" href="{APP}" target="_blank" rel="noopener">Войти</a><a class="btn pri sm only-d" href="#join">Получить приглашение</a></div>
</div>
<div class="steps only-d" aria-hidden="true"><div class="wrap steps-in"><span data-st="1">Кто ты</span><span data-st="2">Как это работает</span><span data-st="3">Твой путь</span><span data-st="4">Как попасть</span></div><i class="steps-bar"></i></div></header>'''


FONTS = {
    'a': [('Unbounded', 'unbounded', (600, 700)), ('Onest', 'onest', (400, 500, 600, 700))],
    'b': [('Noto Serif Display', 'noto-serif-display', (600,)), ('Unbounded', 'unbounded', (600,))],
    'c': [('Unbounded', 'unbounded', (600, 700)), ('Onest', 'onest', (400, 500, 600, 700))],
}
NAMES = {'a': 'Резерв', 'b': 'Свои люди', 'c': 'Приложение'}
THEME = {'a': '#071F1C', 'b': '#F3F5F2', 'c': '#0D3D3A'}
DESC = {
    'a': 'Тёмный изумруд. В центре первого экрана — «резерв»: деньги идут от заказчика в резерв и к исполнителю, за рекомендацию приходят баллы.',
    'b': 'Светлый, на фотографиях людей. Три роли — три больших снимка, выбранный раскрывается. Заголовки антиквой, как у «Речи 360».',
    'c': 'Ближе всего к самому приложению: глубокая изумрудная панель, в телефоне настоящие экраны ZELFIR, они меняются по выбранной роли.',
}


def font_css(v, base='../assets'):
    out = []
    for fam, f, ws in FONTS[v]:
        for w in ws:
            for sub, rng in (('cyrillic', 'U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116'), ('latin', 'U+0000-00FF,U+2000-206F,U+20BD,U+2212')):
                out.append(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url({base}/fonts/{f}-{sub}-{w}-normal.woff2) format('woff2');unicode-range:{rng}}}")
    if v == 'b':  # Golos Text — переменный, 400–900
        for sub, rng in (('cyrillic', 'U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116'), ('latin', 'U+0000-00FF,U+2000-206F,U+20BD,U+2212')):
            out.append(f"@font-face{{font-family:'Golos Text';font-weight:400 900;font-display:swap;src:url({base}/fonts/golos-{sub}.woff2) format('woff2');unicode-range:{rng}}}")
    return '\n'.join(out)


def page(v):
    hero = {'a': hero_a, 'b': hero_b, 'c': hero_c}[v]()
    fam, f, ws = FONTS[v][0]
    return f'''<!doctype html>
<html lang="ru" class="v-{v}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="{THEME[v]}">
<title>ZELFIR — услуги по совету знакомых</title>
<meta name="description" content="Услуги по совету знакомых. Деньги ждут в резерве, пока ты не примешь работу. Вход по приглашению.">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="../assets/fonts/{f}-cyrillic-{ws[0]}-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>{font_css(v)}</style>
<link rel="stylesheet" href="../assets/base.css">
<link rel="stylesheet" href="../assets/{v}.css">
<script>document.documentElement.classList.add('js');if(/[?&]m=1/.test(location.search))document.documentElement.classList.add('force-m')</script>
</head>
<body>
{role_inputs()}
<a class="skip" href="#main">К содержанию</a>
{header()}
<main id="main">
{hero}
{ticker()}
{pain()}
{why()}
{video()}
{demo()}
{catalog()}
{points()}
{faq()}
{join()}
</main>
{footer()}
<a class="dock only-m" href="#join"><span data-cta>Получить приглашение</span>{ic('arrow', 18, 2)}</a>
<script src="../assets/zf.js" defer></script>
</body>
</html>
'''


def chooser():
    cards = ''
    for v in 'abc':
        cards += f'''<section class="vc"><div class="vc-h"><h2><span>{v.upper()}</span>{NAMES[v]}</h2><p>{DESC[v]}</p>
      <div class="vc-l"><a href="{v}/" target="_blank" rel="noopener">Открыть во весь экран</a></div></div>
      <div class="vc-f"><figure class="fr-d"><figcaption>Компьютер, 1512 × 982</figcaption><div class="fr-dw"><iframe src="{v}/" title="Вариант {v.upper()}, компьютер" loading="lazy"></iframe></div></figure>
      <figure class="fr-m"><figcaption>Телефон, 390 × 760</figcaption><div class="fr-mw"><iframe src="{v}/" title="Вариант {v.upper()}, телефон" loading="lazy"></iframe></div></figure></div></section>'''
    return f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>ZELFIR — лендинг, три варианта</title><link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<style>{font_css('c', 'assets')}
:root{{--bg:#E9EEEC;--ink:#0E2321;--mu:#5A6B68;--em:#0F4C4A;--mint:#3DDC97}}
*{{box-sizing:border-box}}body{{margin:0;background:radial-gradient(1200px 600px at 80% -10%,#D6EDE4,transparent 60%),var(--bg);color:var(--ink);font:16px/1.5 Onest,system-ui,sans-serif}}
header{{max-width:1600px;margin:0 auto;padding:40px 24px 8px}}h1{{font:700 clamp(28px,4vw,44px)/1.1 Unbounded,sans-serif;letter-spacing:-.03em;margin:0 0 10px}}
header p{{margin:0;color:var(--mu);max-width:72ch}}.vc{{max-width:1600px;margin:36px auto;padding:0 24px}}
.vc-h{{display:grid;grid-template-columns:auto 1fr;gap:4px 18px;align-items:baseline;margin-bottom:14px}}.vc-h h2{{margin:0;font:700 24px/1.2 Unbounded,sans-serif;display:flex;gap:12px;align-items:center}}
.vc-h h2 span{{display:inline-grid;place-items:center;width:40px;height:40px;border-radius:12px;background:var(--em);color:var(--mint);font-size:18px}}.vc-h p{{margin:0;color:var(--mu)}}
.vc-l{{grid-column:1/-1;display:flex;gap:16px;flex-wrap:wrap}}.vc-l a{{color:var(--em);font-weight:600}}
.vc-f{{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:24px;align-items:start}}figure{{margin:0}}figcaption{{font-size:13px;color:var(--mu);margin-bottom:6px}}
.fr-dw{{position:relative;width:100%;aspect-ratio:1512/982;border-radius:16px;overflow:hidden;background:#fff;box-shadow:0 30px 60px -30px rgba(14,35,33,.45);container-type:inline-size}}
.fr-dw iframe{{position:absolute;left:0;top:0;width:1512px;height:982px;border:0;transform-origin:0 0;transform:scale(calc(100cqw / 1512px * 1px))}}
.fr-mw{{position:relative;width:300px;height:585px;border-radius:36px;overflow:hidden;border:8px solid #0E2321;background:#fff;box-shadow:0 30px 60px -30px rgba(14,35,33,.5)}}
.fr-mw iframe{{position:absolute;left:0;top:0;width:390px;height:760px;border:0;transform-origin:0 0;transform:scale(.7487)}}
@media (max-width:900px){{.vc-f{{grid-template-columns:1fr}}.fr-d{{display:none}}.fr-mw{{margin:0 auto}}}}
</style><script>
/* масштаб окна «компьютер»: страница 1512 px вписывается в ширину рамки */
function fit(){{document.querySelectorAll('.fr-dw').forEach(function(w){{var f=w.querySelector('iframe');f.style.transform='scale('+(w.clientWidth/1512)+')'}})}}
addEventListener('resize',fit);addEventListener('DOMContentLoaded',fit);
</script></head><body><header><h1>Лендинг ZELFIR: три варианта</h1>
<p>Концепция и порядок блоков — Максима. Тексты переписаны, оформление сделано заново. Слева — как видит компьютер, справа — телефон: раскладки у них разные. Выбери вариант, и я доведу его до конца.</p></header>
{cards}</body></html>'''


if __name__ == '__main__':
    for v in 'abc':
        os.makedirs(os.path.join(HERE, v), exist_ok=True)
        with open(os.path.join(HERE, v, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(page(v))
    with open(os.path.join(HERE, 'varianty.html'), 'w', encoding='utf-8') as f:  # 09.12: корень сайта — лендинг Максима (max/build.py), прежние варианты — здесь
        f.write(chooser())
    with open(os.path.join(HERE, 'assets', 'favicon.svg'), 'w', encoding='utf-8') as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="9" fill="#0F4C4A"/><circle cx="16" cy="16" r="6" fill="#3DDC97"/></svg>')
    print('готово: a, b, c и index.html')
