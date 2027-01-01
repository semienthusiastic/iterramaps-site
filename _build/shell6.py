# The new look (Dec 2026): the shared head, menu, footer and form for every page, and where the new pages live.
from core import *
import os as _o
# Until Patrick approves the new site, every page is built under this private address. SITE_LAUNCH=1 builds the same pages at their real addresses.
LAUNCH = _o.environ.get('SITE_LAUNCH') == '1'
ROOT = '' if LAUNCH else 'for/new-home-q4mv7/'
NEW = set()        # every address of the new site, so links between its pages stay inside the preview
DOCS = {}
usd = lambda u, eu: f'<span data-usd="{u}" data-eur="{eu}">{u}</span>'
CREDIT = 'Map data © OpenStreetMap contributors. Maps: OpenFreeMap, OpenMapTiles. Terrain: Tilezen/AWS, Copernicus EU-DEM, USGS. Aerial photos: USGS The National Map.'
MENU = [('showcase', '/showcase/', 'Videos'), ('made-for', '/made-for/', 'Who it’s for'), ('how', '/how-it-works/', 'How it works'), ('pricing', '/pricing/', 'Pricing')]
CUR = '<div class="cur-switch" role="group" aria-label="Show prices in"><button type="button" class="js-cur" data-cur="usd" aria-pressed="true">$ USD</button><button type="button" class="js-cur" data-cur="eur" aria-pressed="false">€ EUR</button></div>'

def head(title, desc, path, og, ld, extra=''):
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    index = path not in ('thanks.html', '404.html')
    rob = f'<link rel="canonical" href="{BASE}/{path}">' if LAUNCH and index else '<meta name="robots" content="noindex, nofollow">'
    dim = '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n' if og == '/og-image.png' else ''
    return f'''<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{rob}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/archivo-home.woff2" as="font" type="font/woff2" crossorigin>
{extra}<meta property="og:type" content="website">
<meta property="og:site_name" content="Iterra Maps">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{BASE}/{path}">
<meta property="og:image" content="{BASE}{og}">
{dim}<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}{og}">
<meta name="theme-color" content="#07120e">
<link rel="stylesheet" href="{asset('/assets/home.css')}">
{lds}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''
def header6(cur='', home=False, cta='#start'):
    c = lambda k: ' aria-current="page"' if cur == k else ''
    nav = ''.join(f'<a href="{u}"{c(k)}>{n}</a>' for k, u, n in MENU)
    b = f'<a class="btn" href="{cta}">Send your route</a>' if cta else ''
    return f'''<header class="hd{'' if home else ' hd-in'}">
  <div class="wrap">
    <a class="brand" href="{'#top' if home else '/'}" aria-label="Iterra Maps home"><img src="/media/home/mark-white.svg" alt="" width="32" height="32">Iterra Maps</a>
    <nav class="hd-nav" aria-label="Main">{nav}</nav>
    <div class="hd-right">{b}
      <button type="button" class="hd-toggle" aria-expanded="false" aria-controls="hd-panel" aria-label="Open menu"><svg width="22" height="22" viewBox="0 0 20 20" aria-hidden="true"><path class="bars" d="M3 5h14M3 10h14M3 15h14"/><path class="x" d="M5 5l10 10M15 5L5 15"/></svg></button></div>
    <div class="hd-panel" id="hd-panel" hidden>{nav}{f'<a href="{cta}">Send your route</a>' if cta else ''}</div>
  </div>
</header>
'''
def client(ident='client-t'):
    """A real client, with his permission (Jamie Gilpin, 29 Dec 2026): his words, one of his videos and a link to his website."""
    src = 'https://media.iterramaps.com/clients/outfitter-bicycle-tours/tuscany-v2/wide.web.mp4'
    return f'''  <section class="sec wrap client" aria-labelledby="{ident}">
    <figure>{video(src, 'The Heart of Tuscany, eight nights by bike with Outfitter Bicycle Tours', '/media/home/client-tuscany.jpg', auto=True)}</figure>
    <div><h2 class="sr-only" id="{ident}">What our clients say</h2>
      <blockquote><p>“They look wonderful!”</p></blockquote>
      <p class="by"><b>Jamie Gilpin</b>Outfitter Bicycle Tours</p>
      <p>We made videos of six of their tours in France, Italy and North Carolina. This is the Heart of Tuscany.</p>
      <a class="btn btn-line" href="https://outfittertours.com/" target="_blank" rel="noopener">Visit Outfitter Bicycle Tours</a></div>
  </section>'''
def start(src='', h='Where does it go?', lead='Paste a link, list the stops, or just describe it.', place='Cork, New York, Chicago, 1921'):
    return f'''  <section class="start" id="start" aria-labelledby="start-t">
    <div class="wrap">
      <div><h2 id="start-t">{e(h)}</h2>
        <p class="start-p">{e(lead)}</p>
        <p class="start-p">We reply within one business day and send you a free 15-second sample of your own route.</p></div>
      {form6(src, place)}
    </div>
  </section>'''
def form6(src='', place='Cork, New York, Chicago, 1921', more=''):
    return f'''<div>
        <form class="js-form" novalidate data-subject="Route sent ({e(src or 'home page')})" data-done="sent">
          <label for="r-route">Your route<textarea id="r-route" name="route" rows="4" placeholder="{e(place)}" required data-missing="Please tell us the route: a link, the stops, or a few words."></textarea></label>
          <label for="r-email">Your email<input id="r-email" name="email" type="email" autocomplete="email" placeholder="you@example.com" required data-missing="Please add your email so we can reply."></label>
          {more}<input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
          <input type="hidden" name="from_page" value="{e(src or 'home')}">
          <button class="btn" type="submit">Send your route</button>
          <p class="form-status" role="status" hidden></p>
          <p class="small">Have a GPX file? Email it to <a href="mailto:hello@iterramaps.com">hello@iterramaps.com</a>. <a href="/privacy.html">Privacy notice</a></p>
        </form>
        <div class="done" id="sent" tabindex="-1" hidden><h3>Thank you. We have your route.</h3><p>We’ll reply within one business day.</p></div>
      </div>'''
def footer6(js=True):
    L = [('/showcase/', 'All videos'), ('/made-for/tours/', 'Tours and trips'), ('/made-for/cycling-events/', 'Events'), ('/made-for/stories/', 'Channels and storytellers'), ('/made-for/family-history/', 'Families'), ('/how-it-works/', 'How it works'), ('/pricing/', 'Pricing'), ('/about/', 'About'), ('/terms/', 'Terms'), ('/privacy.html', 'Privacy notice')]
    return f'''<footer class="ft"><div class="wrap">
  <ul>{''.join(f'<li><a href="{u}">{n}</a></li>' for u, n in L)}<li><a href="#" class="js-cookie-settings">Cookie settings</a></li><li><a href="mailto:hello@iterramaps.com">hello@iterramaps.com</a></li></ul>
  <div class="ft-base"><span>© <span class="js-year">2026</span> Iterra Maps, Dublin, Ireland. Outfitter Bicycle Tours is a client. The other travel companies, events and families in our videos are made up.</span><span>{CREDIT}</span></div>
