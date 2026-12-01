#!/usr/bin/env python3
"""Build a portable bilingual portfolio. Uses only Python's standard library."""
import argparse
import html
import json
import os
import shutil
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'dist'
DATA = json.loads((ROOT / 'content/site.json').read_text())
E = lambda s: html.escape(str(s), quote=True)
COPY = {
 'pl': {
  'title': 'Mikołaj Wicher — projektowanie doświadczeń i larpów',
  'description': 'Projektuję larpy, interaktywne narracje i wydarzenia. Portfolio Mikołaja Wichra: College of Wizardry, D8, EU4 Grandest LAN, Sztuczka i inne projekty.',
  'nav': ['Projekty', 'O mnie', 'Kontakt'], 'skip': 'Przejdź do treści', 'menu': 'Menu',
  'eyebrow': 'Experience designer · Larp designer · Producent',
  'hero': 'Wejdź<br>w <em>opowieść.</em>',
  'intro': 'Projektuję doświadczenia, w których ludzie stają się częścią historii — podejmują decyzje, budują relacje i współtworzą to, co się wydarzy.',
  'work_cta': 'Poznaj moje projekty', 'contact_cta': 'Porozmawiajmy',
  'location': 'Katowice, Polska · Współpraca międzynarodowa', 'portrait': 'Mikołaj Wicher w kostiumie larpowym — czarno-biały portret',
  'strip': ['Larpy i gry na żywo', 'Interaktywne narracje', 'Kultura i wydarzenia', 'Warsztaty i zespoły'],
  'selected': 'Wybrane realizacje', 'work_heading': 'Każdy projekt.<br><em>Inny sposób przeżywania.</em>',
  'work_intro': 'Od kameralnej gry po międzynarodową produkcję. Zobacz, jak łączę narrację, strukturę i uczestnictwo.',
  'filters': [('all','Wszystkie'),('larp','Larpy'),('culture','Kultura i wydarzenia')], 'read': 'Poznaj projekt',
  'filter_result': 'Liczba widocznych projektów:',
  'larp_question': 'Czym jest larp?', 'larp_answer': 'Larp to gra na żywo, w której uczestnicy wcielają się w postaci i wspólnie tworzą historię poprzez działania, rozmowy i decyzje. Projektant przygotowuje świat, zasady i warunki, w których ta historia może się wydarzyć.',
  'other_label': 'Także w moim portfolio', 'other_work': [
    ['Fairweather Manor', 'Organizacja i koordynacja wypożyczalni kostiumów · 2015–2017'],
    ['Convention of Thorns', 'Współorganizacja i koordynacja wypożyczalni kostiumów · 2016–2017'],
    ['New World Magischola', 'Koordynacja NPC i event design · 2016'],
    ['La Belle Confusione', 'Autor scenariusza · Crescendo Giocoso B-Side']
  ],
  'about_label': 'O mnie', 'about_heading': 'Łączę światy.<br><em>I ludzi.</em>',
  'about': [
    'Jestem Mikołaj. Projektuję larpy, interaktywne narracje i wydarzenia. Od ponad piętnastu lat pracuję z opowieściami, które powstają dzięki aktywnemu uczestnictwu ludzi.',
    'Jestem absolwentem kulturoznawstwa na Uniwersytecie Śląskim i członkiem założycielem Stowarzyszenia Liveform. Pracowałem przy międzynarodowych produkcjach w zespołach Liveform, Dziobak Larp Studios i TURBOLARP.',
    'Równolegle maluję i tworzę muzykę. Interesuje mnie spotkanie różnych mediów i to, jak obraz, dźwięk, przestrzeń oraz zasady gry mogą wspólnie budować doświadczenie.'
  ],
  'art_link': 'Zobacz moją stronę artystyczną', 'services_label': 'Współpraca', 'services_heading': 'Od pierwszego pytania<br>do wspólnego przeżycia.',
  'services': [
    ['Projektowanie doświadczeń', 'Koncepcje larpów, mechaniki, struktury narracyjne, sceny i relacje.'],
    ['Kultura i wydarzenia', 'Interaktywne projekty, programy wydarzeń i doświadczenie uczestnika.'],
    ['Zespoły twórcze', 'Facylitacja pracy koncepcyjnej, koordynacja i rozwijanie pomysłów.'],
    ['Warsztaty i konsultacje', 'Projektowanie gier, prototypowanie i praca z informacją zwrotną.']
  ],
  'publications_label': 'Wiedza w obiegu', 'publications_heading': 'Opowieści można przeżyć.<br><em>Wiedzą warto się dzielić.</em>',
  'publications': [
    ['Księga Larpów Polskich', 'The Book of Polish Larp · 2016', 'Redakcja publikacji dokumentującej różnorodność polskiej sceny larpowej.', 'O publikacji', 'https://www.nordiclarp.org/2016/02/23/the-book-of-polish-larp/'],
    ['PRISM. Queer', 'Antologia Scenariuszy Larpowych · 2018', 'Współpomysłodawstwo i współredakcja z Piotrem Milewskim. Gry podejmujące tematykę queer.', 'Poznaj antologię', 'https://larpbase.com/biblioteka/prism-queer/'],
    ['Crescendo Giocoso', 'Przedmowa · La Belle Confusione w B-Side', 'Przedmowa do pierwszego tomu oraz autorski scenariusz w międzynarodowej antologii B-Side.', 'Strona wydawcy', 'https://nessundove.itch.io/crescendo-giocoso-b-side']
  ],
  'community_label': 'Ludzie i rozwój', 'community_heading': 'Dobre pomysły<br><em>rosną między ludźmi.</em>',
  'community': [
    ['CARBON', 'Od 2022', 'Współorganizuję z Katarzyną Czpak i Liveform festiwal, w którym nowe larpy spotykają się z graczami, rozmową i informacją zwrotną.', 'https://www.liveform.pl/carbon', 'Poznaj CARBON'],
    ['T3G i Cyberiada', 'Edukacja i gry', 'Pracuję przy działaniach edukacyjnych i organizacyjnych wspierających młode zespoły tworzące gry komputerowe.', 'https://t3g.pl/', 'Turniej Trójgamiczny'],
    ['GECON 2027', 'W przygotowaniu', 'Koordynuję poziom Experience: spotkanie gier, sztuki i kultury uczestnictwa, otwarte także na osoby odkrywające te światy po raz pierwszy.', 'https://gecon.site/', 'Poznaj GECON']
  ],
  'kola': 'W 2015 roku byłem głównym koordynatorem Ogólnopolskiej Konferencji Larpowej KOLA w Katowicach. Prowadziłem także warsztaty i występowałem na konferencjach larpowych w Polsce i za granicą.',
  'awards_label': 'Wyróżnienia', 'awards': [
    ['Śląkfa · Twórca Roku', 'Za rok 2014, wręczona w 2015. Z Aleksandrem Tukajem za „Wszystko dla N.”.'],
    ['Śląkfa · Wydawca/Promotor Roku', 'Za rok 2018, wspólnie z Piotrem Milewskim.'],
    ['Złota Maska · Najlepsza Reżyseria', 'Pyrkon 2014. Wspólnie z Aleksandrem Tukajem za „Wszystko dla N.”.'],
    ['Złota Maska · Najlepszy Gracz', 'Pyrkon 2012.']
  ],
  'contact_label': 'Masz pomysł?', 'contact_heading': 'Zróbmy z niego<br><em>doświadczenie.</em>',
  'contact_text': 'Opowiedz, dla kogo tworzysz, co chcesz osiągnąć i na jakim etapie jest projekt. Porozmawiajmy o tym, co możemy zrobić wspólnie.',
  'email_cta': 'Napisz do mnie', 'copy': 'Kopiuj adres', 'copied': 'Adres skopiowany', 'copy_error': 'Nie udało się skopiować. Zaznacz adres e-mail powyżej.',
  'footer': 'Gry. Kultura. Doświadczenia.', 'credits': 'O stronie i materiały',
  'back': 'Wszystkie projekty', 'context': 'O projekcie', 'contribution': 'Mój wkład', 'design': 'Jak działa doświadczenie', 'takeaway': 'Myśl projektowa',
  'role_label': 'Moja rola', 'team_label': 'Współpraca', 'period_label': 'Projekt / edycje', 'sources_label': 'Więcej o projekcie',
  'next': 'Kolejny projekt', 'project_contact': 'Stwórzmy kolejną historię.', 'project_contact_text': 'Szukasz projektanta doświadczeń do swojego projektu?',
  'credits_title': 'O stronie i materiały', 'credits_intro': 'Portfolio Mikołaja Wichra — projektowanie doświadczeń, larpów i wydarzeń.',
  'credits_body': [
    ['Materiały wizualne', 'Zdjęcie profilowe pochodzi z archiwum autora. Fotografie College of Wizardry, D8 i Wszystko dla N. pochodzą z archiwum portfolio. Zdjęcia Grandest LAN opublikowano w materiałach Paradox Interactive i TURBOLARP. Plakat Sztuczki pochodzi z archiwum autora, a fotografia promocyjna ze strony Teatru Śląskiego. Fotografie zespołu i grafika Antares pochodzą z BlackBox 3City.'],
    ['Informacje o projektach', 'Opisy uwzględniają osobisty wkład w realizacje zespołowe. Na podstronach znajdują się odnośniki do materiałów organizatorów, producentów i publikacji.'],
    ['Prywatność', 'Strona nie używa analityki, reklam, plików cookie ani formularzy kontaktowych. Kontakt odbywa się przez e-mail. Linki do serwisów zewnętrznych prowadzą do stron z własnymi zasadami prywatności. Administrator hostingu może przetwarzać dane techniczne połączenia w logach serwera.']
  ]
 },
 'en': {
  'title': 'Mikołaj Wicher — experience design and larps',
  'description': 'I design larps, interactive narratives and events. Explore Mikołaj Wicher’s work on College of Wizardry, D8, EU4 Grandest LAN, Sztuczka and more.',
  'nav': ['Projects', 'About', 'Contact'], 'skip': 'Skip to content', 'menu': 'Menu',
  'eyebrow': 'Experience designer · Larp designer · Producer',
  'hero': 'Step inside<br>the <em>story.</em>',
  'intro': 'I design experiences that make people part of a story — making decisions, building relationships and shaping what happens together.',
  'work_cta': 'Explore my work', 'contact_cta': 'Let’s talk',
  'location': 'Katowice, Poland · Working internationally', 'portrait': 'Mikołaj Wicher in a larp costume — a black-and-white portrait',
  'strip': ['Larps and live games', 'Interactive narratives', 'Culture and events', 'Workshops and teams'],
  'selected': 'Selected work', 'work_heading': 'Every project.<br><em>A different way to experience.</em>',
  'work_intro': 'From an intimate game to an international production. Discover how I bring narrative, structure and participation together.',
  'filters': [('all','All projects'),('larp','Larps'),('culture','Culture and events')], 'read': 'Explore the project',
  'filter_result': 'Number of visible projects:',
  'larp_question': 'What is a larp?', 'larp_answer': 'A larp is a live-action role-playing game. Participants take on characters and create a story together through actions, conversations and decisions. The designer prepares the world, rules and conditions in which that story can happen.',
  'other_label': 'Also in my portfolio', 'other_work': [
    ['Fairweather Manor', 'Organisation and costume rental coordination · 2015–2017'],
    ['Convention of Thorns', 'Co-organisation and costume rental coordination · 2016–2017'],
    ['New World Magischola', 'NPC coordination and event design · 2016'],
    ['La Belle Confusione', 'Scenario author · Crescendo Giocoso B-Side']
  ],
  'about_label': 'About me', 'about_heading': 'Connecting worlds.<br><em>And people.</em>',
  'about': [
    'I’m Mikołaj. I design larps, interactive narratives and events. For more than fifteen years, I have worked with stories brought to life through people’s active participation.',
    'I hold a degree in Cultural Studies from the University of Silesia and am a founding member of the Liveform Association. I have worked on international productions with Liveform, Dziobak Larp Studios and TURBOLARP.',
    'I also paint and make music. I’m interested in how different media meet, and how image, sound, space and the rules of play can build an experience together.'
  ],
  'art_link': 'Visit my visual art website', 'services_label': 'Working together', 'services_heading': 'From the first question<br>to a shared experience.',
  'services': [
    ['Experience design', 'Larp concepts, mechanics, narrative structures, scenes and relationships.'],
    ['Culture and events', 'Interactive projects, event programmes and participant experiences.'],
    ['Creative teams', 'Concept development, creative facilitation and team coordination.'],
    ['Workshops and consulting', 'Game design, prototyping and working with feedback.']
  ],
  'publications_label': 'Knowledge in circulation', 'publications_heading': 'Stories are for experiencing.<br><em>Knowledge is for sharing.</em>',
  'publications': [
    ['The Book of Polish Larp', 'Księga Larpów Polskich · 2016', 'Editor of a publication documenting the diversity of the Polish larp scene.', 'About the book', 'https://www.nordiclarp.org/2016/02/23/the-book-of-polish-larp/'],
    ['PRISM. Queer', 'Larp Scenarios Anthology · 2018', 'Concept and co-editing with Piotr Milewski. A collection of games exploring queer themes.', 'Explore the anthology', 'https://larpbase.com/biblioteka/prism-queer/'],
    ['Crescendo Giocoso', 'Foreword · La Belle Confusione in B-Side', 'Foreword to the first volume and an original scenario in the international B-Side anthology.', 'Visit the publisher', 'https://nessundove.itch.io/crescendo-giocoso-b-side']
  ],
  'community_label': 'People and development', 'community_heading': 'Good ideas grow<br><em>between people.</em>',
  'community': [
    ['CARBON', 'Since 2022', 'With Katarzyna Czpak and Liveform, I co-organise a festival where new larps meet players, conversation and constructive feedback.', 'https://www.liveform.pl/carbon', 'Discover CARBON'],
    ['T3G & Cyberiada', 'Education and games', 'I work on educational activities and event coordination supporting young teams who are making video games.', 'https://t3g.pl/', 'Discover T3G'],
    ['GECON 2027', 'In development', 'I coordinate the Experience programme: bringing games, art and participation together, including for people discovering these worlds for the first time.', 'https://gecon.site/', 'Discover GECON']
  ],
  'kola': 'In 2015, I was the lead coordinator of the Polish Larp Conference KOLA in Katowice. I have also led workshops and spoken at larp conferences in Poland and internationally.',
  'awards_label': 'Recognition', 'awards': [
    ['Śląkfa · Creator of the Year', 'For 2014, presented in 2015. With Aleksander Tukaj for Anything for N.'],
    ['Śląkfa · Publisher/Promoter of the Year', 'For 2018, jointly with Piotr Milewski.'],
    ['Golden Mask · Best Directing', 'Pyrkon 2014. Jointly with Aleksander Tukaj for Anything for N.'],
    ['Golden Mask · Best Player', 'Pyrkon 2012.']
  ],
  'contact_label': 'Have an idea?', 'contact_heading': 'Let’s make it<br><em>an experience.</em>',
  'contact_text': 'Tell me who you’re creating for, what you want to achieve and where the project stands. Let’s explore what we can make together.',
  'email_cta': 'Email me', 'copy': 'Copy email', 'copied': 'Email copied', 'copy_error': 'Could not copy. Please select the email address above.',
  'footer': 'Games. Culture. Experiences.', 'credits': 'About this site and materials',
  'back': 'All projects', 'context': 'The project', 'contribution': 'My contribution', 'design': 'How the experience works', 'takeaway': 'A design principle',
  'role_label': 'My role', 'team_label': 'Collaboration', 'period_label': 'Project / editions', 'sources_label': 'More about the project',
  'next': 'Next project', 'project_contact': 'Let’s create the next story.', 'project_contact_text': 'Looking for an experience designer for your project?',
  'credits_title': 'About this site and materials', 'credits_intro': 'Mikołaj Wicher’s portfolio — experience design, larps and events.',
  'credits_body': [
    ['Visual materials', 'The profile photograph comes from the author’s archive. College of Wizardry, D8 and Anything for N. photographs come from the portfolio archive. Grandest LAN photographs were published in Paradox Interactive and TURBOLARP materials. The Sztuczka poster comes from the author’s archive and the promotional photograph from Teatr Śląski. Antares team photographs and artwork come from BlackBox 3City.'],
    ['Project information', 'Descriptions identify my personal contribution to collaborative productions. Project pages link to further material from organisers, producers and publications.'],
    ['Privacy', 'This website does not use analytics, advertising, cookies or contact forms. Contact is by email. External links lead to websites with their own privacy policies. The hosting administrator may process technical connection data in server logs.']
  ]
 }
}

