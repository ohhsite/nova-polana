#!/usr/bin/env python3
"""Generuje podstrony nova-polana.pl do katalogu site/.

Uruchom:  python3 tools/build.py
Treści do uzupełnienia są w słownikach SITE i CHOINKI poniżej.
"""
import os, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
VER = '6'  # podbij po zmianie css/js, żeby przeglądarki pobrały nowe pliki

SITE = {
    'name': 'Nova Polana Grill & Chill',
    'url': 'https://nova-polana.pl',
    'address': 'ul. Mikołaja Kopernika 58 C',
    'phone': '887 788 951',
    'tel': '+48887788951',
    'email': 'novapolanagc@gmail.com',
    'facebook': 'https://www.facebook.com/novapolanabialystok',
    'instagram': 'https://www.instagram.com/nova_polana/',
    'messenger': 'https://m.me/novapolanabialystok',
    'maps': 'https://www.google.com/maps/search/?api=1&query=Nova+Polana+Miko%C5%82aja+Kopernika+58C+Bia%C5%82ystok',
    'maps_embed': 'https://www.google.com/maps?q=Miko%C5%82aja+Kopernika+58C,+Bia%C5%82ystok&output=embed',
}

# ---- SPRZEDAŻ CHOINEK – uzupełnij, puste pola się nie wyświetlają ----
CHOINKI = {
    'godziny': [],   # np. [('pon–pt', '10:00–19:00'), ('sob–niedz', '9:00–18:00')]
    'ceny': [
        ('Świerk pospolity', '120–200 zł'),
        ('Świerk kłujący', '150–230 zł'),
        ('Jodła standard', '250–300 zł'),
        ('Jodła prima', '350–400 zł'),
        ('Jodła w donicy', '180 zł'),
    ],
    'dodatki': [
        ('Stojak plastikowy', '50 zł'),
        ('Dostawa na terenie Białegostoku', '50 zł'),
        ('Wniesienie choinki', '50 zł'),
    ],
    'gatunki': ['świerk pospolity', 'świerk kłujący', 'jodła (standard i prima)', 'jodła w donicy'],
    'do_kiedy': '',  # np. 'do 23 grudnia'
}

NAV = [('/', 'Start'), ('/choinki', 'Choinki'), ('/imprezy', 'Co organizujemy'), ('/miejsce', 'Miejsce i atrakcje'), ('/kontakt', 'Kontakt')]

IC = {
 'fb': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8h3V4h-3c-2.8 0-4.5 1.8-4.5 4.6V11H7v4h2.5v9h4v-9H16l.6-4h-3.1V9c0-.6.4-1 1-1z"/></svg>',
 'ig': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 'msg': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2C6.4 2 2 6.1 2 11.4c0 2.9 1.4 5.5 3.7 7.2V22l3.4-1.9c.9.3 1.9.4 2.9.4 5.6 0 10-4.1 10-9.4S17.6 2 12 2zm1 12.6-2.5-2.7-5 2.7 5.5-5.8 2.6 2.7 4.9-2.7-5.5 5.8z"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 22s7-6.3 7-12a7 7 0 1 0-14 0c0 5.7 7 12 7 12z"/><circle cx="12" cy="10" r="2.6"/></svg>',
 'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>',
 'clock': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'tree': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M12 2l4 6h-2.5l4 6H15l4 5H5l4-5H6.5l4-6H8z"/><path d="M12 19v3"/></svg>',
 'car': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 13l2-6h14l2 6v5H3z"/><circle cx="7.5" cy="16" r="1.5"/><circle cx="16.5" cy="16" r="1.5"/><path d="M3 13h18"/></svg>',
 'hand': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M7 11V5.5a1.5 1.5 0 0 1 3 0V10m0-1V4a1.5 1.5 0 0 1 3 0v6m0-4.5a1.5 1.5 0 0 1 3 0V11m0-3a1.5 1.5 0 0 1 3 0v6a7 7 0 0 1-7 7h-1a6 6 0 0 1-5-2.7L4 14.5a1.6 1.6 0 0 1 2.6-1.8L7 13"/></svg>',
}

TREE_ART = '''<svg class="tree" viewBox="0 0 80 100" aria-hidden="true"><path d="M40 4l7 9" stroke="#D5B06B" stroke-width="0"/><path d="M40 2l3.5 7.5 8 .8-6 5.3 1.8 7.9L40 19.3l-7.3 4.2 1.8-7.9-6-5.3 8-.8z" fill="#D5B06B"/><path d="M40 20l16 22h-8l16 20h-9l17 22H8l17-22h-9l16-20h-8z" fill="#2F5D3A"/><path d="M40 20l16 22h-8l16 20h-9l17 22H40z" fill="#244a2e"/><rect x="35" y="84" width="10" height="12" rx="2" fill="#5a3320"/><g fill="#F4E9D3"><circle cx="34" cy="48" r="2.6"/><circle cx="48" cy="66" r="2.6"/><circle cx="28" cy="74" r="2.6"/></g><g fill="#D5B06B"><circle cx="46" cy="44" r="2.4"/><circle cx="32" cy="62" r="2.4"/><circle cx="54" cy="78" r="2.4"/></g></svg>'''