</div></footer>
<dialog class="reel-player" id="reel-player" aria-labelledby="reel-player-title">
  <div class="reel-player-head"><h2 id="reel-player-title">Video</h2><button class="reel-player-close" type="button" aria-label="Close video"><svg width="20" height="20" viewBox="0 0 18 18" aria-hidden="true"><path d="M3 3l12 12M15 3L3 15" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></button></div>
  <video controls playsinline preload="none"></video>
</dialog>
<script src="{asset('/consent.js')}" defer></script>
<script src="{asset('/assets/site.js')}" defer></script>
<script src="{asset('/assets/home.js')}" defer></script>
</body>
</html>
'''
def put(path, doc, index=True):
    """Keep a page until all are made; flush() then writes them, once every address is known."""
    NEW.add(path); DOCS[path] = (doc, index)
def flush():
    def fix(m):
        t, h = m.group(2).split('#')[0].split('?')[0], m.group(2)
        return f'{m.group(1)}/{ROOT}{h[1:]}"' if t.lstrip('/') in NEW else m.group(0)
    for path, (doc, index) in DOCS.items():
        if ROOT: doc = re.sub(r'(href=")(/[^"]*)"', fix, doc)
        # every player gets a still
        def _poster(m):
            tag = m.group(0)
            if ' poster=' in tag: return tag
            k = re.search(r'data-src="' + re.escape(R2) + r'([a-z0-9-]+)/([a-z0-9-]+?)(?:\.web)?\.mp4"', tag)
            img = k and f'/media/showcase/{k.group(1)}-{k.group(2)}.jpg'
            return tag.replace('<video ', f'<video poster="{img}" ', 1) if img and os.path.exists(OUT + img.lstrip('/')) else tag
        doc = us(re.sub(r'<video [^>]*>', _poster, doc))
        f = OUT + ROOT + (path if path.endswith('.html') else path + 'index.html')
        os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w').write(doc)
        if LAUNCH: PAGES.append((path, index))
    verify()
def verify():
    """Every link in the new pages leads somewhere, one h1 each, no doubled ids, and no word we have retired."""
    bad = []
    for path, (doc, _) in DOCS.items():
        s = open(OUT + ROOT + (path if path.endswith('.html') else path + 'index.html')).read()
        assert s.count('<h1') == 1, (path, 'h1', s.count('<h1'))
        ids = re.findall(r'\sid="([^"]+)"', s); assert len(ids) == len(set(ids)), (path, [i for i in ids if ids.count(i) > 1])
        for h in re.findall(r'(?:href|src|poster)="([^"]+)"', s):
            if h.startswith('#') and len(h) > 1: assert h[1:] in ids or h[1:] == 'main', (path, h)
            if not h.startswith('/'): continue
            t = h.split('?')[0].split('#')[0].lstrip('/'); t += 'index.html' if t == '' or t.endswith('/') else ''
            if not os.path.exists(OUT + t): bad.append((path or 'home', h))
        text = re.sub(r'<(script|style).*?</\1>', '', s, flags=re.S); text = re.sub(r'<[^>]+>', ' ', text)
        for w in (r'\bfilms?\b', r'deposit back', r'\bcolour', r'\bcompetitor', r'\bundefined\b', r'&amp;amp;', r'\bholidays?\b'):
            for m in re.finditer(w, text, re.I): print('WORD', path or 'home', '|', text[max(0, m.start() - 50):m.end() + 30].replace('\n', ' '))
    for b in bad: print('BROKEN', b)
    assert not bad, 'broken links in the new pages'
    print(f'{len(DOCS)} new pages built at /{ROOT}')
