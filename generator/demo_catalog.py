"""Invented catalog for Play Store screenshots: every channel, title, person and logo here is made up.

Nothing in this file may name a real broadcaster, film, series, studio or league: store screenshots of a TV
player must not show third-party content (Google Play's impersonation and intellectual-property policies).
"""

LIVE_CATEGORIES = [
    ("1", "News"), ("2", "Sports"), ("3", "Movies"), ("4", "Kids"),
    ("5", "Documentary"), ("6", "Music"), ("7", "Lifestyle"),
]

# (id, name, category id, two colours for the generated logo)
CHANNELS = [
    ("101", "Northwind News", "1", "#0f4c81", "#3fa9f5"),
    ("102", "Harbor 24", "1", "#7a1f2b", "#e0525f"),
    ("103", "Meridian World", "1", "#1d3b2a", "#4fbf7f"),
    ("104", "Civic Daily", "1", "#3a2f6b", "#8f7ae6"),
    ("105", "Lantern Business", "1", "#5c3b00", "#f2a93b"),
    ("201", "Pulse Sports 1", "2", "#0b5d5d", "#2ee6c9"),
    ("202", "Pulse Sports 2", "2", "#0b3d5d", "#2eb4e6"),
    ("203", "Summit Arena", "2", "#5d0b2f", "#e62e7a"),
    ("204", "Tideline Racing", "2", "#202a44", "#f25c3b"),
    ("205", "Courtside", "2", "#3d2b0b", "#e6b42e"),
    ("301", "Cinema Lumen", "3", "#2b1a3d", "#c08af2"),
    ("302", "Reelhouse", "3", "#3d1a1a", "#f28a8a"),
    ("303", "Starlight Classics", "3", "#1a2b3d", "#8ac0f2"),
    ("304", "Midnight Screen", "3", "#111827", "#6b7cff"),
    ("401", "Tiny Planet", "4", "#0b5d2a", "#8fe62e"),
    ("402", "Paper Kite Kids", "4", "#5d3a0b", "#ffd166"),
    ("403", "Owl & Acorn", "4", "#3d2a1a", "#d9a066"),
    ("501", "Wild Atlas", "5", "#1f3d1a", "#7fd96a"),
    ("502", "Deep Blue Channel", "5", "#0a2540", "#2fa4ff"),
    ("503", "Orbit Science", "5", "#1a1a3d", "#9aa5ff"),
    ("504", "Timeline History", "5", "#3d301a", "#d9b56a"),
    ("601", "Echo Music", "6", "#3d0b3a", "#ff5ccf"),
    ("602", "Vinyl Lounge", "6", "#2a1a0b", "#e08a4a"),
    ("603", "Neon Beats", "6", "#0b0b2a", "#4af2ff"),
    ("701", "Open Kitchen", "7", "#5d1f0b", "#ff8a4a"),
    ("702", "Wanderlust Travel", "7", "#0b3d4a", "#4ad9e0"),
    ("703", "Home & Grain", "7", "#3a3a1a", "#c9c96a"),
]

# Programme titles and one-line descriptions by live category.
PROGRAMMES = {
    "1": [("Morning Briefing", "The day's main stories, weather and a look at the markets."),
          ("World at Noon", "Correspondents report from four continents."),
          ("The Evening Desk", "In-depth reporting and interviews on today's news."),
          ("Weather Watch", "Regional forecasts and the week ahead."),
          ("Market Close", "How the trading day ended and what it means."),
          ("Late Edition", "The night's headlines and tomorrow's front pages.")],
    "2": [("Matchday Live", "Live coverage of the regional league fixture."),
          ("Highlights Hour", "Every goal, save and big moment from the weekend."),
          ("Training Ground", "Inside the routines of elite athletes."),
          ("Grand Prix Preview", "Track guide, strategy and the grid ahead of the race."),
          ("Final Whistle", "Post-match analysis with the studio panel."),
          ("Morning Run", "Fitness news and the best of amateur sport.")],
    "3": [("Saturday Feature", "A double bill of classic adventure films."),
          ("Director's Cut", "Filmmakers talk through their favourite scenes."),
          ("Late Night Thriller", "A tense mystery set on a remote island."),
          ("Matinee", "Feel-good family favourites."),
          ("Short Film Showcase", "New voices from independent festivals.")],
    "4": [("Sunny Street", "Puppets learn to share at the community garden."),
          ("Rocket Pals", "Two friends build a rocket out of cardboard boxes."),
          ("Story Time", "Gentle bedtime tales read aloud."),
          ("Draw Along", "Step-by-step drawing for young artists."),
          ("Animal Alphabet", "A to Z of the animal kingdom.")],
    "5": [("Ocean Giants", "Following the migration of the great whales."),
          ("Life on the Ice", "A year with the animals of the polar north."),
          ("How Stars Are Born", "Inside the nurseries of the galaxy."),
          ("Lost Cities", "Archaeologists uncover a forgotten trading port."),
          ("The Living Forest", "One tree, one hundred species, four seasons.")],
    "6": [("Top 20 Countdown", "This week's most played tracks."),
          ("Unplugged Sessions", "Acoustic performances recorded live."),
          ("Jazz After Dark", "Late-night sounds from the lounge."),
          ("Studio Stories", "How a hit record was made."),
          ("Morning Mix", "Upbeat tracks to start the day.")],
    "7": [("Kitchen Basics", "Simple, honest food in under thirty minutes."),
          ("Weekend Away", "Three days in a coastal town on a small budget."),
          ("Garden Hours", "Planting for colour through the autumn."),
          ("Fix It Friday", "Repairing, not replacing, around the home."),
          ("Market Trail", "Cooking with what's fresh at the local market.")],
}

