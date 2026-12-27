# The new home page (Dec 2026): moving maps first, then four colored squares. Built as a private preview until Patrick approves it.
from pages import *
import core
OPTIONS = 'for/new-home-q4mv7/options/'
PREVIEW = 'for/new-home-q4mv7/'      # nobody can reach this page from the site, and search engines are told to leave it out
HM = '/media/home/'
CREDIT = 'Map data © OpenStreetMap contributors. Maps: OpenFreeMap, OpenMapTiles. Terrain: Tilezen/AWS, Copernicus EU-DEM, USGS.'
FILM = {k: (R2 + k + '/wide.web.mp4', poster(s)) for k, s in ((x['key'], x) for x in SHOWCASES)}
FILM['hannibal'] = (HM + 'hannibal.mp4', HM + 'hannibal.jpg'); FILM['walsh'] = (HM + 'walsh.mp4', HM + 'walsh.jpg')
def opens(k, title): return f'data-open-video="{FILM[k][0]}" data-aspect="16:9" data-title="{e(title)}" data-poster="{FILM[k][1]}"'

DOORS = [
 ('trips', '#04262a', 'I sell trips', 'Tours, coach, cruise, rail, walking and cycling. Show travelers the route before they book.', '<a class="btn" href="/showcase/">See videos for trips</a>'),
 ('events', '#240801', 'I run events', 'Rides, races, rallies and festivals. A route reveal, daily clips and your sponsors on screen.', '<a class="btn" href="/made-for/cycling-events/">See videos for events</a>'),
 ('stories', '#2b1d00', 'I tell stories', 'YouTube, documentaries, books and museums. Map clips ready to drop into your edit.', f'<button type="button" class="btn" {opens("hannibal", "Hannibal’s march on Rome")}>Watch a story video</button>'),
 ('family', '#1c0f42', 'It’s our own journey', 'Family history, weddings and trips of a lifetime, with your names, dates and photos.', f'<button type="button" class="btn" {opens("walsh", "The Walsh family, 1847 to 1936 (a made-up family)")}>Watch a family video</button>'),
]
SIX = [('peru', 'Lima to Machu Picchu', 'Private journey'), ('blueridge', 'The Blue Ridge Parkway', 'Scenic drive'), ('route66', 'Route 66', 'Road trip'),
       ('dc', 'Four days in Washington DC', 'School trip'), ('rail', 'Switzerland by rail', 'Rail journey'), ('hannibal', 'Hannibal’s march on Rome', 'History')]
LOOKS = [(0, '3D terrain'), (4.7, 'Neon night'), (7.72, 'Island blue'), (12.12, 'Old West'), (16.78, 'City streets'), (20.93, 'Black and gold'), (25.57, 'Antique map'), (29.98, '3D terrain')]   # when each style comes on in hero2-*.mp4
DAYS = [('Rockfish Gap to Roanoke', 'approx. 120 miles', 'Depart in the morning. Drive south on the Blue Ridge Parkway. Stop at Peaks of Otter. Overnight in Roanoke.'),
        ('Roanoke to Blowing Rock', 'approx. 174 miles', 'Continue south on the Parkway. Stop at Mabry Mill. Overnight in Blowing Rock.'),
        ('Blowing Rock to Asheville', 'approx. 90 miles', 'Linn Cove Viaduct, Linville Falls and Mount Mitchell. Overnight in Asheville.'),
        ('Asheville to Cherokee', 'approx. 85 miles', 'Mount Pisgah, Richland Balsam and Waterrock Knob. Arrive in Cherokee. End of tour.')]
DAY_T = [0, 4.35, 9.15, 13.85, 18.75]   # when each day starts in days.mp4
ITIN = '<div class="itin"><h3>Itinerary: The Blue Ridge Parkway<br>4 days, 469 miles</h3>' + ''.join(f'<p><b>Day {i}.</b> {e(a)}, {e(m)}. {e(t)}</p>' for i, (a, m, t) in enumerate(DAYS, 1)) + '</div>'
def screen(btn=True):
    b = f'<button type="button" class="btn" {opens("blueridge", "The Blue Ridge Parkway")}><span class="play" aria-hidden="true"></span>Play the full video</button>' if btn else ''
    return f'<div class="scr"><img src="{HM}days.jpg" alt="The same four days as a video, with the route drawn along the mountains" width="1280" height="720" loading="lazy" decoding="async"><video data-loop="{HM}days.mp4" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1"></video>{b}</div>'
