# The rest of the site in the new look (Dec 2026): videos, who it's for, how it works, pricing, sample, about, terms, privacy.
from shell6 import *
from meta import META
import pages, pages2, pages3, pages4, pages5, looks_data
HM = '/media/home/'
M6 = {   # titles and descriptions that change with the new site; the rest come from meta.py
 'showcase/': ('Animated route map video examples · Iterra Maps', 'Watch 25 animated route map videos: road trips, bike tours, coach tours, cruises, rail, charity rides, history and family stories, in many map styles.'),
 'showcase/going-to-the-sun-road/': ('Going-to-the-Sun Road photo flight · Iterra Maps', 'Fly the 48 miles of Going-to-the-Sun Road in Glacier National Park on real aerial photos, from Lake McDonald over Logan Pass to Saint Mary.'),
 'made-for/': ('Who our route map videos are for · Iterra Maps', 'Animated route map videos for tour companies, events, YouTube channels, documentaries, museums and families. Pick yours and watch an example.'),
 'made-for/tours/': ('Route map videos for tours and trips · Iterra Maps', 'Show travelers the whole trip in about a minute: animated route map videos for tours, cruises, rail, walking, school trips and private journeys.'),
 'made-for/stories/': ('Map animations for YouTube and documentaries · Iterra Maps', 'Animated map videos for YouTube channels, documentaries, books and museums: journeys, voyages and marches on the real ground, ready for your edit.'),
 'made-for/family-history/': ('Family history and wedding map videos · Iterra Maps', 'Your family’s journey as an animated map video: emigration stories, weddings, honeymoons and trips of a lifetime, with your names, dates and photos.'),
 'about/': ('About Iterra Maps: route map videos, made in Dublin', 'Iterra Maps is run by Patrick Casey in Dublin, Ireland. We make animated route map videos for tours, events, channels and families.'),
 'sample.html': ('Free sample of your own route · Iterra Maps', 'Send us a route and we send back a free 15-second animated map video of part of it, in your colors. We reply within one business day.'),
 'terms/': ('Terms · Iterra Maps', 'The terms for every Iterra Maps order: quotes, payment, using the videos and your material.'),
 'thanks.html': ('Thank you · Iterra Maps', 'We have your route.'), '404.html': ('Page not found · Iterra Maps', 'This page isn’t on the map.'),
 'privacy.html': ('Privacy notice · Iterra Maps', 'What happens to the details you send through this website.'),
}
for _k, (_t, _d) in M6.items(): assert len(_t) <= 60 and len(_d) <= 155, (_k, len(_t), len(_d))
def out(path, body, cur='', og='/og-image.jpg', ld=(), index=True, main='', cta='#start', extra=''):
    t, d = M6.get(path) or META[path]
    put(path, head(t, d, path, og, ld, extra) + header6(cur, cta=cta) + f'<main id="main"{f" class={chr(34)}{main}{chr(34)}" if main else ""}>\n{body}\n</main>\n' + footer6(), index)
bc = lambda *x: bc_ld([('Iterra Maps', '')] + list(x))
def faq(qs, h='Quick answers', ident='faq-t'):
    return f'''  <section class="sec wrap faq" aria-labelledby="{ident}"><h2 class="h2" id="{ident}">{e(h)}</h2><div>{''.join(f'<details><summary>{e(q)}</summary><p>{a}</p></details>' for q, a in qs)}</div></section>'''
def pts(items, cls=''):
    """A grid of short points: (title, text) or (title, text, second of the video where it shows)."""
    def one(x):
        j = f'<button type="button" class="jump" data-at="{x[2]}"><span class="play" aria-hidden="true"></span>Watch it at {x[2] // 60}:{x[2] % 60:02d}</button>' if len(x) > 2 else ''
        return f'<li><h3>{e(x[0])}</h3><p>{e(x[1])}</p>{j}</li>'
    return f'<ul class="pts{" " + cls if cls else ""}">{"".join(one(x) for x in items)}</ul>'
PRICE = f'''<div class="band"><section class="wrap" aria-labelledby="price-t">
    <div class="head"><h2 class="h2" id="price-t">One price per video</h2>{CUR}</div>
    <div class="prices">
      <div><strong>{usd('$179', '€169')}</strong><span class="d">One video, up to 90 seconds and 12 stops.</span></div>
      <div><strong>{usd('$159', '€149')}</strong><span class="d">Each, for five or more.</span></div>
      <div><strong>{usd('$139', '€129')}</strong><span class="d">Each, for twenty or more.</span></div>
      <div><strong>{usd('$79', '€79')}</strong><span class="d">A short clip of one day or leg.</span></div>
    </div>
    <p class="prices-foot">Half to start, half on delivery. <a href="/pricing/">See everything that’s included</a></p>
  </section></div>'''
A = dict(
 need=('What do you need from us?', 'Just the route: a link, a GPX file, a list of places or a few lines describing it. Your logo and colors if you have them, and the date you need it by.'),
 brand=('Can it match our brand?', 'Yes. The route color, map style, font, panels and logo can all be set to match, and we save them for your next video.'),
 time=('How long does it take?', 'A free sample usually takes 2 to 3 business days. For a full video, you get a first version within 5 business days of sending the route, for up to five videos. For bigger orders we agree a schedule with you.'),
 get=('What do we get?', 'One video of up to 90 seconds with up to 12 stops, in widescreen, vertical and square, up to 4K. One round of changes is included.'),
 sound=('Is there sound?', 'Videos are silent, so they play by themselves anywhere, including on your website. You can add your own music or voice.'),
 private=('Can we keep our route private?', 'Yes. You choose how much the line shows: the exact roads, a simplified line, or gentle curves from town to town. We never publish your video without your permission.'),
 site=('How do we put it on our website?', 'You get ordinary MP4 files. They upload to your website, YouTube, Instagram or an email tool like any other video.'),
 change=('What if the route changes later?', 'Send us the new route. Your route and style are saved, so we remake the videos it affects at half their price.'),
 mark=('What is the small Iterra Maps mark?', f'Each video carries a small, semi-transparent Iterra Maps mark in one corner. A clean version without it is {usd("$29", "€29")} more per video.'),
 own=('Where can we use the videos?', 'Anywhere you like, for as long as you like. The map credit (© OpenStreetMap contributors) stays in the corner, as the map license requires.'),
 clip=('What is a short clip?', 'A video of one day or one leg, up to 20 seconds. Events use them for a daily countdown, and tour companies for single days and big climbs.'),
 sample=('Is the sample really free?', 'Yes. Send one route and we make a 15-second sample of part of it, in your colors.'),
)

# ---------------------------------------------------------------- the 22 example pages
DATA = {}
def _grab(slug, crumb, title, desc, eyebrow, h1, lead, caption, in_title, in_cards, shapes_text, send, upload='2026-11-01', extra=''):
    DATA[slug] = dict(h1=h1, desc=desc, lead=lead, caption=caption, cards=[(t, p) for _, t, p in in_cards], send=send, upload=upload)
