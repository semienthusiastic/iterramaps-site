# The new home page (Dec 2026): film first, then four colored squares. Built as a private preview until Patrick approves it.
from pages import *
import core
PREVIEW = 'for/new-home-q4mv7/'      # nobody can reach this page from the site, and search engines are told to leave it out
HM = '/media/home/'
CREDIT = 'Map data © OpenStreetMap contributors. Maps: OpenFreeMap, OpenMapTiles. Terrain: Tilezen/AWS, Copernicus EU-DEM, USGS.'
FILM = {k: (R2 + k + '/wide.web.mp4', poster(s)) for k, s in ((x['key'], x) for x in SHOWCASES)}
FILM['hannibal'] = (HM + 'hannibal.mp4', HM + 'hannibal.jpg'); FILM['walsh'] = (HM + 'walsh.mp4', HM + 'walsh.jpg')
def opens(k, title): return f'data-open-video="{FILM[k][0]}" data-aspect="16:9" data-title="{e(title)}" data-poster="{FILM[k][1]}"'

DOORS = [
 ('trips', '#04262a', 'I sell trips', 'Tours, coach, cruise, rail, walking and cycling. Show travelers the route before they book.', '<a class="btn" href="/showcase/">See films for trips</a>'),
 ('events', '#240801', 'I run events', 'Rides, races, rallies and festivals. A route reveal, daily clips and your sponsors on screen.', '<a class="btn" href="/made-for/cycling-events/">See films for events</a>'),
 ('stories', '#2b1d00', 'I tell stories', 'YouTube, documentaries, books and museums. Map clips ready to drop into your edit.', f'<button type="button" class="btn" {opens("hannibal", "Hannibal’s march on Rome")}>Watch a story film</button>'),
 ('family', '#1c0f42', 'It’s our own journey', 'Family history, weddings and trips of a lifetime, with your names, dates and photos.', f'<button type="button" class="btn" {opens("walsh", "The Walsh family, 1847 to 1936 (a made-up family)")}>Watch a family film</button>'),
]
SIX = [('peru', 'Lima to Machu Picchu', 'Private journey'), ('blueridge', 'The Blue Ridge Parkway', 'Scenic drive'), ('route66', 'Route 66', 'Road trip'),
       ('dc', 'Four days in Washington DC', 'School trip'), ('rail', 'Switzerland by rail', 'Rail journey'), ('hannibal', 'Hannibal’s march on Rome', 'History')]
DAYS = [('Rockfish Gap to Roanoke'), ('Roanoke to Blowing Rock'), ('Blowing Rock to Asheville'), ('Asheville to Cherokee')]
FAQ = [
 ('What do you need from us?', 'Just the route: a link, a GPX file, a list of places or a few lines describing it. Your logo and colors if you have them, and the date you need it by.'),
 ('Can it match our brand?', 'Yes. The route color, map style, font, panels and logo can all be set to match, and we save them for your next film.'),
 ('What do we get?', 'One film of up to 90 seconds with up to 12 stops, in widescreen, vertical and square, up to 4K. One round of changes is included.'),
 ('Is there sound?', 'Films are silent, so they play by themselves anywhere, including on your website. You can add your own music or voice.'),
 ('Can we keep our route private?', 'Yes. You choose how much the line shows, and we never publish your film without your permission.'),
]
def loop(k, w=880, h=495):
    return f'<div class="film"><img src="{HM}loop-{k}.jpg" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"><video data-loop="{HM}loop-{k}.mp4" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1"></video></div>'
def film_card(k, name, kind):
    s = next((x for x in SHOWCASES if x['key'] == k), None)
    dur, img = (s['dur'], poster(s, 'card')) if s else (97, HM + 'hannibal-card.jpg')
    inner = f'<span class="ph"><img src="{img}" alt="" width="640" height="360" loading="lazy" decoding="async"><span class="len">{dur // 60}:{dur % 60:02d}</span></span><b>{e(name)}</b><span class="k">{e(kind)}</span>'
    return f'<li><a href="/showcase/{s["slug"]}/">{inner}</a></li>' if s else f'<li><button type="button" {opens(k, name)}>{inner}</button></li>'

