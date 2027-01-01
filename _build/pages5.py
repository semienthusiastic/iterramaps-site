# The new home page (Dec 2026): moving maps first, then four colored squares. Built as a private preview until Patrick approves it.
from shell6 import *
from meta import META
HM = '/media/home/'
FILM = {k: (R2 + k + '/wide.web.mp4', poster(s)) for k, s in ((x['key'], x) for x in SHOWCASES)}
FILM['hannibal'] = (HM + 'hannibal.mp4', HM + 'hannibal.jpg'); FILM['walsh'] = (HM + 'walsh.mp4', HM + 'walsh.jpg')
def opens(k, title): return f'data-open-video="{FILM[k][0]}" data-aspect="16:9" data-title="{e(title)}" data-poster="{FILM[k][1]}"'

DOORS = [
 ('trips', '#04262a', 'I sell trips', 'Show travelers your tour, cruise or rail route before they book.', '<a class="btn" href="/made-for/tours/">See videos for trips</a>'),
 ('events', '#240801', 'I run events', 'Reveal your ride, race or rally, with sponsors on screen.', '<a class="btn" href="/made-for/cycling-events/">See videos for events</a>'),
 ('stories', '#2b1d00', 'I tell stories', 'Map clips for YouTube, documentaries, books and museums.', '<a class="btn" href="/made-for/stories/">See videos for stories</a>'),
 ('family', '#1c0f42', 'It’s our own journey', 'Family history, weddings and once-in-a-lifetime trips.', '<a class="btn" href="/made-for/family-history/">See videos for families</a>'),
]
SIX = [('peru', 'Lima to Machu Picchu', 'Private journey'), ('blueridge', 'The Blue Ridge Parkway', 'Scenic drive'), ('route66', 'Route 66', 'Road trip'),
       ('dc', 'Four days in Washington DC', 'School trip'), ('rail', 'Switzerland by rail', 'Rail journey'), ('hannibal', 'Hannibal’s march on Rome', 'History')]
LOOKS = [(0, 'Photo flight'), (11.0, 'Neon night'), (13.22, 'Island blue'), (17.62, 'Old West'), (22.28, 'City streets'), (26.43, 'Black and gold'), (31.07, 'Antique map'), (34.9, 'Photo flight')]   # when each style comes on in hero3-*.mp4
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
def doors(h='h3'): return ''.join(f'<li style="--c: var(--{k}); --t: {t}"><{h}>{e(hd)}</{h}><p>{e(p)}</p>{loop(k)}{b}</li>' for k, t, hd, p, b in DOORS)
def film_card(k, name, kind):
    s = next((x for x in SHOWCASES if x['key'] == k), None)
    dur, img = (s['dur'], poster(s, 'card')) if s else (97, HM + 'hannibal-card.jpg')
    inner = f'<span class="ph"><img src="{img}" alt="" width="640" height="360" loading="lazy" decoding="async"><span class="len">{dur // 60}:{dur % 60:02d}</span></span><b>{e(name)}</b><span class="k">{e(kind)}</span>'
    return f'<li><a href="/showcase/{s["slug"]}/">{inner}</a></li>' if s else f'<li><button type="button" {opens(k, name)}>{inner}</button></li>'

def flight():
    """Photo flights (1 Jan 2027): our own Going-to-the-Sun Road, on USGS aerial photos. Always shown with: by quote, and only where sharp photos exist."""
    return f'''  <div class="band"><section class="wrap flight" aria-labelledby="flight-t">
    <h2 class="h2" id="flight-t">Photo flights: your route over real aerial photos</h2>
    <p class="lead2">The camera flies along with your route, past the real mountains, lakes and roads. This is <span class="nb">Going-to-the-Sun</span> Road in Glacier National Park, Montana: 48 miles in 52 seconds.</p>
    <div class="flight-v"><figure>{video(R2 + 'flight/wide.mp4', 'Photo flight along Going-to-the-Sun Road, Montana', '/media/showcase/flight-wide.jpg', auto=True)}<figcaption>Widescreen</figcaption></figure>
      <figure>{video(R2 + 'flight/vertical.mp4', 'Photo flight along Going-to-the-Sun Road, vertical version', '/media/showcase/flight-vertical.jpg', 'tall')}<figcaption>Vertical</figcaption></figure></div>
    <div class="flight-q"><p><b>Priced by quote.</b> We can make one wherever sharp aerial photos exist. Tell us your route and we’ll check.</p><div class="row"><a class="btn" href="#start">Ask about your route</a><a class="btn btn-line" href="/showcase/going-to-the-sun-road/">See what’s in this video</a></div></div>
  </section></div>'''