def project_path(lang, project):
    return Path('projekty' if lang == 'pl' else 'en/projects') / project['id'] / 'index.html'

def home_path(lang):
    return Path('index.html' if lang == 'pl' else 'en/index.html')

def credits_path(lang):
    return Path('o-stronie/index.html' if lang == 'pl' else 'en/about-this-site/index.html')

def link(current, target):
    return os.path.relpath(target, current.parent).replace(os.sep, '/')

def asset(current, name):
    return link(current, Path('assets') / name)

def external(url, label, cls='text-link'):
    return f'<a class="{cls}" href="{E(url)}" rel="noreferrer">{E(label)}</a>'

def head(current, lang, title, description, alternate, site_url):
    absolute = (site_url.rstrip('/') + '/' + current.as_posix()) if site_url else None
    social = '<meta property="og:type" content="website"><meta property="og:locale" content="'+('pl_PL' if lang == 'pl' else 'en_GB')+'">'
    if site_url:
        social += f'<link rel="canonical" href="{E(absolute)}"><meta property="og:url" content="{E(absolute)}"><meta property="og:image" content="{E(site_url.rstrip("/")+"/assets/images/mikolaj-wicher-profil.webp")}">'
        for language,target in alternate.items():
            social += f'<link rel="alternate" hreflang="{language}" href="{E(site_url.rstrip("/")+"/"+target.as_posix())}">'
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light"><title>{E(title)}</title><meta name="description" content="{E(description)}">
<meta name="referrer" content="strict-origin-when-cross-origin"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(description)}">{social}
<link rel="stylesheet" href="{asset(current,'site.css')}">
<script src="{asset(current,'site.js')}" defer></script></head><body>'''

def header(current,lang,alternate,is_home=False):
    c=COPY[lang]
    nav=''.join(f'<a href="{link(current,home_path(lang)) if not is_home else ""}#{section}">{E(label)}</a>' for section,label in zip(['work','about','contact'],c['nav']))
    languages=''.join(f'<a href="{link(current,alternate[l])}" lang="{l}" hreflang="{l}"'+(' aria-current="page"' if l==lang else '')+f'>{l.upper()}</a>' for l in ['pl','en'])
    return f'''<a class="skip-link" href="#main">{c['skip']}</a><header class="header"><div class="container header-inner">
