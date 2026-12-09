#!/usr/bin/env python3
"""Лендинг ZELFIR — прокачанный лендинг Максима (09.12.2026).

Владелец: «Мне от тебя нужен 1 вариант — прокаченный его лендинг… Если у него было с цветами разными — так и сделай.
Композицию сильно не меняй». Поэтому основа — файл Максима «ZELFIR_glavnaya.05.12.html» как есть:
  orig/mobile.html  — его телефонная версия (истории сверху и разделы ролей ниже),
  orig/desktop.html — его компьютерная версия (в исходнике была зашита внутрь телефонной).
Сборка ничего не переставляет. Она только:
  1) меняет мелкие фото 800×600 и 400×300 на те же кадры с Unsplash вдвое крупнее (img/*.webp);
  2) подключает его шрифты (Unbounded, Manrope) с нашего сайта вместо Google — из России Google отвечает медленно;
  3) разводит версии по адресам d.html и m.html (раньше компьютерная распаковывалась скриптом из телефонной);
  4) правит слова по встрече 04.12 (REPL);
  5) кладёт поверх его стилей слой прокачки polish-d.css и polish-m.css.
Запуск: python3 max/build.py → index.html (выбирает версию по экрану), d.html, m.html в корне лендинга.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MATCH = json.load(open(os.path.join(HERE, 'src_img', 'match.json')))

# слова по встрече 04.12: «за совет» → «за рекомендацию», «продвигай» → «развивай сеть»; разговорное «абонентка» → «абонентская плата»
REPL = [
    ('Я советую', 'Я рекомендую'),
    ('Сколько дать за совет', 'Сколько дать за рекомендацию'),
    ('Даю за совет', 'Даю за рекомендацию'),
    ('Хороший совет —', 'Хорошая рекомендация —'),
    ('Хороший совет —', 'Хорошая рекомендация —'),
    ('Хороший совет&nbsp;—', 'Хорошая рекомендация&nbsp;—'),
    ('Заказ по твоему совету на', 'Заказ по твоей рекомендации на'),
    ('Советую друзьям', 'Рекомендую друзьям'),
    ('Советую своих', 'Рекомендую своих'),
    ('Запусти свою волну', 'Развивай свою сеть'),
    ('Без абонентки, плата только', 'Без абонентской платы, плата только'),
    ('Без абонентки — плата только', 'Без абонентской платы — плата только'),
    ('Абонентки нет,', 'Абонентской платы нет,'),
    ('1 балл = 1 ₽', '1\u00a0балл\u00a0=\u00a01\u00a0₽'),  # не рвать «1 балл = 1 ₽» по строкам
]

# вставки в разметку компьютерной версии: только наполнение, порядок блоков прежний
INS_D = [
    ('<p>Введи код из приглашения. Ссылка откроет регистрацию сама.</p>',
     '<p>Введи код из приглашения. Ссылка откроет регистрацию сама.</p><div class="zf-ticket" aria-hidden="true"><small>Приглашение в ZELFIR</small><b>ZF-7K2M</b><span>от Ани Смирновой</span></div>'),
    ('<div class="quote" id="msg">Привет! Хочу в ZELFIR. Пришли мне, пожалуйста, приглашение.</div>',
     '<div class="quote" id="msg">Привет! Хочу в ZELFIR. Пришли мне, пожалуйста, приглашение.</div><div class="zf-reply" aria-hidden="true"><b>Аня</b>Держи приглашение: ZF-7K2M</div>'),
]

FONTS = ''.join(
    f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url(fonts/{f}-{sub}-{w}-normal.woff2) format('woff2');unicode-range:{rng}}}"
    for fam, f, ws in (('Unbounded', 'unbounded', (500, 700)), ('Manrope', 'manrope', (400, 500, 600, 700, 800)))
    for w in ws
    for sub, rng in (('cyrillic', 'U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116'), ('latin', 'U+0000-00FF,U+2000-206F,U+20BD,U+2212')))

# какая версия нужна: как у Максима — компьютер, если экран лёжа и шире 1024; #desktop и #mobile запоминают выбор
WANT = ("var h=location.hash.replace('#','');try{if(h==='desktop'||h==='mobile')sessionStorage.setItem('zf-v',h);else if(h==='auto')sessionStorage.removeItem('zf-v')}catch(e){}"
        "var v=null;try{v=sessionStorage.getItem('zf-v')}catch(e){}"
        "var want=v||(matchMedia('(orientation: landscape) and (min-width: 1024px)').matches?'desktop':'mobile');")
GO = "var keep=(location.hash==='#desktop'||location.hash==='#mobile'||location.hash==='#auto')?'':location.hash;"


def router(me):
    other = 'm.html' if me == 'desktop' else 'd.html'
    return (f"<script>(function(){{{WANT}{GO}if(want!=='{me}')location.replace('{other}'+location.search+keep);"
            f"var mq=matchMedia('(orientation: landscape) and (min-width: 1024px)');function chk(){{var v=null;try{{v=sessionStorage.getItem('zf-v')}}catch(e){{}}var w=v||(mq.matches?'desktop':'mobile');if(w!=='{me}')location.replace('{other}'+location.search)}}"
            "if(mq.addEventListener)mq.addEventListener('change',chk);else mq.addListener(chk)})()</script>")


def images(s, name):
    """Зашитые фото → файлы. Порядок совпадает с тем, что разобрали в src_img/match.json."""
    i = [0]
    def rep(m):
        pid = MATCH.get(f'{name}{i[0]}'); i[0] += 1
        return f'img/{pid}.webp' if pid else m.group(0)
    return re.sub(r'data:image/[a-z+]+;base64,[A-Za-z0-9+/=]+', rep, s)


def build(name, out, polish, js=None, ins=()):
    s = open(os.path.join(HERE, 'orig', name + '.html'), encoding='utf-8').read()
    s = images(s, name)
    if name == 'mobile':
        # загрузчик компьютерной версии и второй сторож убираем: их место занимает router()
        s, n = re.subn(r"<script>\(function\(\)\{var h=location\.hash.*?</script>\s*<script>\(function\(\)\{var me='mobile'.*?</script>", lambda m: router('mobile'), s, count=1, flags=re.S)
    else:
        s, n = re.subn(r"<script>\(function\(\)\{var me='desktop'.*?</script>", lambda m: router('desktop'), s, count=1, flags=re.S)
    assert n == 1, 'не нашёл переключатель версий в ' + name
    s = re.sub(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*', '', s)
    s = re.sub(r'<link rel="preconnect" href="https://fonts\.gstatic\.com"[^>]*>\s*', '', s)
    s = re.sub(r'<link href="https://fonts\.googleapis\.com/css2[^"]*" rel="stylesheet">', lambda m: f'<style>{FONTS}</style>', s)
    s = re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2[^"]*">', lambda m: f'<style>{FONTS}</style>', s)
    for a, b in REPL:
        s = s.replace(a, b)
    for a, b in ins:
        assert s.count(a) == 1, 'вставка не нашла место: ' + a[:40]
        s = s.replace(a, b)
    css = open(os.path.join(HERE, polish), encoding='utf-8').read()
    tag = f'<style id="zf-polish">{css}</style>'
    if js:
        tag += '<script>' + open(os.path.join(HERE, js), encoding='utf-8').read() + '</script>'
    s = s.replace('</body>', tag + '\n</body>', 1) if '</body>' in s else s + tag
    s = s.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
    with open(os.path.join(ROOT, out), 'w', encoding='utf-8') as f:
        f.write(s)
    left = len(re.findall(r'data:image/[a-z+]+;base64', s))
    print(out, len(s) // 1024, 'КБ; осталось зашитых фото:', left, '; Google:', 'fonts.googleapis' in s)


INDEX = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex, nofollow"><title>ZELFIR</title><meta name="theme-color" content="#050F0E">
<script>(function(){{{WANT}{GO}location.replace((want==='desktop'?'d.html':'m.html')+location.search+keep)}})()</script>
<style>body{{margin:0;background:#050F0E}}</style></head><body><noscript><p style="font:16px sans-serif;color:#E8FFF5;padding:24px"><a style="color:#3DDC97" href="m.html">Телефонная версия</a> · <a style="color:#3DDC97" href="d.html">Компьютерная версия</a></p></noscript></body></html>'''

if __name__ == '__main__':
    import shutil
    os.makedirs(os.path.join(ROOT, 'img'), exist_ok=True)
    for f in os.listdir(os.path.join(HERE, 'img')):
        shutil.copy(os.path.join(HERE, 'img', f), os.path.join(ROOT, 'img', f))
    build('desktop', 'd.html', 'polish-d.css', 'polish-d.js', INS_D)
    build('mobile', 'm.html', 'polish-m.css')
    with open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(INDEX)
    print('index.html — выбор версии по экрану')