WAY_A = lambda: f'''<div class="wayA"><div class="from"><span class="tag">Your itinerary</span>{ITIN}</div>
      <svg class="via" viewBox="0 0 96 60" aria-hidden="true"><path class="d" d="M8 40C28 6 46 58 82 28" fill="none" stroke="#ff5a36" stroke-width="7" stroke-linecap="round"/><circle cx="8" cy="40" r="8" fill="#fff"/><path class="h" d="M68 16l22 5-9 21z" fill="#ff5a36"/></svg>
      <div class="to"><span class="tag">Your video</span>{screen()}</div></div>'''
WAY_B = lambda: f'''<div class="wayB"><div class="ends"><span class="tag">Your itinerary</span><span class="tag">Your video</span></div><div class="scr" style="overflow:hidden">{screen(False)[17:-6]}{ITIN}<input type="range" min="0" max="100" value="50" aria-label="Slide between the itinerary and the video"><div class="bar"></div></div></div>
      <div class="row"><button type="button" class="btn" {opens("blueridge", "The Blue Ridge Parkway")}><span class="play" aria-hidden="true"></span>Play the full video</button></div>'''
WAY_C = lambda: f'''<div class="wayC" data-days="{DAY_T}"><div class="from"><span class="tag">Your itinerary</span><ol>{''.join(f'<li><button type="button"><b>Day {i}</b>{e(a)}</button></li>' for i, (a, m, t) in enumerate(DAYS, 1))}</ol></div>
      <div class="to"><span class="tag">Your video</span>{screen()}</div></div>'''
WAY_D = lambda: f'''<div class="wayD"><div class="ends"><span class="tag">Your itinerary</span><span class="tag">Your video</span></div><div class="scr">{screen(False)[17:-6]}{ITIN}<svg class="line" viewBox="0 0 1600 840" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M120 760C260 520 380 700 520 560S700 300 860 420 1080 560 1190 360 1380 260 1500 90"/></svg></div></div>
      <div class="row"><button type="button" class="btn" {opens("blueridge", "The Blue Ridge Parkway")}><span class="play" aria-hidden="true"></span>Play the full video</button><button type="button" class="btn btn-line js-again">Show it again</button></div>'''
ICONS3 = {
 'route': '<svg viewBox="0 0 76 76" aria-hidden="true"><path d="M14 62C40 62 20 38 40 36S58 32 58 24" fill="none" stroke="#ff5a36" stroke-width="6" stroke-linecap="round"/><circle cx="14" cy="62" r="7" fill="#eef4ef"/><path d="M58 32c-8-9-12-13-12-18a12 12 0 0 1 24 0c0 5-4 9-12 18z" fill="#1fc9cc"/><circle cx="58" cy="14" r="4.5" fill="#07120e"/></svg>',
 'look': '<svg viewBox="0 0 76 76" aria-hidden="true"><circle cx="27" cy="28" r="18" fill="#1fc9cc"/><circle cx="50" cy="28" r="18" fill="#f2c14e" fill-opacity=".92"/><circle cx="38.500" cy="48" r="18" fill="#ff5a36" fill-opacity=".92"/></svg>',
 'shape': '<svg viewBox="0 0 76 76" aria-hidden="true"><rect x="4" y="8" width="50" height="28" rx="3" fill="#f2c14e"/><rect x="4" y="42" width="28" height="28" rx="3" fill="#c9b6ff"/><rect x="60" y="8" width="0" height="0"/><rect x="38" y="42" width="16" height="28" rx="3" fill="#ff5a36"/></svg>',
}
FAQ = [
 ('What do you need from us?', 'Just the route: a link, a GPX file, a list of places or a few lines describing it. Your logo and colors if you have them, and the date you need it by.'),
 ('Can it match our brand?', 'Yes. The route color, map style, font, panels and logo can all be set to match, and we save them for your next video.'),
 ('What do we get?', 'One video of up to 90 seconds with up to 12 stops, in widescreen, vertical and square, up to 4K. One round of changes is included.'),
 ('Is there sound?', 'Videos are silent, so they play by themselves anywhere, including on your website. You can add your own music or voice.'),
 ('Can we keep our route private?', 'Yes. You choose how much the line shows, and we never publish your video without your permission.'),
]
def loop(k, w=880, h=495):
    return f'<div class="film"><img src="{HM}loop-{k}.jpg" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"><video data-loop="{HM}loop-{k}.mp4" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1"></video></div>'