VOD_CATEGORIES = [("11", "Drama"), ("12", "Sci-Fi"), ("13", "Adventure"), ("14", "Comedy"), ("15", "Thriller"), ("16", "Family")]

# (id, title, category, year, rating out of 10, plot, two poster colours, motif)
MOVIES = [
    ("9001", "The Quiet Orbit", "12", 2025, 7.8, "A lone engineer aboard a silent space station hears a signal that should not exist.", "#0b1026", "#3a6df0", "planet"),
    ("9002", "Salt and Ember", "11", 2024, 7.2, "Two estranged sisters return to the seaside salt works their grandmother left behind.", "#2a0f0b", "#f07a3a", "sun"),
    ("9003", "Northern Lights Hotel", "14", 2025, 6.9, "A failing hotel at the edge of the world books its strangest guests yet.", "#06231f", "#3af0b4", "aurora"),
    ("9004", "Paper Boats", "16", 2023, 7.5, "A summer of river races turns three rivals into friends.", "#0b2a3d", "#8fd3ff", "waves"),
    ("9005", "The Last Lighthouse Keeper", "11", 2024, 8.1, "When the light is automated, its keeper refuses to leave.", "#101a2b", "#ffd166", "beam"),
    ("9006", "Glass Harbor", "15", 2025, 7.0, "A detective follows a trail of shattered windows across a port city.", "#0d1b2a", "#7fb2ff", "grid"),
    ("9007", "The Midnight Cartographer", "13", 2023, 7.6, "A mapmaker charts an island that appears only after dark.", "#120b26", "#b48cff", "moon"),
    ("9008", "Ember Valley", "13", 2024, 6.8, "Firefighters race to save a valley town before the wind turns.", "#2b0b0b", "#ff6a3a", "mountains"),
    ("9009", "Signal Over Ashby", "12", 2025, 7.3, "A small-town radio host intercepts a broadcast from tomorrow.", "#0b2a1a", "#5cf07a", "rings"),
    ("9010", "The Clockmaker's Daughter", "11", 2022, 7.9, "An apprentice inherits a workshop full of clocks that run backwards.", "#2a1f0b", "#e0b04a", "rings"),
    ("9011", "Velvet Static", "15", 2024, 6.7, "A late-night DJ becomes the only witness to a crime on air.", "#26061a", "#ff4ab4", "grid"),
    ("9012", "Copper Sky", "13", 2023, 7.1, "Balloonists attempt the first crossing of the red desert.", "#2a1606", "#ff9a4a", "sun"),
    ("9013", "Hollow Pines", "15", 2025, 6.5, "A forest ranger finds the same footprints every morning.", "#0b1a0b", "#6ad96a", "mountains"),
    ("9014", "Afterglow Avenue", "14", 2024, 7.0, "Neighbours on one street plan the block party of the century.", "#2a0b26", "#ff8ad9", "sun"),
    ("9015", "The Long Tide", "11", 2023, 7.7, "A fishing family weathers the hardest season in a generation.", "#061a2a", "#4ab4ff", "waves"),
    ("9016", "Small Hours", "11", 2025, 7.4, "Three night-shift workers cross paths in an all-night diner.", "#14142a", "#8a8aff", "moon"),
    ("9017", "Kite Season", "16", 2024, 7.2, "A grandfather and granddaughter build the kite he never finished.", "#0b2a26", "#4af0d9", "waves"),
    ("9018", "Iron Meadow", "13", 2022, 6.9, "Retired engineers restore a steam train for one last journey.", "#1a1a1a", "#c0c0c0", "grid"),
    ("9019", "Blue Fennel", "14", 2025, 6.6, "A chef with no sense of taste enters the city's toughest cook-off.", "#06262a", "#4ad9ff", "rings"),
    ("9020", "The Weather Station", "12", 2024, 7.5, "Scientists at a mountain observatory record a storm that never ends.", "#0b1626", "#9ac8ff", "mountains"),
    ("9021", "Lumen Park", "16", 2023, 7.0, "Kids discover the city park's lamps light the way to somewhere else.", "#1a0b2a", "#ffe066", "planet"),
    ("9022", "Fifty Summers", "11", 2022, 8.0, "Two friends meet at the same beach every year for half a century.", "#2a1a0b", "#ffc04a", "sun"),
    ("9023", "Driftwood Saints", "13", 2025, 6.8, "A crew of misfit sailors chase a legend along the coast.", "#0b1f2a", "#4ac0e0", "waves"),
    ("9024", "Starfall Junction", "12", 2024, 7.6, "A railway town wakes up to find a meteor in the station yard.", "#0a0a1f", "#ff7ae0", "planet"),
]