FP = ' fetchpriority="high"'
AC = ' aria-current="page"'

def e(s): return html.escape(s, quote=True)

def photo(name, alt, sizes='(max-width:900px) 100vw, 50vw', eager=False):
    return (f'<img src="/img/foto/{name}-1280.webp" srcset="/img/foto/{name}-640.webp 640w, /img/foto/{name}-1280.webp 1280w, /img/foto/{name}-1920.webp 1920w" '
            f'sizes="{sizes}" alt="{e(alt)}" loading="{"eager" if eager else "lazy"}" decoding="async"{FP if eager else ""}>')

def soc():
    return (f'<div class="soc"><a href="{SITE["facebook"]}" target="_blank" rel="noopener" aria-label="Facebook">{IC["fb"]}</a>'
            f'<a href="{SITE["instagram"]}" target="_blank" rel="noopener" aria-label="Instagram">{IC["ig"]}</a></div>')

def page(slug, title, desc, body, og='plener', xmas=False):
    cur = '/' + ('' if slug == 'index' else slug)
    nav = ''.join(
        f'<a href="{h}"{AC if h == cur else ""}>'
        + (f'<span class="pill">{t} <i>sezon</i></span>' if h == '/choinki' else t) + '</a>'
        for h, t in NAV if h != '/')
    canon = SITE['url'] + ('/' if slug == 'index' else '/' + slug)
    ld = ('{"@context":"https://schema.org","@type":"LocalBusiness","name":"Nova Polana Grill & Chill","url":"https://nova-polana.pl/",'
          '"telephone":"+48887788951","email":"novapolanagc@gmail.com","image":"https://nova-polana.pl/img/og.jpg",'
          '"address":{"@type":"PostalAddress","streetAddress":"ul. Mikołaja Kopernika 58 C","addressLocality":"Białystok","addressCountry":"PL"},'
          '"sameAs":["https://www.facebook.com/novapolanabialystok","https://www.instagram.com/nova_polana/"]}')
    return f'''<!doctype html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE['url']}/img/{'og-choinki' if xmas else 'og'}.jpg">
<meta property="og:url" content="{canon}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pl_PL">
<meta name="theme-color" content="#1f140d">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css?v={VER}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Przejdź do treści</a>
<header class="hdr">
  <div class="wrap in">
    <a class="brand" href="/" aria-label="Nova Polana – strona główna"><img src="/img/emblem-cream.svg" alt=""><span><b>Nova Polana</b><small>GRILL &amp; CHILL</small></span></a>
    <nav class="nav" id="nav" aria-label="Menu główne">
      {nav}
      {soc()}
      <a class="btn btn-gold m" href="tel:{SITE['tel']}">{IC['phone'].replace('<svg', '<svg width="18" height="18"')} {SITE['phone']}</a>
    </nav>
    <a class="btn btn-gold call" href="tel:{SITE['tel']}">{SITE['phone']}</a>
    <button class="burger" aria-label="Menu" aria-controls="nav" aria-expanded="false"><span></span><span></span><span></span></button>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="ftr">
  <div class="wrap">
    <div class="cols">
      <div>
        <a class="brand" href="/"><img src="/img/emblem-gold.svg" alt=""><span><b>Nova Polana</b><small>GRILL &amp; CHILL</small></span></a>
        <p>Przestrzeń plenerowa i namioty eventowe w Białymstoku. Imprezy okolicznościowe, wydarzenia firmowe, a w grudniu – sprzedaż choinek.</p>
        {soc()}
      </div>
      <div><h4>Strony</h4><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
      <div><h4>Kontakt</h4><ul>
        <li><a href="tel:{SITE['tel']}">tel. {SITE['phone']}</a></li>
        <li><a href="mailto:{SITE['email']}">{SITE['email']}</a></li>
        <li><a href="{SITE['messenger']}" target="_blank" rel="noopener">Messenger</a></li>
      </ul></div>
      <div><h4>Dojazd</h4><ul>
        <li>{SITE['address']}</li><li>Białystok</li>
        <li><a href="{SITE['maps']}" target="_blank" rel="noopener">Wyznacz trasę ↗</a></li>
      </ul></div>
    </div>
    <div class="bot"><span>© <span id="yr">2026</span> Nova Polana Grill &amp; Chill</span><span>Białystok · Kopernika 58 C</span></div>
  </div>
</footer>
<script src="/js/main.js?v={VER}"></script>
<script>document.getElementById('yr').textContent=new Date().getFullYear()</script>
</body>
</html>
'''

