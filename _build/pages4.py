"""Showcase batch 3 (Nov 2026): road trips, a coach loop, a private journey, a charter and a school trip. All brands made up."""
from core import *
from pages2 import showcase_page
from pages3 import SEND_TOUR, SHAPES

SEND_PRIVATE = ['The itinerary or proposal you send the client, day by day', 'How each leg is traveled: flight, private car, train, boat', 'Your logo, and your brand colors if you have them']
SEND_SAIL = ['The anchorages or marinas for each night, or a sample itinerary', 'Where the boat is picked up and returned', 'Your logo, and your brand colors if you have them']
SEND_SCHOOL = ['The day-by-day plan you send to teachers and parents', 'The sights and museums you want named', 'Your logo, and your brand colors if you have them']

def batch3_showcases(dates):
    d = lambda k: dates.get(k, '2026-11-21')
    showcase_page('route-66-road-trip', 'Route 66',
      'Route 66 road trip map, Chicago to Santa Monica: animated route video · Iterra Maps',
      'An animated route map of a two-week Route 66 road trip from Chicago to Santa Monica, through St. Louis, Tulsa, Amarillo, Albuquerque and Flagstaff, with Cadillac Ranch and the MidPoint Café on the way.',
      'Showcase · Road trip', 'Route 66, Chicago to Santa Monica',
      "Two weeks on the Mother Road, from the Begin sign in Chicago to the End of the Trail on Santa Monica Pier, by way of St. Louis, Tulsa, Cadillac Ranch, Albuquerque and Flagstaff. Watch it first, then see what went into it.",
      'Widescreen 16:9, 1 minute 33 seconds. Neon Mile Road Trips is a made-up brand for this example.',
      "What's packed into this video", [
        ('route', 'Eight states in 90 seconds', 'Illinois to California at a pace you can follow, with the mileage counting up as you go.'),
        ('page', 'A card for each overnight', 'St. Louis, Tulsa, Albuquerque and Flagstaff each get a card with the highlight of the day.'),
        ('camera', 'The roadside stops', 'Cadillac Ranch and the MidPoint Café get their own cards between overnights.'),
        ('palette', 'The Old West look', 'Warm paper tones and a frontier typeface, made for the American road.')],
      SHAPES, SEND_TOUR, d('route66'))
    showcase_page('blue-ridge-parkway-drive', 'The Blue Ridge Parkway',
      'Blue Ridge Parkway route map, Shenandoah to the Smokies: animated video · Iterra Maps',
      'An animated route map of a four-day drive down the Blue Ridge Parkway from Rockfish Gap to Cherokee, with Peaks of Otter, Mabry Mill, the Linn Cove Viaduct, Mount Mitchell and Richland Balsam.',
      'Showcase · Scenic drive', 'The Blue Ridge Parkway, Shenandoah to the Smokies',
      'Four days and 469 miles along the crest of the Blue Ridge, from Milepost 0 at Rockfish Gap to the edge of the Great Smoky Mountains at Cherokee, with nights in Roanoke, Blowing Rock and Asheville. Watch it first, then see what went into it.',
      'Widescreen 16:9, 1 minute 28 seconds. Ridgeline Scenic Drives is a made-up brand for this example.',
      "What's packed into this video", [
        ('mountain', 'The ridges in 3D', 'The camera tilts over the mountains, so the parkway reads as the ridge-top road it is.'),
        ('route', 'Kept on the parkway', 'The line follows the parkway itself, not the faster highways in the valleys below.'),
        ('page', 'The famous stops', 'Mabry Mill, the Linn Cove Viaduct, Mount Mitchell and the highest point on the parkway each get a card.'),
        ('palette', 'Forest greens', 'The Relief Model look, recolored in the greens of the Appalachian forest.')],
      SHAPES, SEND_TOUR, d('blueridge'))
    showcase_page('pacific-coast-highway-road-trip', 'The Pacific Coast Highway',
      'Pacific Coast Highway road trip map, San Francisco to LA: animated video · Iterra Maps',
      'An animated route map of a five-day Pacific Coast Highway road trip from the Golden Gate Bridge to Santa Monica, through Monterey, Big Sur, Morro Bay and Santa Barbara.',
      'Showcase · Road trip', 'The Pacific Coast Highway, San Francisco to Santa Monica',
      'Five days down Highway 1 from the Golden Gate Bridge to Santa Monica Pier, with Bixby Creek Bridge, McWay Falls and the elephant seals at Piedras Blancas on the way. Watch it first, then see what went into it.',
      'Widescreen 16:9, 1 minute 23 seconds. Golden Coast Road Trips is a made-up brand for this example.',
      "What's packed into this video", [
        ('route', 'Highway 1 all the way', 'The line hugs the coast road, including Big Sur and the Malibu shore, not the faster inland freeway.'),
        ('page', 'A card for each night', 'Monterey, Big Sur, Morro Bay and Santa Barbara each get a card.'),
        ('camera', 'The viewpoints', 'Bixby Creek Bridge, McWay Falls and Piedras Blancas get their own cards.'),
        ('palette', 'The Coastal Modern look', 'A bright, clean map with a deep blue Pacific.')],
      SHAPES, SEND_TOUR, d('pch'))
    showcase_page('grand-circle-national-parks-by-coach', 'The Grand Circle by coach',
      'Grand Circle national parks tour by coach: animated route map · Iterra Maps',
      'An animated route map of a nine-day coach tour of the Grand Circle from Las Vegas: Zion, Bryce Canyon, Capitol Reef, Arches and Canyonlands from Moab, Monument Valley, Horseshoe Bend and the Grand Canyon.',
      'Showcase · Coach tour', 'The Grand Circle: nine days of national parks by coach',
      'A loop from Las Vegas through Zion, Bryce Canyon and Capitol Reef to Moab, then Monument Valley, Horseshoe Bend and the South Rim of the Grand Canyon before heading back. Watch it first, then see what went into it.',
      'Widescreen 16:9, 1 minute 28 seconds. Canyon Country Coachways is a made-up brand for this example.',
      "What's packed into this video", [
        ('van', 'A coach on the real highways', 'The coach icon drives the roads a tour bus would take, park to park.'),
        ('page', 'A card for every overnight', 'Each night gets a card, including two nights in Moab for Arches and Canyonlands.'),
        ('route', 'A loop that ends where it began', 'Las Vegas to Las Vegas, so passengers see the whole circle at once.'),
        ('palette', 'The Poster Pop look', 'Bold color and big type, in the spirit of national park posters.')],
      SHAPES, SEND_TOUR, d('grandcircle'))
    showcase_page('lima-to-machu-picchu-private-journey', 'Lima to Machu Picchu',
      'Lima to Machu Picchu private journey: animated route map by air, road and rail · Iterra Maps',
      'An animated route map of a six-day private journey in Peru: a flight from Lima to Cusco, a drive through the Sacred Valley by Pisac and Urubamba, the train from Ollantaytambo and the bus up to Machu Picchu.',
      'Showcase · Private journey', 'Lima to Machu Picchu by air, road and rail',
      'A private journey for a luxury client: the flight up to Cusco, two nights in the city, a drive through the Sacred Valley, the train along the river from Ollantaytambo, and Machu Picchu at first light. Watch it first, then see what went into it.',
      'Widescreen 16:9, 1 minute 13 seconds. Andean Thread Journeys is a made-up brand for this example.',
      'What a private journey video can show', [
        ('branch', 'Every way of traveling', 'A flight, private cars, the train and the bus, each with its own icon, in one smooth video.'),
        ('page', 'The nights and the highlights', 'Cards for Cusco, the Sacred Valley, the train and the arrival at Machu Picchu.'),
        ('mail', 'Made to send to a client', 'A link to the video sits well in a proposal or a confirmation email.'),
        ('palette', 'The Noir & Gold look', 'A dark, quiet map with gold lines, for a high-end client.')],
      SHAPES, SEND_PRIVATE, d('peru'))
    showcase_page('british-virgin-islands-sailing-week', 'A BVI sailing week',
      'British Virgin Islands sailing itinerary: animated charter route map · Iterra Maps',
      'An animated route map of a seven-night yacht charter in the British Virgin Islands from Nanny Cay, Tortola: Norman Island, Cooper Island, The Baths, North Sound, Anegada, Jost Van Dyke and Cane Garden Bay.',
      'Showcase · Yacht charter', 'A week in the British Virgin Islands, a new anchorage each night',
      'Seven nights from Nanny Cay on Tortola: Norman Island, Cooper Island, The Baths on Virgin Gorda, North Sound, Anegada, Jost Van Dyke and Cane Garden Bay, then back to the marina. Watch it first, then see what went into it.',
      'Widescreen 16:9, 1 minute 18 seconds. Trade Wind Charters is a made-up brand for this example.',
      "What's packed into this video", [
        ('route', 'Sea routes round the islands', 'The boat sails open water between the islands, never across the land.'),
        ('page', 'A card for each anchorage', 'Every night gets a card, with what to do there in the morning.'),
        ('camera', 'The stops by day', 'The Baths gets its own card as the boat passes on the way to North Sound.'),
        ('palette', 'The Coast & Angling look', 'Turquoise water and clear type, made for life on the water.')],
      SHAPES, SEND_SAIL, d('bvi'))
    showcase_page('washington-dc-school-trip', 'A Washington DC school trip',
      'Washington DC school trip itinerary: animated route map for student travel · Iterra Maps',
      'An animated route map of a four-day Washington DC school trip: the US Capitol, the Air and Space Museum, the National Archives, the National Mall, Arlington National Cemetery and Mount Vernon, on foot and by coach.',
      'Showcase · School trip', 'Four days in Washington DC: a school trip',
      "Four days in the capital: the US Capitol, the Wright Flyer and Apollo 11 at the Air and Space Museum, the Declaration of Independence at the National Archives, the Mall at dusk, the Changing of the Guard at Arlington and George Washington's Mount Vernon. Watch it first, then see what went into it.",
      'Widescreen 16:9, 1 minute 18 seconds. Capitol Classroom Tours is a made-up brand for this example.',
      'What a school trip video can show', [
        ('users', 'Made for teachers and parents', 'One link shows the whole trip, day by day, before anyone signs a form.'),
        ('route', 'On foot and by coach', 'Walking legs on the Mall and coach legs out to Arlington and Mount Vernon, each with its own icon.'),
        ('page', 'A card for each visit', 'The Capitol, the museums, the memorials and Mount Vernon each get a card.'),
        ('lock', 'No pickup points shown', 'The video shows the sights, never where students are collected.')],
      SHAPES, SEND_SCHOOL, d('dc'))