SERIES_CATEGORIES = [("21", "Drama"), ("22", "Crime"), ("23", "Sci-Fi"), ("24", "Documentary"), ("25", "Kids"), ("26", "Food & Travel")]

# (id, title, category, rating, plot, colours, motif, seasons, episode titles per season)
SERIES = [
    ("7001", "Harborline", "21", 8.2, "A family-run ferry company fights to keep a remote island connected to the mainland.", "#06202a", "#3ac0f0", "waves", 3,
     ["Crossing", "Fog Bank", "Night Ferry", "The Pier", "Low Tide", "Storm Warning", "Last Sailing", "Homeport"]),
    ("7002", "The Orchard House", "21", 7.6, "Four siblings inherit a crumbling orchard and the secrets buried beneath it.", "#1a2a0b", "#b4e04a", "sun", 2,
     ["Blossom", "First Frost", "The Ledger", "Harvest Moon", "Old Roots", "Cider Night"]),
    ("7003", "Deep Field", "23", 8.4, "The crew of a deep-space telescope picks up something looking back at them.", "#06061f", "#7a8aff", "planet", 2,
     ["First Light", "Parallax", "Redshift", "Event Horizon", "Dark Matter", "Signal", "The Return", "Afterimage"]),
    ("7004", "Night Shift at Kestrel", "22", 7.9, "Detectives on the overnight desk solve the cases the day shift leaves behind.", "#14061a", "#d94aff", "grid", 3,
     ["Graveyard", "Dead Air", "The Tip", "Red Eye", "Cold Coffee", "Dawn Patrol"]),
    ("7005", "Saltmarsh", "22", 7.4, "A coastal village closes ranks after a stranger washes ashore.", "#0b1a1a", "#4ad9b4", "waves", 2,
     ["The Stranger", "High Water", "Reeds", "The Inquest", "Undertow", "Ebb"]),
    ("7006", "Parallel Kitchens", "26", 7.1, "Two cooks on opposite sides of the world make the same dish, their own way.", "#2a0f06", "#ff8a3a", "rings", 2,
     ["Bread", "Noodles", "Dumplings", "Stew", "Street Food", "Feast"]),
    ("7007", "The Cartographers", "24", 8.0, "Explorers retrace the routes of the first maps ever drawn of the far north.", "#0b1626", "#9ad9ff", "mountains", 1,
     ["The Coastline", "Pack Ice", "The Interior", "Lost Passage", "True North"]),
    ("7008", "Quiet Frequencies", "23", 7.3, "A night-time radio station receives calls from listeners who don't exist yet.", "#1a0b14", "#ff4a8a", "rings", 1,
     ["On Air", "Caller Two", "Dead Air", "Feedback", "Static", "Sign Off"]),
    ("7009", "Blue Hour Detectives", "22", 7.8, "Two retired investigators reopen the case that ended their careers.", "#0b142a", "#4a8aff", "moon", 2,
     ["Cold File", "The Witness", "Blue Hour", "Old Friends", "The Confession", "Closing Time"]),
    ("7010", "Wilder Coast", "24", 8.3, "A year on the wildest stretch of coastline in the north Atlantic.", "#062a1a", "#4af08a", "waves", 1,
     ["Spring Tides", "Seabird Cliffs", "Summer Pods", "Autumn Gales", "Winter Haul"]),
    ("7011", "Frontier Station", "23", 7.0, "Colonists on a distant moon build a town from nothing.", "#2a1a06", "#ffb44a", "planet", 2,
     ["Landfall", "Water", "The Dome", "Dust Season", "Election", "Contact"]),
    ("7012", "Little Lanterns", "25", 7.5, "Five young friends light up their neighbourhood with small acts of kindness.", "#2a2006", "#ffe04a", "sun", 2,
     ["The New Kid", "Lost Kitten", "Rainy Day", "The Big Parade", "Grandpa's Garden", "Lantern Night"]),
]

PROFILE_NAME = "My Provider"
USERNAME = "demo"
PASSWORD = "demo2026"

# One-line episode summaries, rotated across shows and seasons.
EPISODE_PLOTS = [
    "An unexpected visitor tests old loyalties.",
    "A storm forces everyone to stay put, and finally talk.",
    "A discovery changes the plan for everyone.",
    "Secrets come out at the worst possible moment.",
    "Help arrives from the one person nobody trusted.",
    "A risky choice puts the whole team in danger.",
    "Two rivals are forced to work together.",
    "Everything they built is put to the test.",
    "A message from the past points somewhere new.",
    "The truth about the accident finally surfaces.",
    "A celebration is interrupted by bad news.",
    "One decision splits the group in two.",
]