def hero(kicker, title, lead, img, alt, btns='', meta='', short=True, xmas=False):
    snow = ('<canvas id="snow" aria-hidden="true"></canvas>' + TREE_ART.replace('class="tree"', 'class="hero-tree"')) if xmas else ''
    return f'''<section class="hero{' short' if short else ''}{' xmas' if xmas else ''}">
  <div class="bg">{photo(img, alt, '100vw', True)}</div>{snow}
  <div class="wrap">
    <div class="kicker">{kicker}</div>
    <h1 class="h1">{title}</h1>
    <p class="lead">{lead}</p>
    {meta}
    {f'<div class="btns">{btns}</div>' if btns else ''}
  </div>
</section>'''

def faq(items):
    return '<div class="faq">' + ''.join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'

def cta(kicker, title, lead, btns, red=False):
    return f'''<section><div class="wrap"><div class="cta{' red' if red else ''} rv">
  <div class="kicker">{kicker}</div><h2 class="h2">{title}</h2><p class="lead">{lead}</p><div class="btns">{btns}</div>
</div></div></section>'''

B_CALL = f'<a class="btn btn-gold" href="tel:{SITE["tel"]}">Zadzwoń: {SITE["phone"]}</a>'
B_MSG = f'<a class="btn btn-ghost" href="{SITE["messenger"]}" target="_blank" rel="noopener">Napisz na Messengerze</a>'
B_MAP = f'<a class="btn btn-ghost" href="{SITE["maps"]}" target="_blank" rel="noopener">Wyznacz trasę</a>'

OCCASIONS = [
    ('wesele', 'Wesela i poprawiny', 'Wesele w plenerze albo poprawiny pod namiotem – z przygotowaną przestrzenią, dopasowanym cateringiem i obsługą w ustalonym zakresie.',
     ['Namiot z miejscami siedzącymi i parkietem', 'Menu i obsługa dopasowane do Was', 'Strefa chill &amp; grill i atrakcje dla dzieci']),
    ('ogrod', 'Imprezy firmowe i integracje', 'Spotkania integracyjne i wydarzenia firmowe. Łączymy catering, strefę grillową i atrakcje dopasowane do programu i liczby uczestników.',
     ['Przestrzeń na spotkania i integracje', 'Grill, ognisko i strefy wypoczynku', 'Catering i zakres wydarzenia ustalany indywidualnie']),
    ('party', 'Urodziny i przyjęcia', 'Urodziny, imieniny i przyjęcia rodzinne. Ustalamy menu, aranżację i atrakcje, a potem realizujemy wszystko na miejscu.',
     ['Urodziny, imieniny, przyjęcia rodzinne', 'Dmuchańce i przestrzeń do zabawy dla dzieci', 'Aranżacja dopasowana do charakteru spotkania']),
    ('wieczor', 'Wigilie firmowe i spotkania świąteczne', 'Zamknięty termin tylko dla Twojego zespołu lub rodziny: jedzenie, ciepłe napoje, ognisko i muzyka w świątecznej oprawie.',
     ['Namiot w świątecznej aranżacji', 'Ognisko i ciepłe napoje', 'Menu świąteczne do ustalenia']),
]