def film_card(k, name, kind):
    s = next((x for x in SHOWCASES if x['key'] == k), None)
    dur, img = (s['dur'], poster(s, 'card')) if s else (97, HM + 'hannibal-card.jpg')
    inner = f'<span class="ph"><img src="{img}" alt="" width="640" height="360" loading="lazy" decoding="async"><span class="len">{dur // 60}:{dur % 60:02d}</span></span><b>{e(name)}</b><span class="k">{e(kind)}</span>'
    return f'<li><a href="/showcase/{s["slug"]}/">{inner}</a></li>' if s else f'<li><button type="button" {opens(k, name)}>{inner}</button></li>'

def home_page(path, index, options=False):
    url = f'{BASE}/{path}'
    title, desc = 'Your route, animated: map videos by Iterra Maps', 'Send us a route and we turn it into an animated map video, on the real roads, trails and sea routes. For tours, events, channels and family stories.'
    menu = lambda: '<a href="#videos">Videos</a><a href="#doors">Who it’s for</a><a href="#price">Pricing</a>'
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
<link rel="preload" as="image" href="{HM}hero2-phone.jpg" media="(max-width: 699px)" fetchpriority="high">
<link rel="preload" as="image" href="{HM}hero2-wide.jpg" media="(min-width: 700px)" fetchpriority="high">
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
  <div class="open">
  <section class="hero" id="top" aria-labelledby="h1">
    <div class="hero-film"><picture><source media="(max-width: 699px)" srcset="{HM}hero2-phone.jpg"><img src="{HM}hero2-wide.jpg" alt="A road trip drawn on a 3D map of the Blue Ridge mountains" width="1920" height="745" fetchpriority="high"></picture>
      <video data-loop="{HM}hero2-wide.mp4" data-phone="{HM}hero2-phone.mp4" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1"></video></div>
    <div class="hero-in wrap">
      <h1 id="h1"><span>Your route,</span> <span>animated.</span></h1>
      <p class="hero-p"><span>Map videos on the real roads, trails and sea routes.</span> <span>For tours, events, channels and family stories.</span></p>
      <div class="row"><a class="btn" href="#start">Send your route</a><a class="btn btn-line" href="#videos">Watch the videos</a></div>
    </div>
    <div class="now"><p class="look" aria-hidden="true">Map style:<b data-looks="{e(json.dumps(LOOKS))}">3D terrain</b></p><button type="button" class="motion" hidden><svg viewBox="0 0 14 14" aria-hidden="true"><path fill="currentColor" d=""/></svg></button></div>
  </section>
  <div class="strip"><ul class="wrap"><li>From {usd('$179', '€169')}</li><li>First version in 5 business days</li><li>Free 15-second sample</li></ul></div>
  </div>

  <section class="doors" id="doors" aria-labelledby="doors-t">
    <div class="wrap"><h2 class="h2" id="doors-t">What is your journey for?</h2></div>
    <ul class="sq">{''.join(f'<li style="--c: var(--{k}); --t: {t}"><h3>{e(h)}</h3><p>{e(p)}</p>{loop(k)}{b}</li>' for k, t, h, p, b in DOORS)}</ul>
  </section>

  <section class="sec wrap" aria-labelledby="pair-t">
    <h2 class="h2" id="pair-t">You send this. They see that.</h2>
    {WAY_A()}
  </section>

  <div class="band"><section class="wrap two" aria-labelledby="why-t">
    <h2 class="h2" id="why-t">Here’s what we do for you</h2>
    <dl><div>{ICONS3['route']}<dt>The real route</dt><dd>We trace the actual roads, trails, ferries and trains, then check every stop against your itinerary.</dd></div>
      <div>{ICONS3['look']}<dt>Your look</dt><dd>Your logo, colors and font, on a map style chosen to suit the journey.</dd></div>
      <div>{ICONS3['shape']}<dt>Every shape</dt><dd>Widescreen, vertical and square, up to 4K. One order covers your website, Reels and email.</dd></div></dl>
  </section></div>

  <section class="sec wrap" id="videos" aria-labelledby="films-t">
    <div class="head"><h2 class="h2" id="films-t">Six to start with</h2><a href="/showcase/">See all {len(SHOWCASES)} videos</a></div>
    <ul class="films">{''.join(film_card(*f) for f in SIX)}</ul>
  </section>

  <div class="band" id="price"><section class="wrap" aria-labelledby="price-t">
    <div class="head"><h2 class="h2" id="price-t">One price per video</h2>{CUR}</div>
    <div class="prices">
      <div><strong>{usd('$179', '€169')}</strong><span class="d">One video, up to 90 seconds and 12 stops.</span></div>
      <div><strong>{usd('$159', '€149')}</strong><span class="d">Each, for five or more.</span></div>
      <div><strong>{usd('$139', '€129')}</strong><span class="d">Each, for twenty or more.</span></div>
      <div><strong>{usd('$79', '€79')}</strong><span class="d">A short clip of one day or one leg.</span></div>
    </div>
    <p class="prices-foot">Half to start, half on delivery. <a href="/pricing/">See everything that’s included</a></p>
  </section></div>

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
  <ul><li><a href="/showcase/">All videos</a></li><li><a href="/how-it-works/">How it works</a></li><li><a href="/pricing/">Pricing</a></li><li><a href="/about/">About</a></li><li><a href="/terms/">Terms</a></li><li><a href="/privacy.html">Privacy notice</a></li><li><a href="#" class="js-cookie-settings">Cookie settings</a></li><li><a href="mailto:hello@iterramaps.com">hello@iterramaps.com</a></li></ul>
  <div class="ft-base"><span>© <span class="js-year">2026</span> Iterra Maps, Dublin, Ireland. The travel companies, events and families in our videos are made up.</span><span>{CREDIT}</span></div>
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
    if options:   # the same head and scripts, with the four versions of the itinerary section in place of the page
        ways = [('A', 'A route from one to the other', 'A plain page on the left, a video already playing on the right, and a route running between them. It makes sense at a glance, with nothing to press. This is the one Patrick chose.', WAY_A),
                ('B', 'Slide it across', 'The itinerary covers the video, and people pull it aside themselves. It moves once by itself to show that it slides.', WAY_B),
                ('C', 'The list comes alive', 'Each line of the itinerary lights up as the video reaches that day. People can press a day to jump to it.', WAY_C),
                ('D', 'The page turns into the video', 'The itinerary fills the screen, a route draws itself across it, and the page becomes the video.', WAY_D)]
        secs = ''.join(f'<section class="sec wrap"><div class="pick"><h2 class="n"><b>Option {l}.</b> {e(n)}</h2><p>{e(d)}</p></div><p class="h2" style="margin-top:44px">You send this. They see that.</p>{w()}</section>' for l, n, d, w in ways)
        a, z = doc.index('<main id="main">') + 16, doc.index('</main>')
        doc = doc[:a] + '<div class="wrap" style="padding-top:120px"><h1 class="h2">Four ways to show it</h1><p style="margin-top:16px;font-size:20px"><a href="/' + PREVIEW + '">Back to the new home page</a></p></div>' + secs + '<div class="sec"></div>' + doc[z:]
        doc = doc.replace('href="#', 'href="/' + PREVIEW + '#')
    os.makedirs(OUT + path, exist_ok=True); open(OUT + path + 'index.html', 'w').write(us(doc))
def home_preview(): home_page(PREVIEW, False); home_page(OPTIONS, False, True)