def collect(dates):
    keep = [(m, m.showcase_page) for m in (pages2, pages3, pages4)]
    for m, _ in keep: m.showcase_page = _grab
    pages2.new_showcases(dates); pages3.batch2_showcases(dates); pages4.batch3_showcases(dates)
    for m, f in keep: m.showcase_page = f
    SEND = ['A link to the tour on your website, or the day-by-day itinerary', 'GPX files of your routes, if you have them', 'Your logo and colors, if you have them']
    DATA['napa-and-sonoma-by-bike'] = dict(h1='Napa and Sonoma by bike, in five days', upload='2026-10-25', lead='Five days of riding from Healdsburg to Sonoma on the real roads, with a card for each overnight town and the Oakville Grade climbed in 3D.',
      caption='Vine & Valley Cycling Co. is a made-up brand for this example.', send=SEND, cards=[
       ('Every day on the real roads', 'Dry Creek Road, Chalk Hill Road, the Silverado Trail and the back roads through Carneros.', 8), ('A card for each overnight town', 'The nights there, the day’s distance and what’s in town, as the riders arrive.', 36),
       ('The optional climb in its own color', 'Day 4 has two ways to Sonoma. The Oakville Grade option is drawn in gold, with a key.', 53), ('The big climb in 3D', 'A second part follows the bike up the Oakville Grade, with the elevation underneath.', 90),
       ('Miles that add up', 'The counter runs as the bike goes, so the size of each day is clear.', 30), ('The tour company’s brand', 'Wine-country colors, serif type and a bike icon.', 0)])
    DATA['alaska-inside-passage'] = dict(h1='Alaska’s Inside Passage, by small ship', upload='2026-10-28', lead='A week from Vancouver to Sitka on the real sailing channels, with a card at every port.',
      caption='Northwater Small Ship Cruises is a made-up brand for this example.', send=['A link to the cruise on your website, or the itinerary', 'Photos for the port cards, if you’d like them', 'Your logo and colors, if you have them'], cards=[
       ('Sailing the real channels', 'The line follows the water, through Johnstone Strait, Lynn Canal and Icy Strait.', 10), ('A card at every port', 'What to see there, as the ship arrives.', 25),
       ('A camera that fits each leg', 'It pulls out for the long crossing to Ketchikan and moves in for the short hop up Lynn Canal.', 45), ('Title and end cards', 'The cruise’s name to open, and a closing card with the next step.', 80)])
    DATA['texas-hill-country-charity-ride'] = dict(h1='A two-day charity ride through the Texas Hill Country', upload='2026-10-30', lead='129 miles from Dripping Springs to Comfort, with every rest stop and lunch stop on the map and the ride’s sponsors on screen from start to finish.',
      caption='The Cedar Hills Children’s Ride and its sponsors are made up for this example.', send=['Your route: GPX files, Ride with GPS links or the cue sheet', 'Your rest stops and lunch stops, with their mile markers', 'Your logo and your sponsors’ logos'], cards=[
       ('Every rest stop and lunch stop', 'Each gets a card with its mile marker and what’s there: water, food, mechanics.', 15), ('Sponsors on screen all ride long', 'One at a time in the corner while the route plays, then all together on the end card.', 24),
       ('The climbing, mile by mile', 'An elevation profile fills along the bottom as the riders go.', 32), ('The overnight, on its own card', 'Fredericksburg closes Day 1 with the day’s miles, dinner and camping.', 49),
       ('Each day in its own color', 'Day 1 in green, Day 2 in orange, with a small key in the corner.', 55), ('The real roads', 'Fitzhugh Road, Pedernales Falls Road and Old San Antonio Road, mile for mile.', 8)])
ALSO = {'cycling': 'cycling-tours', 'coach': 'motorcoach-tours', 'events': 'cycling-events'}
def vcard(img, name, kind, dur, href=None, attrs='', groups='', h='h3'):
    inner = f'<span class="ph"><img src="{img}" alt="" width="640" height="360" loading="lazy" decoding="async"><span class="len">{dur}</span></span><b>{e(name)}</b><span class="k">{e(kind)}</span>'
    g = f' data-kind="{groups}"' if groups else ''
    return f'<li{g}><a href="{href}">{inner}</a></li>' if href else f'<li{g}><button type="button" {attrs}>{inner}</button></li>'
mmss = lambda s: f'{s // 60}:{s % 60:02d}'
def sc_vcard(s, groups=''): return vcard(poster(s, 'card'), s['name'], s['tag'], mmss(s['dur']) if s['key'] != 'looks' else '20 styles', f'/showcase/{s["slug"]}/', groups=groups)
STORY = [vcard(HM + 'hannibal-card.jpg', 'Hannibal’s march on Rome', 'History', '1:37', '/made-for/stories/', groups='stories'), vcard(HM + 'walsh-card.jpg', 'The Walsh family, 1847 to 1936', 'Family history', '1:34', '/made-for/family-history/', groups='stories')]
def related(s, n=3):
    same = [x for x in SHOWCASES if x is not s and x['kind'] == s['kind']][:1]
    rest = [x for x in SHOWCASES if x is not s and x['kind'] != s['kind'] and x['key'] != 'looks']; i = SHOWCASES.index(s)
    pick = same + [rest[(i * 5 + k * 7) % len(rest)] for k in range(8)]; o = []
    for x in pick:
        if x not in o: o.append(x)
    return o[:n]
def example(slug):
    s, d = SC[slug], DATA[slug]; k = s['key']
    lead = re.sub(r'\s*Watch it first, then see.*$', '', d['lead'])
    cap = re.sub(r'^.*?(seconds|minute)\.\s*', '', re.sub(r'^Widescreen 16:9,[^.]*\.\s*', '', re.sub(r'^The route video, widescreen 16:9,[^.]*\.\s*', '', d['caption'])))
    shapes = f'''  <div class="band"><section class="wrap shapes" aria-labelledby="shapes-t">
    <div><h2 class="h2" id="shapes-t">The same route, in every shape</h2><p class="lead2">Widescreen for your website and YouTube, vertical for Reels and Stories, square for feeds and email. One order covers them all.</p></div>
    <figure class="tall">{video(R2 + k + '/vertical.mp4', s['name'] + ', vertical version', None, 'tall', thumb=20)}<figcaption>Vertical</figcaption></figure>
    <figure class="sqr">{video(R2 + k + '/square.mp4', s['name'] + ', square version', None, 'sq', thumb=20)}<figcaption>Square</figcaption></figure>
  </section></div>''' if k in SHAPED else ''
    if k == 'events':
        days = [(1, 'Grand Haven to Pentwater'), (2, 'Pentwater to Manistee'), (3, 'Manistee to Glen Arbor'), (4, 'Glen Arbor to Traverse City'), (5, 'Traverse City to Charlevoix'), (6, 'Charlevoix to Mackinaw City')]
        shapes = f'''  <div class="band"><section class="wrap" aria-labelledby="days-t"><h2 class="h2" id="days-t">A 12-second clip for each day</h2><p class="lead2">One day’s towns and roads, vertical, ready for Reels, Stories and the rider email the night before.</p>
    <div class="six">{''.join(f'<figure>{video(R2 + f"events/day-{n}.mp4", f"Day {n}: {t}", None, "tall", thumb=6)}<figcaption><b>Day {n}</b>{e(t)}</figcaption></figure>' for n, t in days)}</div></section></div>'''
    who = f' <a href="/made-for/{s["mf"]}/">See how we make videos for {e(MF[s["mf"]]["long"].lower())}</a>.' if s['mf'] else ''
    body = f'''  <section class="top wrap">
    <a class="back" href="/showcase/">All videos</a>
    <h1>{e(d['h1'])}</h1>
    <p class="lead">{e(lead)}</p>
    <figure class="main-video">{video(R2 + k + '/wide.mp4', 'Animated route map: ' + s['name'], poster(s), auto=True, main=True)}<figcaption>{e(cap)}</figcaption></figure>
  </section>
  <section class="sec wrap" aria-labelledby="in-t"><h2 class="h2" id="in-t">What to look for</h2>{pts(d['cards'])}</section>
{shapes}
  <section class="sec wrap two" aria-labelledby="need-t">
    <h2 class="h2" id="need-t">Want one like this?</h2>
    <div class="need"><p>All you send us is:</p><ul>{''.join(f'<li>{e(x)}</li>' for x in d['send'])}</ul><p>From {usd('$179', '€169')} a video.{who}</p><div class="row"><a class="btn" href="#start">Send your route</a><a class="btn btn-line" href="/pricing/">See pricing</a></div></div>
  </section>
  <section class="sec wrap" aria-labelledby="more-t"><div class="head"><h2 class="h2" id="more-t">Watch another</h2><a href="/showcase/">See all videos</a></div><ul class="films">{''.join(sc_vcard(x) for x in related(s))}</ul></section>
{start('video: ' + s['name'])}'''
    vid = {"@context": "https://schema.org", "@type": "VideoObject", "name": d['h1'], "description": META[f'showcase/{slug}/'][1], "thumbnailUrl": [BASE + poster(s)], "uploadDate": d['upload'],
           "duration": f"PT{s['dur'] // 60}M{s['dur'] % 60}S", "contentUrl": f"{R2}{k}/wide.mp4", "publisher": {"@type": "Organization", "name": "Iterra Maps", "url": BASE + "/"}}
    out(f'showcase/{slug}/', body, 'showcase', poster(s), [vid, bc(('Videos', 'showcase/'), (s['name'], f'showcase/{slug}/'))])