# ================= STRONA GŁÓWNA =================
def p_index():
    cards = ''.join(f'''<a class="card rv" href="{h}"><div class="ph">{photo(img, alt, '(max-width:640px) 100vw, 33vw')}</div>
      <div class="bd">{f'<span class="tag {tc}">{tag}</span>' if tag else ''}<h3>{t}</h3><p>{d}</p><span class="more">{m} →</span></div></a>'''
      for h, img, alt, tag, tc, t, d, m in [
        ('/choinki', 'plener', 'Teren Nova Polana', 'Sezon świąteczny', 'red', 'Sprzedaż choinek', 'Świerki i jodły od 120 zł, także w donicy. Przyjedź na Kopernika 58 C albo zamów dostawę po Białymstoku.', 'Zobacz szczegóły'),
        ('/imprezy', 'wesele', 'Namiot przygotowany na przyjęcie', '', '', 'Co organizujemy', 'Wesela i poprawiny, imprezy firmowe, urodziny, przyjęcia rodzinne i wigilie firmowe – w plenerze i pod namiotem.', 'Poznaj ofertę'),
        ('/miejsce', 'relaks', 'Jacuzzi i sauna w strefie relaksu', '', '', 'Miejsce i atrakcje', 'Zielona polana, namioty eventowe, grill, ognisko, jacuzzi, sauna i atrakcje dla dzieci. Zobacz galerię.', 'Zobacz miejsce'),
      ])
    body = hero('Białystok · Kopernika 58 C', 'Nova Polana <em>Grill &amp; Chill</em>',
        'Przestrzeń plenerowa w Białymstoku – organizujemy imprezy okolicznościowe i wydarzenia firmowe, a w grudniu sprzedajemy świąteczne choinki.',
        'plener', 'Teren Nova Polana w Białymstoku', btns=f'<a class="btn btn-gold" href="/choinki">Kup choinkę</a><a class="btn btn-ghost" href="/imprezy">Zorganizuj imprezę</a>', short=False)
    body += f'''
<section class="season"><div class="wrap in">
  {TREE_ART}
  <div><b>Sezon na choinki – tutaj kupisz super choinkę!</b><p>Świerki i jodły od 120 zł · dostawa po Białymstoku · ul. Kopernika 58 C</p></div>
  <a class="btn btn-gold" href="/choinki">Choinki →</a>
</div></section>

<section><div class="wrap">
  <div class="center rv"><div class="kicker">Nova Polana</div><h2 class="h2">Co u nas <em>znajdziesz</em></h2>
  <p class="lead">Wybierz, czego szukasz – każda część ma swoją stronę ze szczegółami.</p></div>
  <div class="grid g3" style="margin-top:44px">{cards}</div>
</div></section>

<section class="dark"><div class="wrap split">
  <div class="rv"><div class="kicker">Organizacja imprez</div><h2 class="h2">Twoje wydarzenie, <em>nasza polana</em></h2>
    <p class="lead">Zajmujemy się organizacją na miejscu: od aranżacji przestrzeni, przez catering i obsługę, po atrakcje dla gości. Ty ustalasz, co ma się wydarzyć – my dbamy o resztę.</p>
    <ul class="ticks"><li>Namioty eventowe na przyjęcia i imprezy</li><li>Catering i obsługa dopasowane do budżetu</li><li>Grill, ognisko, jacuzzi, sauna, dmuchańce</li></ul>
    <div class="btns"><a class="btn btn-gold" href="/imprezy">Zobacz, co organizujemy</a><a class="btn btn-ghost" href="/kontakt">Zapytaj o termin</a></div>
  </div>
  <div class="photo rv">{photo('wieczor', 'Wieczorna impreza pod namiotem')}</div>
</div></section>
''' + cta('Kontakt', 'Zadzwoń albo <em>napisz</em>', 'Odpowiemy na pytania o choinki, wolne terminy i organizację imprezy.', B_CALL + f'<a class="btn btn-ghost" href="/kontakt">Formularz kontaktowy</a>')
    return page('index', 'Nova Polana Grill & Chill · Białystok – imprezy, wydarzenia, choinki',
        'Nova Polana Grill & Chill w Białymstoku (Kopernika 58 C): organizacja wesel, imprez firmowych i urodzin w plenerze i pod namiotem oraz sprzedaż choinek.', body)