<a href="{link(current,home_path(lang))}" class="site-name" aria-label="Mikołaj Wicher — {'strona główna' if lang=='pl' else 'home'}">Mikołaj Wicher</a>
<nav class="desktop-nav" aria-label="{'Nawigacja główna' if lang=='pl' else 'Main navigation'}">{nav}</nav>
<div class="header-controls"><nav class="languages" aria-label="{'Język' if lang=='pl' else 'Language'}">{languages}</nav>
<button class="menu-toggle" aria-expanded="false" aria-controls="mobile-nav" hidden>{c['menu']}<span aria-hidden="true"><i></i><i></i></span></button></div>
</div><nav id="mobile-nav" class="mobile-nav" aria-label="{'Nawigacja mobilna' if lang=='pl' else 'Mobile navigation'}">{nav}</nav></header>'''

def footer(current,lang):
    c=COPY[lang]
    return f'''<footer class="footer"><div class="container footer-inner"><p>© 2026 Mikołaj Wicher<br><span>{c['footer']}</span></p><a class="text-link" href="{link(current,credits_path(lang))}">{c['credits']}</a></div></footer></body></html>'''

def media(current,p,lang,hero=False):
    if p.get('image'):
        filename=p['image'] if hero else p.get('card_image',p['image'])
        return f'<img src="{asset(current,"images/"+filename)}" alt="{E(p["image_alt"][lang])}" loading="{"eager" if hero else "lazy"}" decoding="async"'+(' fetchpriority="high"' if hero else '')+'>'
    if p['art']=='stage':
        return '<div class="art-stage" aria-hidden="true"><span class="stage-frame frame-one"></span><span class="stage-frame frame-two"></span><span class="stage-frame frame-three"></span><span class="stage-light"></span><span class="art-word">sztuczka.</span></div>'
    return '<div class="art-orbit" aria-hidden="true"><span class="orbit orbit-one"></span><span class="orbit orbit-two"></span><span class="planet"></span><span class="planet-small"></span><span class="art-word">antares</span></div>'

def contact(current,lang,compact=False):
    c=COPY[lang]
    return f'''<section class="contact {'compact-contact' if compact else ''}" id="contact"><div class="container contact-inner"><div><p class="eyebrow">{c['contact_label']}</p><h2>{c['contact_heading']}</h2></div><div class="contact-copy"><p>{c['contact_text']}</p><a class="email-address" href="mailto:{DATA['email']}">{DATA['email']}</a><div class="contact-actions"><a class="button button-dark" href="mailto:{DATA['email']}">{c['email_cta']}</a><button class="copy-email" data-email="{DATA['email']}" data-copied="{c['copied']}" data-error="{c['copy_error']}" hidden>{c['copy']}</button></div><p class="copy-status" role="status" aria-live="polite"></p></div></div></section>'''

def project_gallery(current,p,lang):
    items=[]
    for item in p.get('gallery',[]):
        items.append(f'<figure><a href="{asset(current,"images/"+item["image"])}"><img src="{asset(current,"images/"+item["image"])}" alt="{E(item["alt"][lang])}" loading="lazy" decoding="async"></a><figcaption>{E(item["caption"][lang])}</figcaption></figure>')
    if not items:return ''
    return '<div class="container case-gallery">'+''.join(items)+'</div>'

def home(lang,site_url):
    c=COPY[lang]; current=home_path(lang); alternate={l:home_path(l) for l in COPY}
    cards=[]
    for p in DATA['projects']:
        title=p.get('english_title',p['title']) if lang=='en' else p['title']
        cards.append(f'''<article class="project-card" data-category="{p['category']}"><a class="project-link" href="{link(current,project_path(lang,p))}"><div class="project-image {p['id']}">{media(current,p,lang)}<span class="project-open">{c['read']}</span></div><div class="project-meta"><span>{p['kind'][lang]}</span><span>{p['period']}</span></div><h3>{E(title)}</h3><p>{E(p['summary'][lang])}</p></a></article>''')
    filters=''.join(f'<button type="button" class="filter" data-filter="{k}" aria-pressed="{str(i==0).lower()}">{label}</button>' for i,(k,label) in enumerate(c['filters']))
    services=''.join(f'<div class="service"><h3>{title}</h3><p>{body}</p></div>' for title,body in c['services'])
    pubs=''.join(f'<article class="publication"><div class="book-spine" aria-hidden="true"></div><div><p class="eyebrow">{meta}</p><h3>{title}</h3><p>{desc}</p>{external(url,label)}</div></article>' for title,meta,desc,label,url in c['publications'])
    community=''.join(f'<article class="community-item"><p class="eyebrow">{meta}</p><h3>{title}</h3><p>{desc}</p>{external(url,label)}</article>' for title,meta,desc,url,label in c['community'])
    awards=''.join(f'<li><h3>{title}</h3><p>{desc}</p></li>' for title,desc in c['awards'])
    about=''.join(f'<p>{text}</p>' for text in c['about'])
    other_work=''.join(f'<li><h3>{title}</h3><p>{desc}</p></li>' for title,desc in c['other_work'])
    return head(current,lang,c['title'],c['description'],alternate,site_url)+header(current,lang,alternate,True)+f'''