def looks():
    s = SC['one-route-many-looks']; src = open(LEG + 'showcase/one-route-many-looks/index.html').read()
    fams = re.findall(r'<div class="lv-fam" data-fam="(\w+)"[^>]*>\s*<h2[^>]*>(.*?) <span>(.*?)</span></h2>(.*?)</ul>', src, re.S); assert len(fams) == 6, len(fams)
    n = 0; secs = ''; chips = ''
    for f, name, sub, inner in fams:
        items = re.findall(r'<li><figure>.*?looks/([a-z]+)(?:\.web)?\.mp4.*?<h3>(.*?)</h3><p>(.*?)</p><p class="pg-lv-for">Suits: (.*?)</p>', inner, re.S); lis = ''
        for k, t, p, w in items:
            n += 1
            lis += f'<li><figure>{video(R2 + "looks/" + k + ".mp4", html.unescape(t) + " style", f"/media/showcase/looks-{k}.jpg", auto=True, main=n == 1, thumb=3)}<figcaption><h3>{t}</h3><p>{p}</p><p class="suits">Suits: {w[0].lower() + w[1:]}</p></figcaption></figure></li>'
        chips += f'<button type="button" class="chip lv-chip" data-fam="{f}" aria-pressed="false">{name}</button>'
        secs += f'<div class="lv-fam" data-fam="{f}"><h2 class="h3">{name}</h2><p class="sub">{sub}</p><ul class="styles">{lis}</ul></div>'
    assert n == 20, n
    body = f'''  <section class="top wrap">
    <a class="back" href="/showcase/">All videos</a>
    <h1>One route, twenty map styles</h1>
    <p class="lead">The same bike tour made twenty ways. Pick a style to start from, or we match your brand.</p>
  </section>
  <section class="wrap lv2 pg-lv" aria-label="The same route in 20 map styles">
    <div class="lv-bar"><div class="chips" role="group" aria-label="Show styles"><button type="button" class="chip lv-chip" data-fam="all" aria-pressed="true">All 20</button>{chips}</div><button type="button" class="btn btn-line pg-lv-sync">Play all from the start</button></div>
    {secs}
  </section>
{start('map styles', 'Which one is yours?', 'Tell us the route and the style you like, or send your logo and we match it.', 'Our Tuscany tour, in Vintage Atlas. https://…')}'''
    vid = {"@context": "https://schema.org", "@type": "VideoObject", "name": "One route, twenty map styles", "description": META['showcase/one-route-many-looks/'][1], "thumbnailUrl": [BASE + '/media/showcase/looks-poster.jpg'], "uploadDate": '2026-11-08', "duration": "PT0M30S", "contentUrl": R2 + 'looks/poster.mp4', "publisher": {"@type": "Organization", "name": "Iterra Maps", "url": BASE + "/"}}
    out('showcase/one-route-many-looks/', body, 'showcase', poster(s), [vid, bc(('Videos', 'showcase/'), ('Map styles', 'showcase/one-route-many-looks/'))])

def flight_page():
    cards = [('The real mountains', 'Real aerial photos, laid over the real shape of the ground.', 24), ('Hidden when it should be', 'The road goes out of sight behind a ridge and comes back, as it would from a plane.', 33), ('The famous places, named', 'Lake McDonald, The Loop, Logan Pass and Saint Mary Lake, as the rider gets there.', 30),
             ('The road ahead', 'A dashed line shows where the route goes next.', 9), ('The camera turns with the road', 'It swings around at Logan Pass and follows the descent to Saint Mary.', 36), ('The whole road at the end', 'The camera pulls back until all 48 miles are in view.', 47)]
    body = f'''  <section class="top wrap">
    <a class="back" href="/showcase/">All videos</a>
    <h1>Going-to-the-Sun Road, from the air</h1>
    <p class="lead">A photo flight: 48 miles across Glacier National Park in Montana, from Apgar over Logan Pass to Saint Mary, on real aerial photos.</p>
    <figure class="main-video">{video(R2 + 'flight/wide.mp4', 'Photo flight along Going-to-the-Sun Road, Montana', '/media/showcase/flight-wide.jpg', auto=True, main=True)}<figcaption>One of our own. Aerial photos: USGS The National Map.</figcaption></figure>
  </section>
  <section class="sec wrap" aria-labelledby="in-t"><h2 class="h2" id="in-t">What to look for</h2>{pts(cards)}</section>
  <div class="band"><section class="wrap shapes shapes-2" aria-labelledby="shapes-t">
    <div><h2 class="h2" id="shapes-t">Made for phones too</h2><p class="lead2">The same flight in vertical, with its own camera, for Reels, Shorts and Stories.</p></div>
    <figure class="tall">{video(R2 + 'flight/vertical.mp4', 'Photo flight along Going-to-the-Sun Road, vertical version', '/media/showcase/flight-vertical.jpg', 'tall')}<figcaption>Vertical</figcaption></figure>
  </section></div>
  <section class="sec wrap two" aria-labelledby="need-t">
    <h2 class="h2" id="need-t">Want to fly your route?</h2>
    <div class="need"><p>Photo flights are priced by quote, because every route is different. We can make one wherever sharp aerial photos exist. Send us your route and we’ll tell you if yours is covered, and the price.</p><div class="row"><a class="btn" href="#start">Ask about your route</a><a class="btn btn-line" href="/pricing/">See our other prices</a></div></div>
  </section>
  <section class="sec wrap" aria-labelledby="more-t"><div class="head"><h2 class="h2" id="more-t">Watch another</h2><a href="/showcase/">See all videos</a></div><ul class="films">{''.join(sc_vcard(next(x for x in SHOWCASES if x['key'] == k)) for k in ('blueridge', 'peru', 'route66'))}</ul></section>
{start('photo flight', 'Which route shall we fly?', place='Beartooth Highway, Red Lodge to Cooke City').replace('We reply within one business day and send you a free 15-second sample of your own route.', 'We reply within one business day and tell you if your route is covered, and the price.')}'''
    u = 'showcase/going-to-the-sun-road/'
    out(u, body, 'showcase', '/media/showcase/flight-wide.jpg', [vld('Going-to-the-Sun Road, from the air', M6[u][1], R2 + 'flight/wide.web.mp4', '/media/showcase/flight-wide.jpg', 52, '2027-01-01'), bc(('Videos', 'showcase/'), ('Going-to-the-Sun Road', u))])