# ================= CHOINKI =================
def p_choinki():
    C = CHOINKI
    hours = ''.join(f'<div class="row"><span>{d}</span><b>{h}</b></div>' for d, h in C['godziny'])
    prices = ''.join(f'<div class="row"><span>{d}</span><b>{p}</b></div>' for d, p in C['ceny'])
    extras = ''.join(f'<div class="row"><span>{d}</span><b>{p}</b></div>' for d, p in C['dodatki'])
    kiedy = 'Godziny sprzedaży – zadzwoń lub napisz' if not C['godziny'] else 'Godziny w tabeli poniżej'
    body = hero('Sezon świąteczny · Kopernika 58 C', 'Tutaj kupisz <em>super choinkę</em>',
        'Świerki i jodły na święta – cięte i w donicy, od 120 zł. Przyjedź, wybierz drzewko, które Ci się podoba, albo zamów dostawę po Białymstoku.',
        'plener', 'Teren Nova Polana', btns=B_CALL + '<a class="btn btn-ghost" href="#cennik">Zobacz cennik</a>',
        meta=f'<div class="meta"><span>{IC["pin"]}{SITE["address"]}, Białystok</span><span>{IC["phone"]}{SITE["phone"]}</span>'
             + (f'<span>{IC["clock"]}{C["do_kiedy"]}</span>' if C['do_kiedy'] else '') + '</div>', xmas=True)
    body += f'''
<section><div class="wrap">
  <div class="center rv"><div class="kicker" style="color:var(--red)">Sprzedaż choinek</div><h2 class="h2">Świąteczne drzewko <em>bez stresu</em></h2>
  <p class="lead">Wszystkie choinki stoją na miejscu – możesz je obejrzeć z każdej strony i wybrać tę jedyną.{(' Mamy m.in.: ' + ', '.join(C['gatunki']) + '.') if C['gatunki'] else ''}</p></div>
  <div class="facts">
    <div class="fact rv">{IC['pin']}<b>Gdzie?</b><small>{SITE['address']}<br>Białystok</small></div>
    <div class="fact rv">{IC['clock']}<b>Kiedy?</b><small>{C['do_kiedy'] + '<br>' if C['do_kiedy'] else ''}{kiedy}</small></div>
    <div class="fact rv">{IC['tree']}<b>Jakie?</b><small>świerki i jodły<br>od 120 zł</small></div>
    <div class="fact rv">{IC['phone']}<b>Dostawa?</b><small>po Białymstoku – 50 zł<br>wniesienie – 50 zł</small></div>
  </div>
</div></section>

<section class="green-band"><div class="wrap">
  <div class="center rv"><div class="kicker">Jak to wygląda</div><h2 class="h2">Trzy kroki do <em>choinki</em></h2></div>
  <div class="steps">
    <div class="rv"><h3>Przyjedź</h3><p>Wpadnij na Nova Polana przy ul. Kopernika 58 C w Białymstoku. Przed przyjazdem możesz zadzwonić i zapytać o dostępne drzewka.</p></div>
    <div class="rv"><h3>Wybierz</h3><p>Obejrzyj choinki na miejscu i wybierz wielkość oraz kształt, który pasuje do Twojego salonu.</p></div>
    <div class="rv"><h3>Zabierz lub zamów dostawę</h3><p>Płacisz na miejscu i zabierasz drzewko albo zamawiasz dostawę po Białymstoku (50 zł) – możemy też wnieść choinkę do mieszkania (50 zł).</p></div>
  </div>
</div></section>
'''
    if hours or prices or extras:
        body += '<section id="cennik"><div class="wrap grid g2" style="align-items:start">'
        if prices: body += f'<div class="rv"><div class="kicker" style="color:var(--red)">Cennik</div><h2 class="h2">Ceny <em>choinek</em></h2><div class="prices">{prices}</div><p class="note">Cena w podanym przedziale zależy od wielkości i kształtu drzewka.</p></div>'
        if extras: body += f'<div class="rv"><div class="kicker" style="color:var(--red)">Dodatki i dostawa</div><h2 class="h2">Przywieziemy <em>pod drzwi</em></h2><div class="prices">{extras}</div><p class="note">Dostawę i wniesienie zamówisz telefonicznie: <a href="tel:{SITE["tel"]}">{SITE["phone"]}</a>.</p></div>'
        if hours: body += f'<div class="rv"><div class="kicker" style="color:var(--red)">Godziny</div><h2 class="h2">Kiedy <em>otwarte</em></h2><div class="prices">{hours}</div></div>'
        body += '</div></section>'
    body += f'''
<section style="padding-top:0"><div class="wrap">
  <div class="center rv" style="padding-top:clamp(64px,9vw,112px)"><div class="kicker" style="color:var(--red)">Pytania</div><h2 class="h2">Warto <em>wiedzieć</em></h2></div>
  {faq([
    ('Gdzie kupię choinkę?', f'Na terenie Nova Polana, ul. Mikołaja Kopernika 58 C w Białymstoku. <a href="{SITE["maps"]}" target="_blank" rel="noopener">Wyznacz trasę w Google Maps</a>.'),
    ('W jakich godzinach można przyjechać?', ('Aktualne godziny sprzedaży znajdziesz w tabeli powyżej.' if C['godziny'] else f'Zadzwoń pod <a href="tel:{SITE["tel"]}">{SITE["phone"]}</a> lub napisz na Messengerze – podamy aktualne godziny sprzedaży.')),
    ('Ile kosztuje choinka?', ('Orientacyjne ceny znajdziesz w cenniku powyżej – ostateczna cena zależy od wielkości i kształtu drzewka.' if C['ceny'] else 'Cena zależy od gatunku, wielkości i kształtu drzewka. Zadzwoń lub napisz – podamy aktualne ceny.')),
    ('Czy dowozicie choinki?', f'Tak – dostawa na terenie Białegostoku kosztuje 50 zł, a wniesienie choinki do mieszkania dodatkowe 50 zł. Zamów telefonicznie: <a href="tel:{SITE["tel"]}">{SITE["phone"]}</a>.'),
    ('Czy kupię u Was stojak?', 'Tak, na miejscu jest plastikowy stojak na choinkę – 50 zł.'),
    ('Czy mogę zarezerwować choinkę wcześniej?', f'Zapytaj telefonicznie lub na Messengerze – ustalimy, czy da się odłożyć wybrane drzewko.'),
    ('Jak dbać o choinkę, żeby długo postała?', 'Przed wstawieniem do stojaka podetnij pień o 2–3 cm, postaw drzewko w stojaku z wodą i regularnie ją uzupełniaj. Nie ustawiaj choinki tuż przy kaloryferze ani kominku.'),
  ])}
</div></section>
''' + cta('Choinki', 'Do zobaczenia <em>na polanie!</em>', f'{SITE["address"]}, Białystok. Masz pytanie o choinki? Zadzwoń lub napisz.', B_CALL + B_MSG, red=True)
    return page('choinki', 'Choinki Białystok – sprzedaż choinek · Nova Polana, Kopernika 58 C',
        'Tutaj kupisz super choinkę! Świerki i jodły od 120 zł, jodła w donicy, stojaki i dostawa po Białymstoku – Nova Polana, ul. Kopernika 58 C.', body, xmas=True)