def home_page(path, index):
    url = f'{BASE}/{path}'
    title, desc = 'Iterra Maps: animated map videos of any journey', 'Tell us the route and we make the film: an animated map video on the real roads, trails and sea routes. For tours, events, channels and family stories.'
    menu = lambda: '<a href="#films">Films</a><a href="#doors">Who it’s for</a><a href="#price">Pricing</a>'
    doc = f'''<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{f'<link rel="canonical" href="{url}">' if index else '<meta name="robots" content="noindex, nofollow">'}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/archivo-home.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" as="image" href="{HM}hero-phone.jpg" media="(max-width: 699px)" fetchpriority="high">
<link rel="preload" as="image" href="{HM}hero-wide.jpg" media="(min-width: 700px)" fetchpriority="high">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Iterra Maps">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{BASE}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#07120e">
<link rel="stylesheet" href="{asset('/assets/home.css')}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="hd">
  <div class="wrap">
    <a class="brand" href="#top" aria-label="Iterra Maps home"><img src="/media/home/mark-white.svg" alt="" width="32" height="32">Iterra Maps</a>
    <nav class="hd-nav" aria-label="Main">{menu()}</nav>
    <div class="hd-right"><a class="btn" href="#start">Send your route</a>
      <button type="button" class="hd-toggle" aria-expanded="false" aria-controls="hd-panel" aria-label="Open menu"><svg width="22" height="22" viewBox="0 0 20 20" aria-hidden="true"><path class="bars" d="M3 5h14M3 10h14M3 15h14"/><path class="x" d="M5 5l10 10M15 5L5 15"/></svg></button></div>
    <div class="hd-panel" id="hd-panel" hidden>{menu()}<a href="/how-it-works/">How it works</a><a href="#start">Send your route</a></div>
  </div>
</header>
<main id="main">
  <section class="hero" id="top" aria-labelledby="h1">
    <div class="hero-film"><picture><source media="(max-width: 699px)" srcset="{HM}hero-phone.jpg"><img src="{HM}hero-wide.jpg" alt="A road trip drawn on a 3D map of the Blue Ridge mountains" width="1600" height="720" fetchpriority="high"></picture>
      <video data-loop="{HM}hero-wide.mp4" data-phone="{HM}hero-phone.mp4" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1"></video></div>
    <div class="hero-in wrap">
      <h1 id="h1"><span>Tell us the route.</span> <span>We make the film.</span></h1>
      <p class="hero-p">An animated map video of your journey, on the real roads, trails and sea routes. For tours, events, channels and family stories.</p>
      <div class="row"><a class="btn" href="#start">Send your route</a><a class="btn btn-line" href="#films">Watch the films</a></div>
    </div>
    <button type="button" class="motion" hidden><svg viewBox="0 0 14 14" aria-hidden="true"><path fill="currentColor" d=""/></svg><span></span></button>
  </section>
  <div class="strip"><ul class="wrap"><li>From {usd('$179', '€169')}</li><li>First version in 5 business days</li><li>Free 15-second sample</li></ul></div>

  <section class="doors" id="doors" aria-labelledby="doors-t">
    <div class="wrap"><h2 class="h2" id="doors-t">What is your journey for?</h2></div>
    <ul class="sq">{''.join(f'<li style="--c: var(--{k}); --t: {t}"><h3>{e(h)}</h3><p>{e(p)}</p>{loop(k)}{b}</li>' for k, t, h, p, b in DOORS)}</ul>
  </section>

  <section class="sec wrap" aria-labelledby="pair-t">
    <h2 class="h2" id="pair-t">You send this. They see that.</h2>
    <div class="pair">
      <div class="paper"><h3>The Blue Ridge Parkway</h3><p>4 days, 469 miles</p><ol>{''.join(f'<li><b>Day {i}</b>{e(d)}</li>' for i, d in enumerate(DAYS, 1))}</ol></div>
      <button type="button" class="shot" {opens('blueridge', 'The Blue Ridge Parkway')}><img src="{poster(SC['blue-ridge-parkway-drive'])}" alt="The same four days as a film, with the route drawn along the mountains" width="1280" height="720" loading="lazy" decoding="async"><span class="btn"><span class="play" aria-hidden="true"></span>Play the film</span></button>
    </div>
  </section>

  <section class="sec wrap two" aria-labelledby="why-t">
    <h2 class="h2" id="why-t">You could make one yourself. Here is what we take off your hands.</h2>
    <dl><div><dt>The real route</dt><dd>We trace the actual roads, trails, ferries and trains, then check every stop against your itinerary.</dd></div>
      <div><dt>Your look</dt><dd>Your logo, colors and font, on a map style chosen to suit the journey.</dd></div>
      <div><dt>Every shape</dt><dd>Widescreen, vertical and square, up to 4K. One order covers your website, Reels and email.</dd></div></dl>
  </section>

  <section class="sec wrap" id="films" aria-labelledby="films-t">
    <div class="head"><h2 class="h2" id="films-t">Six to start with</h2><a href="/showcase/">See all {len(SHOWCASES)} films</a></div>
    <ul class="films">{''.join(film_card(*f) for f in SIX)}</ul>
  </section>

  <section class="sec wrap maker"><p>The person who answers your email is the person who makes your film.</p><p>Iterra Maps is run by Patrick Casey in Dublin, Ireland. <a href="/about/">About us</a></p></section>

  <section class="sec wrap" id="price" aria-labelledby="price-t">
    <div class="head"><h2 class="h2" id="price-t">One price per film</h2>{CUR}</div>
    <div class="prices">
      <div><strong>{usd('$179', '€169')}</strong><span class="d">One film, up to 90 seconds and 12 stops.</span></div>
      <div><strong>{usd('$159', '€149')}</strong><span class="d">Each, for five or more.</span></div>
      <div><strong>{usd('$139', '€129')}</strong><span class="d">Each, for twenty or more.</span></div>
      <div><strong>{usd('$79', '€79')}</strong><span class="d">A short clip of one day or one leg.</span></div>
    </div>
    <p class="prices-foot">Half to start, half on delivery. <a href="/pricing/">See everything that’s included</a></p>
  </section>

  <section class="sec wrap faq" aria-labelledby="faq-t"><h2 class="h2" id="faq-t">Quick answers</h2><div>{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)}</div></section>

  <section class="start" id="start" aria-labelledby="start-t">
    <div class="wrap">
      <div><h2 id="start-t">Where does it go?</h2>
        <p class="start-p">Paste a link, list the stops, or just describe it.</p>
        <p class="start-p">We reply within one business day and send you a free 15-second sample of your own route.</p></div>
      <div>
        <form class="js-form" novalidate data-subject="Route sent (new home page)" data-done="sent">
          <label for="r-route">Your route<textarea id="r-route" name="route" rows="4" placeholder="Cork, New York, Chicago, 1921" required data-missing="Please tell us the route: a link, the stops, or a few words."></textarea></label>
          <label for="r-email">Your email<input id="r-email" name="email" type="email" autocomplete="email" placeholder="you@example.com" required data-missing="Please add your email so we can reply."></label>
          <input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
          <input type="hidden" name="from_page" value="new-home">
          <button class="btn" type="submit">Send your route</button>
          <p class="form-status" role="status" hidden></p>
          <p class="small">Have a GPX file? Email it to <a href="mailto:hello@iterramaps.com">hello@iterramaps.com</a>. <a href="/privacy.html">Privacy notice</a></p>
        </form>
        <div class="done" id="sent" tabindex="-1" hidden><h3>Thank you. We have your route.</h3><p>We’ll reply within one business day.</p></div>
      </div>
    </div>
  </section>
</main>
<footer class="ft"><div class="wrap">
  <ul><li><a href="/showcase/">All films</a></li><li><a href="/how-it-works/">How it works</a></li><li><a href="/pricing/">Pricing</a></li><li><a href="/about/">About</a></li><li><a href="/terms/">Terms</a></li><li><a href="/privacy.html">Privacy notice</a></li><li><a href="#" class="js-cookie-settings">Cookie settings</a></li><li><a href="mailto:hello@iterramaps.com">hello@iterramaps.com</a></li></ul>
  <div class="ft-base"><span>© <span class="js-year">2026</span> Iterra Maps, Dublin, Ireland. The travel companies, events and families in our films are made up.</span><span>{CREDIT}</span></div>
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
    os.makedirs(OUT + path, exist_ok=True); open(OUT + path + 'index.html', 'w').write(us(doc))
def home_preview(): home_page(PREVIEW, False)