GROUPS = [('road', 'Road and coach', ('roadtrip', 'coach')), ('cycling', 'Cycling', ('cycling',)), ('sea', 'Rail, cruise and sailing', ('rail', 'cruise', 'sailing')), ('foot', 'Walking, school, private', ('walking', 'school', 'private')), ('events', 'Events', ('events',)), ('stories', 'History and family', ()), ('looks', 'Map styles', ('looks',))]
def videos():
    g = {k: a for a, _, ks in GROUPS for k in ks}
    order = ['peru', 'blueridge', '#0', 'route66', 'rail', 'dc', 'bvi', 'charity', '#1', 'grandcircle', 'pch', 'walking', 'cruise', 'loire', 'coach', 'events', 'danube', 'puglia', 'tdf', 'vermont', 'napa', 'mallorca', 'otago', 'looks']
    by = {s['key']: s for s in SHOWCASES}; assert {x for x in order if x[0] != '#'} == set(by)
    cards = vcard('/media/showcase/flight-card.jpg', 'Going-to-the-Sun Road', 'Photo flight', '0:52', '/showcase/going-to-the-sun-road/', groups='road') + ''.join(STORY[int(x[1])] if x[0] == '#' else sc_vcard(by[x], g[by[x]['kind']]) for x in order)
    reels = [('going-to-the-sun-road', 'Lake McDonald to Logan Pass', 'Glacier National Park, in 3D', 'going-to-the-sun-road_1280x720_30fps.mp4', '16:9', '0:28'), ('million-dollar-highway', 'The Million Dollar Highway', 'Ouray to Silverton', 'the-million-dollar-highway_1280x720_30fps.mp4', '16:9', '0:28'),
             ('miami-to-key-west', 'Miami to Key West', 'The Overseas Highway, vertical', 'miami-to-key-west_720x1280_30fps.mp4', '9:16', '0:25'), ('tour-du-mont-blanc', 'Tour du Mont Blanc', 'The first two days, in 3D', 'tour-du-mont-blanc-the-first-two-days_1280x720_30fps.mp4', '16:9', '0:23'),
             ('cyclades-island-hop', 'Cyclades island hop', 'Mykonos to Santorini by ferry', 'cyclades-island-hop_1280x720_30fps.mp4', '16:9', '0:23'), ('dublin-to-the-maldives', 'Dublin to the Maldives', 'A honeymoon in two flights', 'honeymoon-dublin-to-the-maldives_1280x720_30fps.mp4', '16:9', '0:16')]
    rl = ''.join(vcard(f'/media/{k}-card.jpg', t, p, d, attrs=f'data-open-video="{REEL}{f}" data-aspect="{a}" data-title="{e(t)}"') for k, t, p, f, a, d in reels)
    chips = '<button type="button" class="chip" data-filter="all" aria-pressed="true">All</button>' + ''.join(f'<button type="button" class="chip" data-filter="{k}" aria-pressed="false">{n}</button>' for k, n, _ in GROUPS)
    body = f'''  <section class="top wrap">
    <h1>Watch the videos</h1>
    <p class="lead">Every one follows a real route. Pick the kind of journey closest to yours.</p>
  </section>
  <section class="wrap" aria-labelledby="all-t"><h2 class="sr-only" id="all-t">All videos</h2>
    <div class="chips" role="group" aria-label="Show videos of">{chips}</div><p class="sr-only filter-status" role="status" aria-live="polite"></p>
    <ul class="films">{cards}</ul></section>
  <div class="band"><section class="wrap" aria-labelledby="short-t"><div class="head"><h2 class="h2" id="short-t">Short clips</h2></div><ul class="films">{rl}</ul></section></div>
{start('videos page', 'Yours next?')}'''
    items = {"@context": "https://schema.org", "@type": "ItemList", "name": "Iterra Maps videos", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": s['name'], "url": f'{BASE}/showcase/{s["slug"]}/'} for i, s in enumerate(SHOWCASES)]}
    out('showcase/', body, 'showcase', poster(SC['napa-and-sonoma-by-bike']), [items, bc(('Videos', 'showcase/'))])

# ---------------------------------------------------------------- who it's for
def who():
    more = [('Bike tours', 'napa', '/made-for/cycling-tours/', 'Climbs, options and van transfers'), ('Coach tours', 'coach', '/made-for/motorcoach-tours/', 'Every overnight stop and sight'), ('Rides and charity events', 'charity', '/made-for/cycling-events/', 'Route reveals, daily clips, sponsors'),
            ('Cruises and sailing', 'cruise', '/showcase/alaska-inside-passage/', 'Real sea routes, a card for each port'), ('Rail journeys', 'rail', '/showcase/switzerland-by-rail/', 'The line follows the tracks'), ('Walking tours', 'walking', '/showcase/camino-sarria-to-santiago/', 'The trail itself, stage by stage'),
            ('School trips', 'dc', '/showcase/washington-dc-school-trip/', 'What each day looks like, for parents'), ('Private journeys', 'peru', '/showcase/lima-to-machu-picchu-private-journey/', 'Air, road and rail in one video'), ('Road trips', 'route66', '/showcase/route-66-road-trip/', 'Two weeks in a minute and a half')]
    by = {s['key']: s for s in SHOWCASES}
    cards = ''.join(f'<li><a href="{u}"><span class="ph"><img src="{poster(by[k], "card")}" alt="" width="640" height="360" loading="lazy" decoding="async"></span><b>{e(n)}</b><span class="k">{e(p)}</span></a></li>' for n, k, u, p in more)
    body = f'''  <section class="top top-c wrap"><h1>What is your journey for?</h1></section>
  <section class="doors doors-page" aria-label="Who it’s for"><ul class="sq">{pages5.doors('h2')}</ul></section>
  <section class="sec wrap" aria-labelledby="kinds-t"><div class="head"><h2 class="h2" id="kinds-t">Or go straight to your kind of trip</h2></div><ul class="films">{cards}</ul></section>
{start('who it is for')}'''
    out('made-for/', body, 'made-for', ld=[bc(('Who it’s for', 'made-for/'))])
def audience(path, crumb, color, dark, h1, lead, vid, uses_h, uses, shows_h, shows, vids, qs, extra='', h='Where does it go?', slead='Paste a link, list the stops, or just describe it.', place='Cork, New York, Chicago, 1921', og=None, vld=None, up=None):
    by = {s['key']: s for s in SHOWCASES}
    vs = ''.join(k if k[0] == '<' else sc_vcard(by[k]) for k in vids)
    ups = f'<a class="back" href="{up[0]}">{up[1]}</a>' if up else '<a class="back" href="/made-for/">Who it’s for</a>'
    body = f'''  <section class="aud6" style="--c: var(--{color}); --t: {dark}"><div class="wrap">
    <div class="aud6-in">{ups}<h1>{e(h1)}</h1><p class="lead">{e(lead)}</p><div class="row"><a class="btn" href="#start">Send your route</a></div></div>
    <figure class="main-video">{vid}</figure></div>
  </section>
  <section class="sec wrap" aria-labelledby="uses-t"><h2 class="h2" id="uses-t">{e(uses_h)}</h2>{pts(uses, 'pts-3')}</section>
{extra}
  <div class="band"><section class="wrap" aria-labelledby="shows-t"><h2 class="h2" id="shows-t">{e(shows_h)}</h2>{pts(shows, 'pts-3')}</section></div>
  <section class="sec wrap" aria-labelledby="vids-t"><div class="head"><h2 class="h2" id="vids-t">Watch a few</h2><a href="/showcase/">See all videos</a></div><ul class="films">{vs}</ul></section>
  {PRICE}
{faq(qs)}
{start(crumb, h, slead, place)}'''
    out(path, body, 'made-for', og or '/og-image.jpg', [x for x in (vld, faq_ld([(q, a) for q, a in qs]), bc(('Who it’s for', 'made-for/'), (crumb, path))) if x])
def vld(name, desc, src, img, dur, date): return {"@context": "https://schema.org", "@type": "VideoObject", "name": name, "description": desc, "thumbnailUrl": [BASE + img], "uploadDate": date, "duration": f"PT{dur // 60}M{dur % 60}S", "contentUrl": src, "publisher": {"@type": "Organization", "name": "Iterra Maps", "url": BASE + "/"}}
def cap(t, link=None): return f'<figcaption>{e(t)}{f" <a href={chr(34)}{link}{chr(34)}>See what’s in this video</a>" if link else ""}</figcaption>'
def shape_pair(k, name, h, p):
    return f'''  <section class="sec wrap shapes" aria-labelledby="shapes-t">
    <div><h2 class="h2" id="shapes-t">{e(h)}</h2><p class="lead2">{e(p)}</p></div>
    <figure class="tall">{video(R2 + k + '/vertical.mp4', name + ', vertical version', None, 'tall', thumb=20)}<figcaption>Vertical</figcaption></figure>
    <figure class="sqr">{video(R2 + k + '/square.mp4', name + ', square version', None, 'sq', thumb=20)}<figcaption>Square</figcaption></figure>
  </section>'''
TR, EV, ST, FA = ('trips', '#04262a'), ('events', '#240801'), ('stories', '#2b1d00'), ('family', '#1c0f42')
def audiences():
    v = lambda k, name: video(R2 + k + '/wide.mp4', name, poster(next(s for s in SHOWCASES if s['key'] == k)), auto=True, main=True)
    trip_pages = [('Bike tours', 'napa', '/made-for/cycling-tours/', 'Climbs, options and van transfers'), ('Coach tours', 'coach', '/made-for/motorcoach-tours/', 'Every overnight stop and sight')]
    by = {s['key']: s for s in SHOWCASES}
    tcards = [f'<li><a href="{u}"><span class="ph"><img src="{poster(by[k], "card")}" alt="" width="640" height="360" loading="lazy" decoding="async"></span><b>{e(n)}</b><span class="k">{e(p)}</span></a></li>' for n, k, u, p in trip_pages]
    audience('made-for/tours/', 'Tours and trips', *TR, 'Show the whole trip in a minute', 'Travelers see where they go each day, how they get there and where they sleep. Tours, cruises, rail, walking and private journeys.',
      v('rail', 'Switzerland by rail, eight days on four famous trains') + cap('Eight days in Switzerland on four famous trains. The travel company is made up.', '/showcase/switzerland-by-rail/'),
      'Where it sells for you', [('Your tour page', 'The shape of the whole trip at the top of the page, before anyone reads a word.'), ('Facebook, Instagram and TikTok', 'Vertical and square versions play silently in the feed.'), ('Group and trade sales', 'One link a group leader or an agent can pass on.'),
        ('Your brochure', 'A QR code beside each itinerary opens the video on a phone.'), ('Emails before departure', 'Travelers see what lies ahead, and share it.'), ('Travel shows', 'A silent loop of every tour you run, on the stand screen.')],
      'What it can show', [('Every way to travel', 'Coach, train, ferry, flight, bike and boot, each with its own icon and line.'), ('A card for each stop', 'The nights, the hotel and the highlights, in your words.'), ('Optional days', 'An optional excursion runs beside the main route in its own color.'),
        ('Mountains in 3D', 'Real hills and passes, with the climb along the bottom if you want it.'), ('Your brand', 'Your logo, colors and font on a map style that suits the trip.'), ('As much as you want to share', 'The exact roads, a simplified line, or gentle curves from town to town.')],
      tcards + ['bvi', 'peru', 'cruise', 'dc'], [A['need'], A['time'], A['brand'], A['site'], A['private'], A['change']], extra=client(), place='https://yourcompany.com/tours/…', og=poster(by['rail']))
    audience('made-for/cycling-tours/', 'Bike tours', *TR, 'Show riders every day of the tour', 'The real roads, the climbs, the longer option and the van transfers, with a card for every overnight town.',
      v('napa', 'Napa and Sonoma by bike, five days') + cap('Five days in Napa and Sonoma. The tour company is made up.', '/showcase/napa-and-sonoma-by-bike/'),
      'Where it sells for you', [('Your tour page', 'The shape of the week at the top of the page, before the day-by-day.'), ('Instagram and Reels', 'Vertical clips of single days and big climbs.'), ('Choosing a ride level', 'The standard route and the harder option side by side.'), ('Rider emails', 'Riders know what’s coming before they pack.'), ('Morning briefings', 'Today’s ride in 15 seconds, on a phone at breakfast.'), ('Bike and travel shows', 'A silent loop of every tour you run.')],
      'Built for bike tours', [('Elevation', 'A climb profile along the bottom that fills as the rider goes.'), ('Up to three routes a day', 'Regular, longer and hardest, moving together in their own colors.'), ('Van transfers', 'In their own color, so riders see which miles they ride.'), ('Big climbs in 3D', 'The camera follows the rider up the pass.'), ('From your route files', 'GPX, Ride with GPS or Strava, or just your itinerary page.'), ('Your routes stay yours', 'Show the exact roads, a simplified line, or curves from town to town.')],
      ['loire', 'danube', 'tdf', 'puglia', 'vermont', 'mallorca'], [('Do we need GPX files?', 'No. We can work from your itinerary page and follow the real roads between your stops. If you have route files, we use those, so the line matches the route your riders get.'), ('Can you show route options?', 'Yes. Up to three routes can move together on the same day, each in its own color, with a key that says which is which.'), ('How long are the videos?', 'Usually 60 to 90 seconds for a whole tour, and 10 to 20 seconds for a clip of one day.'), A['private'], A['time'], A['change']],
      extra=client() + shape_pair('napa', 'Napa and Sonoma by bike', 'One tour, every shape', 'Widescreen for your website, vertical for Reels and Stories, square for feeds and email. One order covers them all.'), h='Which tour first?', slead='Paste a link to the tour page, or a Ride with GPS link.', place='https://yourcompany.com/tours/…', og=poster(by['napa']), up=('/made-for/tours/', 'Tours and trips'))
    audience('made-for/motorcoach-tours/', 'Coach tours', *TR, 'Show the tour the way passengers will travel it', 'Day by day on the real highways, with every overnight stop, hotel and sight along the way.',
      v('coach', 'The Canadian Rockies by coach, seven nights') + cap('Seven nights in the Canadian Rockies. The coach company is made up.', '/showcase/canadian-rockies-by-coach/'),
      'Where it sells for you', [('Your tour page', 'The whole itinerary in a minute, at the top of the page.'), ('Group leaders', 'A link they can show their club, church or school.'), ('Facebook', 'Square and vertical versions play silently in the feed.'), ('Your brochure', 'A QR code beside each itinerary opens the video.'), ('Welcome emails', 'Passengers see what lies ahead.'), ('Travel shows', 'Every tour you run, on the stand screen.')],
      'Built for coach tours', [('Overnight stops', 'The town, the hotel and the number of nights, on a card.'), ('Sights along the way', 'Viewpoints, lunch stops and attractions appear as the coach passes.'), ('Ferries and trains', 'The coach becomes a boat or a train on the crossing, by itself.'), ('Optional excursions', 'A day trip runs beside the main route, in its own color.'), ('A clip for each day', 'Short clips of single days for social media and emails.'), ('Your brand', 'Your logo and colors, and a coach icon to match.')],
      ['grandcircle', 'coach', 'route66'], [('Do we need route files?', 'No. Your itinerary page is enough. We follow the real roads between your stops.'), ('How long are the videos?', 'Usually 60 to 90 seconds for a whole tour, and 10 to 20 seconds for a clip of one day.'), ('Can you make the whole brochure?', f'Yes, all in one matching style. Twenty or more videos are {usd("$139", "€129")} each.'), A['brand'], A['time'], A['change']],
      extra=shape_pair('coach', 'The Canadian Rockies by coach', 'One tour, every shape', 'Widescreen for your website, vertical for Reels and Stories, square for Facebook and email. One order covers them all.'), h='Which tour first?', slead='Paste a link to the tour page. That’s enough to start.', place='https://yourcompany.com/tours/…', og=poster(by['coach']), up=('/made-for/tours/', 'Tours and trips'))
    days = [(1, 'Grand Haven to Pentwater'), (2, 'Pentwater to Manistee'), (3, 'Manistee to Glen Arbor')]
    daily = f'''  <section class="sec wrap" aria-labelledby="days-t"><h2 class="h2" id="days-t">A clip for each day</h2><p class="lead2">10 to 20 seconds, vertical, ready for the countdown and the email the night before. These are three days of a made-up six-day ride.</p>
    <div class="six">{''.join(f'<figure>{video(R2 + f"events/day-{n}.mp4", f"Day {n}: {t}", None, "tall", thumb=6)}<figcaption><b>Day {n}</b>{e(t)}</figcaption></figure>' for n, t in days)}</div><p class="after"><a href="/showcase/lakeshore-330/">See the route video and all six clips</a></p></section>'''
    audience('made-for/cycling-events/', 'Events', *EV, 'Reveal the route. Show off the sponsors.', 'Rides, races, rallies and festivals. One video for announcement day, a clip for each day, and your sponsors on screen from start to finish.',
      v('charity', 'A two-day charity ride in the Texas Hill Country') + cap('A two-day charity ride in Texas. The ride and its sponsors are made up.', '/showcase/texas-hill-country-charity-ride/'),
      'From announcement day to the start line', [('The route reveal', 'The whole route, town by town, on announcement day.'), ('The sign-up page', 'People see what they are signing up for.'), ('The countdown', 'A vertical clip for each day, in the weeks before.'), ('Sponsor packages', 'A place on screen is something real to sell.'), ('Participant emails', 'Tomorrow’s route, the night before.'), ('Host towns and volunteers', 'Everyone sees exactly where it passes.')],
      'Built for events', [('Sponsors on screen', 'One at a time in the corner while the route plays, then all together on the end card.'), ('Rest stops and lunch stops', 'A card for each, with its mile marker and what’s there.'), ('The climbing, mile by mile', 'An elevation profile fills along the bottom.'), ('Several routes at once', 'The 25, the 50 and the 100 moving together, each in its own color.'), ('Each day in its own color', 'With a small key in the corner.'), ('Yours to announce', 'You decide when the video goes out. We don’t publish it anywhere.')],
      ['charity', 'events', 'tdf'], [('Our route isn’t final yet. Can you start?', 'Yes. We can make the sample from last year’s route and build the real one as soon as the new route is set.'), ('Can our sponsors appear in the video?', 'Yes. Send us their logos. Each sponsor gets a few seconds in the corner while the route plays, and a place on the end card.'), ('Do you work from Ride with GPS or GPX files?', 'Yes, either. A route file for each day gives the most exact line.'),
        ('What does an event usually order?', f'One route video for the reveal, at {usd("$179", "€169")}, and a short clip for each day. A seven-day ride with seven clips comes to {usd("$662", "€652")}.'), A['time'], A['change']],
      extra=daily, h='Where’s the route?', slead='A Ride with GPS link, a GPX file or last year’s route is perfect.', place='https://ridewithgps.com/routes/…', og=poster(by['charity']))
    hv = video(HM + 'hannibal.mp4', 'Hannibal’s march on Rome, 218 BC', HM + 'hannibal.jpg', auto=True, main=True)
    audience('made-for/stories/', 'Channels and storytellers', *ST, 'Put your story on the map', 'Marches, voyages, expeditions and escapes, drawn on the real ground. For YouTube channels, documentaries, books, museums and classrooms.',
      hv + cap('Hannibal’s march on Rome, 218 BC. One of our own.'),
      'Where storytellers use it', [('YouTube videos', 'A map sequence that carries a whole chapter.'), ('Documentaries', 'Clean clips up to 4K, silent, ready for your edit.'), ('Shorts and Reels', 'The same journey in vertical.'), ('Book launches', 'The journey in your book, as a trailer.'), ('Museums and visitor centers', 'A silent loop for a screen beside the exhibit.'), ('Talks and lessons', 'One minute that explains what a slide can’t.')],
      'What it can show', [('The date and the numbers', 'Cards at each stop: the year, the army, the ship, what happened there.'), ('A map from the right age', 'Parchment, engraved atlas, satellite relief or plain modern.'), ('Real terrain', 'The pass they crossed and the coast they followed, in 3D.'), ('More than one journey', 'Two armies or two ships moving at once, in their own colors.'), ('Timed to your script', 'Tell us how long each part needs to be and we match it.'), ('Vehicles that fit', 'Ships, horses, trains, cars and planes.')],
      [vcard(HM + 'hannibal-card.jpg', 'Hannibal’s march on Rome', 'History', '1:37', attrs=pages5.opens('hannibal', 'Hannibal’s march on Rome')), 'route66', 'peru'],
      [('What do you need from us?', 'The places in order, with any dates and facts you want on screen. A script or a rough outline is perfect.'), ('Can you match my channel’s look?', 'Yes. The map style, colors and font can all match your channel, and we save them, so a whole series looks the same.'), ('Can I use it in videos I earn money from?', 'Yes. Use it in your own videos, on any channel, for as long as you like. The small map credit stays in the corner.'), ('How exact are old routes?', 'Where the route is known, we follow it. Where historians disagree, tell us which version you use and we draw that one.'), ('Is there sound?', 'No. The clips are silent, so they drop straight into your edit.'), A['time']],
      h='What’s the journey?', slead='List the places, paste a link, or tell us the story in a few lines.', place='Hannibal: New Carthage, the Ebro, the Rhône, over the Alps, the Trebia', og=HM + 'hannibal.jpg',
      vld=vld('Hannibal’s march on Rome', 'An animated map of Hannibal’s march from New Carthage over the Alps to Italy.', BASE + HM + 'hannibal.mp4', HM + 'hannibal.jpg', 97, '2026-12-27'))
    wv = video(HM + 'walsh.mp4', 'The Walsh family, 1847 to 1936, a made-up family', HM + 'walsh.jpg', auto=True, main=True)
    audience('made-for/family-history/', 'Families', *FA, 'Your family’s journey, on the map', 'The crossing your great-grandparents made. The road to your wedding. The trip you talk about for years. With your names, dates and photos.',
      wv + cap('The Walsh family, 1847 to 1936. They are made up for this example.'),
      'A gift people watch again', [('Family history', 'Where they came from, where they went and when, generation by generation.'), ('A reunion or a big birthday', 'Everyone watching the same story on one screen.'), ('Weddings', 'How two people got to the same place.'), ('Honeymoons and big trips', 'The whole journey, long after the photos are put away.'), ('A cycle or a hike', 'Your own GPX track, with the climbs in 3D.'), ('A move', 'The road from the old home to the new one.')],
      'What it can show', [('Names and dates', 'A card at each place, in your own words.'), ('Your photos', 'One on each card, from an old portrait to a phone picture.'), ('Ships, trains and planes', 'Each part of the journey with its own way to travel.'), ('Several generations', 'One chapter after another, then the whole story together.'), ('A look that suits it', 'Old paper, soft color or a bright modern map.'), ('Yours to keep', 'Ordinary video files, for a phone, a TV or a USB stick.')],
      [vcard(HM + 'walsh-card.jpg', 'The Walsh family, 1847 to 1936', 'Family history', '1:34', attrs=pages5.opens('walsh', 'The Walsh family, 1847 to 1936 (a made-up family)')), 'peru', 'route66'],
      [('What do you need from me?', 'The places in order, and the names and dates you know. A few lines in an email are enough to start. Photos are welcome.'), ('I don’t know the exact route. Is that all right?', 'Yes. Give us the places and rough years, and we draw the roads, railways and sailing routes between them.'), ('Can it be ready for a date?', 'Tell us the date when you write. A first version is usually ready within 5 business days.'), ('Will anyone else see it?', 'Only the people you show it to. We never publish your video without your permission.'), ('Is there music?', 'The video is silent, so you can play any music you love with it.'), ('Can I order it as a gift?', 'Yes. We send you the files, and you choose the moment.')],
      h='Where did it begin?', slead='List the places and the years you know. We’ll take it from there.', place='Cork 1847, Liverpool, New York, then Chicago in 1921', og=HM + 'walsh.jpg',
      vld=vld('The Walsh family, 1847 to 1936', 'An animated map of a made-up family’s journeys over three generations.', BASE + HM + 'walsh.mp4', HM + 'walsh.jpg', 94, '2026-12-27'))

# ---------------------------------------------------------------- pricing, how it works, sample
def pricing():
    qs = [A[k] for k in ('get', 'clip', 'sample', 'change', 'mark', 'own', 'time')]
    row = lambda t, p, d='': f'<div><dt>{t}{f"<span>{d}</span>" if d else ""}</dt><dd>{p}</dd></div>'
    body = f'''  <section class="top wrap">
    <div class="head"><h1>One price per video</h1>{CUR}</div>
    <div class="prices">
      <div><strong>{usd('$179', '€169')}</strong><span class="d">One video, up to 90 seconds and 12 stops.</span></div>
      <div><strong>{usd('$159', '€149')}</strong><span class="d">Each, for five or more.</span></div>
      <div><strong>{usd('$139', '€129')}</strong><span class="d">Each, for twenty or more.</span></div>
      <div><strong>{usd('$79', '€79')}</strong><span class="d">A short clip of one day or leg, up to 20 seconds.</span></div>
    </div>
    <div class="row"><a class="btn" href="#start">Send your route</a></div>
  </section>
  <div class="band"><section class="wrap" aria-labelledby="incl-t"><h2 class="h2" id="incl-t">Every video includes</h2>{pts([('Your real route', 'On the actual roads, trails, tracks and sea lanes.'), ('Three shapes', 'Widescreen, vertical and square, up to 4K.'), ('Your look', 'Your logo, colors and font, saved for next time.'), ('A card for each stop', 'Nights, distances, dates or highlights, in your words.'), ('One round of changes', 'Timing, labels, colors or the camera.'), ('A first version in 5 business days', 'For up to five videos. Bigger orders on an agreed schedule.')], 'pts-3')}</section></div>
  <section class="sec wrap two" aria-labelledby="ex-t"><h2 class="h2" id="ex-t">If you need more</h2>
    <dl class="table">{row('Clips, five or more', usd('$69', '€69') + ' each')}{row('Clips, twenty or more', usd('$59', '€59') + ' each')}{row('More than 12 stops', '+' + usd('$19', '€19') + ' a stop')}{row('Longer than 90 seconds', '+' + usd('$69', '€69') + ' a minute')}{row('No Iterra Maps mark', '+' + usd('$29', '€29') + ' a video')}{row('A photo flight', 'Ask for a quote', 'Your route over real aerial photos, where sharp photos exist.')}{row('The route changes after delivery', 'Half price', 'We remake the video from your saved style.')}</dl></section>
  <section class="sec wrap" aria-labelledby="sum-t"><h2 class="h2" id="sum-t">Two examples</h2>
    <div class="sums"><div><h3>A week-long ride</h3><p>One route video for the reveal, and a clip for each of seven days.</p><strong>{usd('$662', '€652')}</strong></div><div><h3>Five tours</h3><p>Five route videos in one matching style, each in every shape.</p><strong>{usd('$795', '€745')}</strong></div></div></section>
  <div class="band" id="ordering"><section class="wrap" aria-labelledby="order-t"><h2 class="h2" id="order-t">How ordering works</h2>
    <ol class="steps6"><li><h3>Free sample</h3><p>Send a route. We make 15 seconds of it in your colors.</p></li><li><h3>Half to start</h3><p>We confirm the price by email, and you pay half by card.</p></li><li><h3>First version</h3><p>Within 5 business days, with one round of changes.</p></li><li><h3>Half on delivery</h3><p>Then the full-quality files are yours.</p></li></ol></section></div>
{faq(qs, 'Quick answers')}
{start('pricing')}'''
    out('pricing/', body, 'pricing', ld=[faq_ld(qs), bc(('Pricing', 'pricing/'))])
def how():
    qs = [A[k] for k in ('need', 'time', 'site', 'private', 'change', 'sound')]
    body = f'''  <section class="top wrap"><h1>Send a route. Get a video.</h1>
    <ol class="steps6"><li><h2>Send your route</h2><p>A link, a GPX file, a list of places or a few lines. Add your logo if you have one.</p></li><li><h2>We build it</h2><p>On the real roads, trails, tracks and sea lanes. A first version within 5 business days.</p></li><li><h2>Tell us what to change</h2><p>Timing, labels, colors or the camera. One round is included.</p></li><li><h2>Get your files</h2><p>Widescreen, vertical and square, up to 4K, ready to post anywhere.</p></li></ol>
    <div class="row"><a class="btn" href="#start">Send your route</a></div></section>
  <section class="sec wrap" aria-labelledby="pair-t"><h2 class="h2" id="pair-t">You send this. They see that.</h2>{pages5.WAY_A()}</section>
  <div class="band"><section class="wrap" aria-labelledby="det-t"><h2 class="h2" id="det-t">You choose how much of the route to show</h2><p class="lead2">The distances stay true whichever you pick.</p>{pts([('The exact roads', 'Turn by turn, so people see exactly where they will go.'), ('A simplified line', 'The right roads in outline, without every turn.'), ('Town to town', 'A gentle curve between stops, so your routing stays yours.')], 'pts-3')}</section></div>
  <section class="sec wrap" aria-labelledby="use-t"><h2 class="h2" id="use-t">One video, used everywhere</h2>{pts([('Widescreen', 'Your website, YouTube, trade shows and TV.'), ('Vertical', 'Reels, Stories, TikTok and Shorts.'), ('Square', 'Feed posts, ads and email.')], 'pts-3')}</section>
{faq(qs)}
{start('how it works')}'''
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": "How an animated route map video is made", "step": [{"@type": "HowToStep", "name": a, "text": b} for a, b in [('Send your route', 'A link, a GPX file, a list of places or a few lines describing it.'), ('We build it', 'A first version within 5 business days, on the real roads and trails.'), ('Tell us what to change', 'One round of changes is included.'), ('Get your files', 'Widescreen, vertical and square, up to 4K.')]]}
    out('how-it-works/', body, 'how', ld=[howto, faq_ld(qs), bc(('How it works', 'how-it-works/'))])
def sample():
    more = '<label for="r-more"><span>Anything else? <small>Optional: your logo’s colors, places to point out, the date you need it</small></span><textarea id="r-more" name="notes" rows="3"></textarea></label>'
    body = f'''  <section class="start start-top" id="start" aria-labelledby="start-t"><div class="wrap">
      <div><h1 id="start-t">Get a free sample of your route</h1>
        <ol class="next6"><li>You send a route. A link, the stops, or a few words.</li><li>We reply within one business day.</li><li>You get a 15-second video of part of it, in your colors, usually within 2 to 3 business days.</li></ol></div>
      {form6('sample page', more=more)}
    </div></section>
  <section class="sec wrap" aria-labelledby="vids-t"><div class="head"><h2 class="h2" id="vids-t">Watch a few</h2><a href="/showcase/">See all videos</a></div><ul class="films">{''.join(sc_vcard(SC[x]) for x in ('blue-ridge-parkway-drive', 'switzerland-by-rail', 'loire-chateaux-by-bike'))}</ul></section>
  <div class="gap"></div>'''
    out('sample.html', body, '', ld=[bc(('Free sample', 'sample.html'))])
def about():
    body = f'''  <section class="top wrap"><h1>Maps that move, made in Dublin</h1>
    <p class="lead">Iterra Maps is run by Patrick Casey, in Dublin, Ireland. We turn journeys into short map videos.</p></section>
  <section class="sec wrap" aria-labelledby="why-t"><h2 class="h2" id="why-t">What we care about</h2>{pts([('The real route', 'We trace every road, trail, railway and sea lane, and check each stop against what you sent us.'), ('Our own software', 'Every video is made on mapping software we built ourselves, so we can shape it around your journey.'), ('Any kind of journey', 'A week in Tuscany, a charity ride, a march across the Alps or a family’s crossing to America.')], 'pts-3')}
    <div class="row"><a class="btn" href="/showcase/">Watch the videos</a><a class="btn btn-line" href="mailto:hello@iterramaps.com">hello@iterramaps.com</a></div></section>
{start('about')}'''
    ab = {"@context": "https://schema.org", "@type": "AboutPage", "name": "About Iterra Maps", "url": BASE + "/about/", "mainEntity": {"@type": "ProfessionalService", "name": "Iterra Maps", "url": BASE + "/", "email": "hello@iterramaps.com", "founder": {"@type": "Person", "name": "Patrick Casey"}, "address": {"@type": "PostalAddress", "addressLocality": "Dublin", "addressCountry": "IE"}}}
    out('about/', body, '', ld=[ab, bc(('About', 'about/'))])
def plain():
    """Terms and privacy keep their wording; only the page around them is new."""
    keep = {}
    real, pages.page, pages2.page = pages.page, (lambda p, t, d, b, **k: keep.update({p: b})), (lambda p, t, d, b, **k: keep.update({p: b}))
    pages.terms(); pages2.carry_privacy(); pages.page, pages2.page = real, real
    t = re.sub(r'<nav class="crumbs".*?</nav>', '', keep['terms/'], flags=re.S)
    old = 'You can use the videos in your own marketing, on any channel, for as long as you like'; assert old in t
    t = t.replace('Last updated: November 30, 2026', 'Last updated: January 1, 2027')
    t = t.replace(old, 'You can use the videos in your own marketing, your own videos and productions, and at home with your family, on any channel, for as long as you like')
    out('terms/', f'<div class="wrap prose6">{t}</div>', ld=[bc(('Terms', 'terms/'))], cta='/sample.html')
    out('privacy.html', f'<div class="wrap prose6">{keep["privacy.html"]}</div>', cta='/sample.html')
    out('thanks.html', '''  <section class="top wrap"><h1>Thank you. We have your route.</h1><p class="lead">We reply within one business day. If you have a GPX file or a logo, email it to <a href="mailto:hello@iterramaps.com">hello@iterramaps.com</a>.</p><div class="row"><a class="btn" href="/showcase/">Watch the videos</a><a class="btn btn-line" href="/">Go to the home page</a></div></section><div class="gap"></div>''', index=False, cta='')
    out('404.html', '''  <section class="top wrap"><h1>This page isn’t on the map</h1><p class="lead">The link may be old. These will get you back on the road.</p><div class="row"><a class="btn" href="/showcase/">Watch the videos</a><a class="btn btn-line" href="/">Go to the home page</a></div></section><div class="gap"></div>''', index=False, cta='/sample.html')
def build(dates):
    pages5.home(); collect(dates)
    for s in SHOWCASES: looks() if s['key'] == 'looks' else example(s['slug'])
    flight_page(); videos(); who(); audiences(); pricing(); how(); sample(); about(); plain(); flush()