# ================= CO ORGANIZUJEMY =================
def p_imprezy():
    cards = ''.join(f'''<article class="card rv"><div class="ph">{photo(img, t, '(max-width:640px) 100vw, 50vw')}</div>
      <div class="bd"><h3>{t}</h3><p>{d}</p><ul>{''.join(f'<li>{x}</li>' for x in li)}</ul>
      <a class="more" href="/kontakt?temat={e(t)}">Zapytaj o termin →</a></div></article>''' for img, t, d, li in OCCASIONS)
    body = hero('Co organizujemy', 'Imprezy <em>w plenerze i pod namiotem</em>',
        'Wesela, poprawiny, urodziny, przyjęcia rodzinne i wydarzenia firmowe w Białymstoku. Zajmujemy się organizacją na miejscu – od aranżacji, przez catering, po atrakcje.',
        'wesele', 'Namiot przygotowany na przyjęcie weselne', btns=f'<a class="btn btn-gold" href="/kontakt">Zapytaj o termin</a>' + B_CALL.replace('btn-gold', 'btn-ghost'))
    body += f'''
<section><div class="wrap">
  <div class="center rv"><div class="kicker">Oferta</div><h2 class="h2">Na każdą <em>okazję</em></h2>
  <p class="lead">Każde wydarzenie przygotowujemy indywidualnie – cena zależy od liczby gości, cateringu i dodatków.</p></div>
  <div class="grid g2" style="margin-top:44px">{cards}</div>
</div></section>

<section class="dark"><div class="wrap">
  <div class="center rv"><div class="kicker">Krok po kroku</div><h2 class="h2">Od pomysłu do <em>gotowego wydarzenia</em></h2></div>
  <div class="steps">
    <div class="rv"><h3>Zapytaj o termin</h3><p>Podaj rodzaj wydarzenia, datę i orientacyjną liczbę gości – przez formularz, telefon lub Messengera.</p></div>
    <div class="rv"><h3>Ustalamy szczegóły</h3><p>Omawiamy przestrzeń, catering, aranżację i atrakcje. Przygotowujemy indywidualną ofertę.</p></div>
    <div class="rv"><h3>Bawicie się</h3><p>Po akceptacji oferty i potwierdzeniu terminu organizujemy uzgodnione elementy wydarzenia na miejscu.</p></div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="center rv"><div class="kicker">Pytania</div><h2 class="h2">Często <em>zadawane pytania</em></h2></div>
  {faq([
    ('Jakie imprezy można u Was zorganizować?', 'Wesela i poprawiny, urodziny i imieniny, imprezy firmowe i integracyjne, wigilie firmowe, przyjęcia rodzinne oraz kameralne spotkania przy ognisku.'),
    ('Czy przyjęcie może odbyć się pod namiotem?', 'Tak. Do dyspozycji jest przestrzeń plenerowa i namioty imprezowe. Szczegóły aranżacji oraz warunki na wybrany termin uzgadniamy indywidualnie.'),
    ('Czy można zamówić catering?', 'Tak. Menu, zakres obsługi i budżet dopasowujemy podczas rozmowy o wydarzeniu.'),
    ('Jakie atrakcje są na miejscu?', 'Strefy wypoczynku, grill, miejsce na ognisko, jacuzzi, sauna oraz atrakcje dla dzieci. Zakres korzystania z atrakcji ustalamy przy przygotowaniu oferty.'),
    ('Ile kosztuje impreza i ilu gości można zaprosić?', 'Cenę ustalamy indywidualnie – zależy od liczby gości, charakteru wydarzenia, cateringu i dodatków. Podaj przewidywaną liczbę osób, a potwierdzimy możliwości i dostępność terminu.'),
    ('Jak zarezerwować termin?', f'Wypełnij <a href="/kontakt">formularz</a> albo zadzwoń: <a href="tel:{SITE["tel"]}">{SITE["phone"]}</a>. Rezerwacja następuje po uzgodnieniu szczegółów i potwierdzeniu warunków.'),
  ])}
</div></section>
''' + cta('Zaplanuj wydarzenie', 'Porozmawiajmy o <em>Twojej imprezie</em>', 'Podaj datę i liczbę gości – sprawdzimy dostępność i przygotujemy ofertę.', '<a class="btn btn-gold" href="/kontakt">Formularz zapytania</a>' + B_MSG)
    return page('imprezy', 'Co organizujemy – wesela, imprezy firmowe, urodziny · Nova Polana Białystok',
        'Organizacja wesel, poprawin, imprez firmowych, wigilii firmowych, urodzin i przyjęć w plenerze i pod namiotem – Nova Polana, Kopernika 58 C, Białystok.', body, og='wesele')

