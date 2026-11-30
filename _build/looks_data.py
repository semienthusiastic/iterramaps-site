FAMS = [
 ('bright', 'Bright', 'Loud, happy and made for phones', [
   ('poster', 'Poster Pop', 'Bright travel-poster colors, bold capitals and hard shadows.', 'Sunny coasts, city breaks and social media'),
   ('kids', 'Field Trip', 'Cheerful primary colors, a fat route line and chunky rounded type.', 'School trips and family tours'),
   ('angling', 'Coast and Angling', 'Turquoise shallows, sandy keys, a coral route and sporty type.', 'Islands, beaches and fishing trips')]),
 ('pastel', 'Pastel', 'Soft, light and friendly', [
   ('sorbet', 'Sorbet', 'Blush land, mint water, lilac roads and a coral route.', 'Family trips, food tours and anything light-hearted'),
   ('seaglass', 'Sea Glass', 'Sand, soft aqua and sage, with a teal route.', 'Beach towns, islands and gentle trips'),
   ('wine', 'Wine Country', 'Soft cream and vine greens, elegant serif names and a burgundy line, with outlined cards.', 'Wine, food and slow travel')]),
 ('natural', 'Natural', 'The land itself, hills and all', [
   ('relief', 'Relief Model', 'A lit model of the land seen at a tilt: shaded hills, names lying on the ground, a soft lens blur and a few clouds.', 'Mountains, national parks and big landscapes'),
   ('alpine', 'Alpine', 'A Swiss-style topographic map: strong relief, a red route and crisp type.', 'Mountains, hiking and ski trips'),
   ('safari', 'Safari', 'Ochre savanna, acacia greens and field-journal type.', 'Wildlife, desert and adventure trips')]),
 ('oldworld', 'Old world', 'Paper, ink and history', [
   ('vintage', 'Vintage Atlas', 'Sepia paper, hand-tinted borders, copperplate lettering and a red-ink route.', 'Heritage, history and literary tours'),
   ('oldwest', 'Old West', 'A sun-baked paper map, saloon lettering and leather-brown cards.', 'Desert parks, ranches and road trips'),
   ('rail', 'Rail Journey', 'A cream timetable map, a racing-green route and departure-board cards.', 'Scenic railways and grand journeys')]),
 ('dark', 'Dark', 'Dramatic, after dark and premium', [
   ('midnight', 'Midnight Neon', 'A near-black map with neon roads and a glowing route.', 'Night tours, festivals and social media'),
   ('luxury', 'Noir and Gold', 'A near-black map, a fine gold route and engraved capitals.', 'Luxury and private tours'),
   ('blueprint', 'Blueprint', 'White linework on deep blue paper, with condensed capitals.', 'Rail, engineering heritage and bold brands'),
   ('festive', 'Festive Markets', 'A winter-night map, golden streets and a Christmas-red route.', 'Christmas markets and winter breaks')]),
 ('white', 'Almost white', 'Quiet, clean and minimal', [
   ('paper', 'Paper White', 'Almost nothing but white: faint gray roads and a single black route.', 'Minimal brands and premium print'),
   ('coastal', 'Coastal Modern', 'A clean white map, deep-blue water and crisp modern type.', 'Coast roads and premium self-drive'),
   ('inkwash', 'Ink Wash', 'Rice-paper map, ink-wash hills and a black ink route.', 'Japan, gardens and quiet trips'),
   ('polar', 'Polar Expedition', 'Ice-white land, a deep navy sea and an expedition-orange route.', 'Polar cruises and winter adventures')]),
]
KEYS = [k for _, _, _, L in FAMS for k, *_ in L]