<main id="main"><section class="hero"><div class="container hero-grid"><div class="hero-copy"><p class="eyebrow">{c['eyebrow']}</p><h1>{c['hero']}</h1><p class="hero-intro">{c['intro']}</p><div class="hero-actions"><a class="button button-dark" href="#work">{c['work_cta']}</a><a class="text-link" href="#contact">{c['contact_cta']}</a></div><p class="hero-location">{c['location']}</p></div><figure class="hero-portrait"><img src="{asset(current,'images/mikolaj-wicher-profil.webp')}" alt="{c['portrait']}" width="1200" height="800" fetchpriority="high"></figure></div></section>
<div class="discipline-strip"><div class="container">{''.join('<span>'+s+'</span>' for s in c['strip'])}</div></div>
<section class="section work" id="work"><div class="container"><div class="section-head"><div><p class="eyebrow">{c['selected']}</p><h2>{c['work_heading']}</h2></div><p>{c['work_intro']}</p></div><details class="larp-explainer"><summary>{c['larp_question']}</summary><p>{c['larp_answer']}</p></details><div class="filters" aria-label="{'Filtruj projekty' if lang=='pl' else 'Filter projects'}" hidden>{filters}</div><p class="visually-hidden filter-status" role="status" data-prefix="{c['filter_result']}"></p><div class="project-grid">{''.join(cards)}</div><div class="other-work"><p class="eyebrow">{c['other_label']}</p><ul>{other_work}</ul></div></div></section>
<section class="section about" id="about"><div class="container about-grid"><div><p class="eyebrow">{c['about_label']}</p><h2>{c['about_heading']}</h2><figure class="about-image"><img src="{asset(current,'images/writing.webp')}" alt="{'Otwarty notes z odręcznymi zapiskami' if lang=='pl' else 'An open notebook with handwritten notes'}" loading="lazy" width="624" height="443"></figure></div><div class="about-copy">{about}{external('https://nicolaswicher.com/',c['art_link'])}</div></div></div></section>
<section class="services section"><div class="container services-grid"><div><p class="eyebrow">{c['services_label']}</p><h2>{c['services_heading']}</h2></div><div>{services}</div></div></section>
<section class="section publications"><div class="container"><p class="eyebrow">{c['publications_label']}</p><h2>{c['publications_heading']}</h2><div class="publication-grid">{pubs}</div></div></section>
<section class="section community"><div class="container"><p class="eyebrow">{c['community_label']}</p><h2>{c['community_heading']}</h2><div class="community-grid">{community}</div><div class="kola-note"><span>KOLA</span><p>{c['kola']}</p></div></div></section>
<section class="awards"><div class="container awards-grid"><p class="eyebrow">{c['awards_label']}</p><ul>{awards}</ul></div></section>
{contact(current,lang)}</main>'''+footer(current,lang)

def project(lang,p,site_url):
    c=COPY[lang];current=project_path(lang,p);alternate={l:project_path(l,p) for l in COPY}
    title=p.get('english_title',p['title']) if lang=='en' else p['title']
    next_p=DATA['projects'][(DATA['projects'].index(p)+1)%len(DATA['projects'])]
    next_title=next_p.get('english_title',next_p['title']) if lang=='en' else next_p['title']
    sources=''.join(external(s['url'],s['label'][lang]) for s in p['sources'])
    sections=''.join(f'<section class="case-section"><h2>{c[k]}</h2><p>{E(p[k][lang])}</p></section>' for k in ['context','contribution','design'])
    return head(current,lang,title+' — Mikołaj Wicher',p['summary'][lang],alternate,site_url)+header(current,lang,alternate)+f'''