# ================= MIEJSCE =================
GAL = [('plener', 'Przestrzeń plenerowa Nova Polana'), ('wesele', 'Namiot przygotowany na przyjęcie weselne'), ('relaks', 'Jacuzzi i sauna w strefie relaksu'),
       ('grill', 'Strefa grillowa obok namiotu'), ('dzieci', 'Dmuchane atrakcje dla dzieci'), ('wieczor', 'Wieczorna impreza pod namiotem'),
       ('ogrod', 'Zielona przestrzeń, namioty i miejsce na ognisko'), ('party', 'Namiot w kolorowej aranżacji imprezowej')]
def p_miejsce():
    gal = ''.join(f'<button type="button" class="rv" data-full="/img/foto/{n}-1920.webp" data-alt="{e(a)}" aria-label="Powiększ: {e(a)}">{photo(n, a, "(max-width:860px) 50vw, 25vw")}</button>' for n, a in GAL)
    feats = ''.join(f'''<article class="card rv"><div class="ph">{photo(img, t, '(max-width:640px) 100vw, 33vw')}</div><div class="bd"><h3>{t}</h3><p>{d}</p></div></article>'''
        for img, t, d in [
          ('wesele', 'Namioty eventowe', 'Przestrzeń na przyjęcie i taniec – z oświetleniem i aranżacją dopasowaną do okazji.'),
          ('grill', 'Grill i ognisko', 'Smak spotkań na świeżym powietrzu. Strefa grillowa tuż obok namiotu.'),
          ('relaks', 'Jacuzzi i sauna', 'Strefa relaksu jako uzupełnienie wydarzenia – dla gości, którzy lubią odpocząć.'),
          ('dzieci', 'Atrakcje dla dzieci', 'Dmuchańce i przestrzeń do zabawy, żeby dorośli mogli spokojnie świętować.'),
          ('ogrod', 'Zielona polana', 'Trawnik, ścieżki i strefy wypoczynku – miejsce na wspólne chwile w plenerze.'),
          ('wieczor', 'Wieczorne imprezy', 'Światło, muzyka i parkiet – wieczorem polana zmienia się w salę imprezową.'),
        ])
    body = hero('Miejsce i atrakcje', 'Polana w <em>środku miasta</em>',
        'Zielona przestrzeń przy ul. Kopernika 58 C w Białymstoku: namioty eventowe, grill, ognisko, jacuzzi, sauna i atrakcje dla dzieci.',
        'relaks', 'Jacuzzi i sauna w strefie relaksu', btns='<a class="btn btn-gold" href="#galeria">Zobacz galerię</a>' + B_MAP)
    body += f'''
<section><div class="wrap">
  <div class="center rv"><div class="kicker">Infrastruktura</div><h2 class="h2">Wszystko <em>na miejscu</em></h2></div>
  <div class="grid g3" style="margin-top:44px">{feats}</div>
</div></section>
<section class="dark" id="galeria"><div class="wrap">
  <div class="center rv"><div class="kicker">Galeria</div><h2 class="h2">Prawdziwe miejsce, <em>prawdziwe chwile</em></h2></div>
  <div class="gal">{gal}</div>
</div></section>
<dialog class="lb" id="lb" aria-label="Galeria zdjęć"><button class="x" aria-label="Zamknij">✕</button><button class="pv" aria-label="Poprzednie">‹</button><button class="nx" aria-label="Następne">›</button><img alt=""><p></p></dialog>
''' + cta('Odwiedź nas', 'Kopernika 58 C, <em>Białystok</em>', 'Chcesz zobaczyć teren przed rezerwacją? Zadzwoń i umów się na wizytę.', B_CALL + B_MAP)
    return page('miejsce', 'Miejsce i atrakcje – namioty, grill, jacuzzi, sauna · Nova Polana Białystok',
        'Nova Polana w Białymstoku: namioty eventowe, grill, ognisko, jacuzzi, sauna i atrakcje dla dzieci. Zobacz galerię zdjęć.', body, og='relaks')