def home():
    title, desc = META['']
    pre = f'''<link rel="preload" as="image" href="{HM}hero3-phone.jpg" media="(max-width: 699px)" fetchpriority="high">
<link rel="preload" as="image" href="{HM}hero3-wide.jpg" media="(min-width: 700px)" fetchpriority="high">
'''
    org = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Iterra Maps", "url": BASE + "/", "logo": BASE + "/brand/iterra-mark-512.png", "image": BASE + "/og-image.jpg", "email": "hello@iterramaps.com",
           "description": "Animated route map videos for tour companies, events, channels and families.", "areaServed": ["US", "IE", "GB"], "priceRange": "$$", "address": {"@type": "PostalAddress", "addressLocality": "Dublin", "addressCountry": "IE"}}
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": "Iterra Maps", "url": BASE + "/"}
    doc = head(title, desc, '', '/og-image.jpg', [org, site, faq_ld(FAQ)], pre) + header6('', home=True) + f'''<main id="main">
  <div class="open">
  <section class="hero" id="top" aria-labelledby="h1">
    <div class="hero-film"><picture><source media="(max-width: 699px)" srcset="{HM}hero3-phone.jpg"><img src="{HM}hero3-wide.jpg" alt="Going-to-the-Sun Road in Montana, drawn in red on real aerial photos of the mountains" width="1920" height="744" fetchpriority="high"></picture>
      <video data-loop="{HM}hero3-wide.mp4" data-phone="{HM}hero3-phone.mp4" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1"></video></div>
    <div class="hero-in wrap">
      <h1 id="h1"><span>Your route,</span> <span>animated.</span></h1>
      <p class="hero-p"><span>Map videos on the real roads, trails and sea routes.</span> <span>For tours, events, channels and family stories.</span></p>
      <div class="row"><a class="btn" href="#start">Send your route</a><a class="btn btn-line" href="#videos">Watch the videos</a></div>
    </div>
    <div class="now"><p class="look" aria-hidden="true">Map style:<b data-looks="{e(json.dumps(LOOKS))}">Photo flight</b></p><button type="button" class="motion" hidden><svg viewBox="0 0 14 14" aria-hidden="true"><path fill="currentColor" d=""/></svg></button></div>
  </section>
  <div class="strip"><ul class="wrap"><li>From {usd('$179', '€169')}</li><li>First version in 5 business days</li><li>Free 15-second sample</li></ul></div>
  </div>

  <section class="doors" id="doors" aria-labelledby="doors-t">
    <div class="wrap"><h2 class="h2" id="doors-t">What is your journey for?</h2></div>
    <ul class="sq">{doors()}</ul>
  </section>

{flight()}

  <section class="sec wrap" aria-labelledby="pair-t">
    <h2 class="h2" id="pair-t">You send this. They see that.</h2>
    {WAY_A()}
  </section>

  <div class="band"><section class="wrap two" aria-labelledby="why-t">
    <h2 class="h2" id="why-t">Here’s what we do for you</h2>
    <dl><div>{ICONS3['route']}<dt>Your real route</dt><dd>We trace the actual roads, trails, ferries and trains, then check every stop against your itinerary.</dd></div>
      <div>{ICONS3['look']}<dt>Your look &amp; feel</dt><dd>Your logo, colors and font, on a map style chosen to suit the journey.</dd></div>
      <div>{ICONS3['shape']}<dt>Your video, everywhere</dt><dd>Website, social media, email, trade shows or TV. One order gives you widescreen, vertical and square, up to 4K.</dd></div></dl>
  </section></div>

{client()}

  <section class="sec wrap" id="videos" aria-labelledby="films-t">
    <div class="head"><h2 class="h2" id="films-t">Six to start with</h2><a href="/showcase/">See all {len(SHOWCASES) + 3} videos</a></div>
    <ul class="films">{''.join(film_card(*f) for f in SIX)}</ul>
  </section>

  <div class="band" id="price"><section class="wrap" aria-labelledby="price-t">
    <div class="head"><h2 class="h2" id="price-t">One price per video</h2>{CUR}</div>
    <div class="prices">
      <div><strong>{usd('$179', '€169')}</strong><span class="d">One video, up to 90 seconds and 12 stops.</span></div>
      <div><strong>{usd('$159', '€149')}</strong><span class="d">Each, for five or more.</span></div>
      <div><strong>{usd('$139', '€129')}</strong><span class="d">Each, for twenty or more.</span></div>
      <div><strong>{usd('$79', '€79')}</strong><span class="d">A short clip of one day or leg.</span></div>
    </div>
    <p class="prices-foot">Half to start, half on delivery. Photo flights are priced by quote. <a href="/pricing/">See everything that’s included</a></p>
  </section></div>

  <section class="sec wrap faq" aria-labelledby="faq-t"><h2 class="h2" id="faq-t">Quick answers</h2><div>{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)}</div></section>

{start('')}
</main>
''' + footer6()
    put('', doc)