<main id="main"><section class="case-header container"><a class="text-link case-back" href="{link(current,home_path(lang))}#work">{c['back']}</a><p class="eyebrow">{p['kind'][lang]}</p><h1>{E(title)}</h1><p class="case-lead">{E(p['lead'][lang])}</p><dl class="case-facts"><div><dt>{c['role_label']}</dt><dd>{E(p['role'][lang])}</dd></div><div><dt>{c['team_label']}</dt><dd>{E(p['collaboration'][lang])}</dd></div><div><dt>{c['period_label']}</dt><dd>{E(p['period'])}</dd></div></dl></section>
<figure class="container case-figure case-figure-{p['id']}"><div class="case-image project-image {p['id']}">{media(current,p,lang,True)}</div>{'<figcaption>'+E(p['image_credit'][lang])+'</figcaption>' if p.get('image_credit') else ''}</figure>
<div class="container case-body"><aside><p class="eyebrow">Experience design</p><p>{E(p['summary'][lang])}</p></aside><div>{sections}<blockquote class="case-takeaway"><p class="eyebrow">{c['takeaway']}</p><p>{E(p['takeaway'][lang])}</p></blockquote><div class="case-sources"><h2>{c['sources_label']}</h2>{sources}</div></div></div>
{project_gallery(current,p,lang)}<nav class="next-project container" aria-label="{c['next']}"><span class="eyebrow">{c['next']}</span><a href="{link(current,project_path(lang,next_p))}">{E(next_title)}</a></nav>{contact(current,lang,True)}</main>'''+footer(current,lang)

def credits(lang,site_url):
    c=COPY[lang];current=credits_path(lang);alternate={l:credits_path(l) for l in COPY}
    blocks=''.join(f'<section class="case-section"><h2>{title}</h2><p>{body}</p></section>' for title,body in c['credits_body'])
    return head(current,lang,c['credits_title']+' — Mikołaj Wicher',c['credits_intro'],alternate,site_url)+header(current,lang,alternate)+f'<main id="main" class="container credits-page"><p class="eyebrow">Mikołaj Wicher</p><h1>{c["credits_title"]}</h1><p class="case-lead">{c["credits_intro"]}</p>{blocks}</main>'+footer(current,lang)

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--site-url',default='');args=parser.parse_args()
    if args.site_url and (urlparse(args.site_url).scheme not in ['http','https'] or not urlparse(args.site_url).netloc):
        parser.error('--site-url must be a complete http(s) URL')
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir();shutil.copytree(ROOT/'src/assets',OUT/'assets')
    (OUT/'.nojekyll').touch()
    for name in ['site.css','site.js']:
        shutil.copyfile(ROOT/'src'/name,OUT/'assets'/name)
    pages={}
    for lang in COPY:
        pages[home_path(lang)]=home(lang,args.site_url)
        pages[credits_path(lang)]=credits(lang,args.site_url)
        for p in DATA['projects']:pages[project_path(lang,p)]=project(lang,p,args.site_url)
    for path,body in pages.items():
        target=OUT/path;target.parent.mkdir(parents=True,exist_ok=True);target.write_text(body,encoding='utf-8')
    if args.site_url:
        urls=''.join(f'<url><loc>{E(args.site_url.rstrip("/")+"/"+p.as_posix())}</loc><lastmod>{DATA["updated"]}</lastmod></url>' for p in pages)
        (OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+urls+'</urlset>')
        (OUT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+args.site_url.rstrip('/')+'/sitemap.xml\n')
    else:(OUT/'robots.txt').write_text('User-agent: *\nAllow: /\n')
    print(f'Built {len(pages)} pages in {OUT}')

if __name__=='__main__':main()