# ================= KONTAKT =================
def p_kontakt():
    opts = ''.join(f'<option>{o}</option>' for o in ['Choinki', 'Wesela i poprawiny', 'Imprezy firmowe i integracje', 'Urodziny i przyjęcia', 'Wigilie firmowe i spotkania świąteczne', 'Inne'])
    body = hero('Kontakt', 'Porozmawiajmy', 'Zadzwoń, napisz albo wypełnij formularz – odpowiemy na pytania o choinki, wolne terminy i organizację wydarzeń.',
        'ogrod', 'Teren Nova Polana', short=True)
    body += f'''
<section><div class="wrap split" style="align-items:start">
  <div class="info-card rv">
    <div class="kicker">Dane kontaktowe</div>
    <h2 class="h2" style="font-size:clamp(28px,3.4vw,40px)">Nova Polana <em>Grill &amp; Chill</em></h2>
    <dl style="margin-top:24px">
      <div><dt>Adres</dt><dd>{SITE['address']}<br>Białystok</dd></div>
      <div><dt>Telefon i SMS</dt><dd><a href="tel:{SITE['tel']}">{SITE['phone']}</a></dd></div>
      <div><dt>E-mail</dt><dd><a href="mailto:{SITE['email']}">{SITE['email']}</a></dd></div>
    </dl>
    <div class="btns">{B_CALL.replace('Zadzwoń: ' + SITE['phone'], 'Zadzwoń')}
      <a class="btn btn-green" href="{SITE['messenger']}" target="_blank" rel="noopener">Messenger</a>
      <a class="btn btn-ghost" href="{SITE['facebook']}" target="_blank" rel="noopener">Facebook</a>
      <a class="btn btn-ghost" href="{SITE['instagram']}" target="_blank" rel="noopener">Instagram</a></div>
  </div>
  <div class="info-card rv" id="formularz">
    <div class="kicker">Formularz</div>
    <h2 class="h2" style="font-size:clamp(28px,3.4vw,40px)">Wyślij <em>zapytanie</em></h2>
    <form class="sf" id="askForm" method="POST" novalidate>
      <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="full"><label for="f-name">Imię i nazwisko *</label><input id="f-name" name="Imię i nazwisko" required autocomplete="name"></div>
      <div><label for="f-tel">Telefon *</label><input id="f-tel" name="Telefon" type="tel" required autocomplete="tel" inputmode="tel"></div>
      <div><label for="f-mail">E-mail *</label><input id="f-mail" name="email" type="email" required autocomplete="email"></div>
      <div class="full"><label for="f-topic">Czego dotyczy zapytanie? *</label><select id="f-topic" name="Temat" required>{opts}</select></div>
      <div><label for="f-date">Termin (opcjonalnie)</label><input id="f-date" name="Termin" placeholder="np. 14.06.2027"></div>
      <div><label for="f-guests">Liczba gości (opcjonalnie)</label><input id="f-guests" name="Liczba gości" inputmode="numeric" placeholder="np. 60"></div>
      <div class="full"><label for="f-msg">Wiadomość *</label><textarea id="f-msg" name="Wiadomość" required></textarea></div>
      <label class="chk full"><input type="checkbox" name="Zgoda" value="tak" required> <span>Wyrażam zgodę na przetwarzanie moich danych przez Nova Polana w celu odpowiedzi na zapytanie. *</span></label>
      <div class="full"><button class="btn btn-green" type="submit">Wyślij zapytanie</button></div>
    </form>
    <div class="sf-msg" id="askMsg" role="status" hidden></div>
  </div>
</div></section>
<section style="padding-top:0"><div class="wrap">
  <div class="map rv"><iframe src="{SITE['maps_embed']}" title="Mapa dojazdu – Nova Polana, Kopernika 58 C, Białystok" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  <div class="btns" style="justify-content:center">{B_MAP.replace('btn-ghost', 'btn-green')}</div>
</div></section>
'''
    return page('kontakt', 'Kontakt i dojazd · Nova Polana Grill & Chill, Kopernika 58 C, Białystok',
        'Kontakt z Nova Polana: tel. 887 788 951, novapolanagc@gmail.com, ul. Mikołaja Kopernika 58 C, Białystok. Formularz zapytania i mapa dojazdu.', body, og='ogrod')

def p_404():
    body = hero('404', 'Zgubiony <em>szlak</em>', 'Tej strony nie ma. Wróćmy na polanę.', 'plener', 'Teren Nova Polana', btns='<a class="btn btn-gold" href="/">Strona główna</a><a class="btn btn-ghost" href="/choinki">Choinki</a>')
    return page('404', 'Nie znaleziono strony · Nova Polana', 'Strona nie istnieje.', body)

if __name__ == '__main__':
    for name, fn in [('index', p_index), ('choinki', p_choinki), ('imprezy', p_imprezy), ('miejsce', p_miejsce), ('kontakt', p_kontakt), ('404', p_404)]:
        with open(os.path.join(ROOT, name + '.html'), 'w', encoding='utf-8') as f:
            f.write(fn())
        print('zapisano', name + '.html')
