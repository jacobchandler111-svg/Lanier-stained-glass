"""One page per finished job, under /gallery/<slug>/. Rock Springs has its own page in src/pages/gallery/.

Say only what the photos show or what Jacob or Ricky confirmed. Do not guess a year, a price, who designed the
glass, or whether it was new or restored. Crop out people, notices and names before adding a photo.
"""

PROJECTS = [
    {
        "slug": "shiloh-baptist-church",
        "name": "Shiloh Baptist Church",
        "place": "Carlton, Georgia",
        "title": "Shiloh Baptist Church, Carlton GA | Lanier Stained Glass",
        "description": "Before and after photos of the church windows at Shiloh Baptist Church in Carlton, Georgia: plain panes before, arched stained glass after.",
        "card": "Plain windows before, arched stained glass after. See both photos.",
        "intro": "Both photos show the same wall of the sanctuary, before and after the stained glass went in.",
        "photos": [
            ("shiloh-baptist-before", "BEFORE", "Church sanctuary with plain white windows along one wall and wooden pews", "Plain panes in white frames, with a blank panel above each window."),
            ("shiloh-baptist-after", "AFTER", "The same church sanctuary with three arched blue and red stained glass windows", "Arched stained glass in the same openings."),
        ],
        "sections": [
            ("IN THE WINDOWS", ["Each window is a tall arch with a blue and red border and green glass in the top corners. The middle is pale streaked glass with small red diamonds. There is a round scene near the top and a Bible verse lettered at the bottom.",
                                "The verse on the nearest window is Mark 1:35, where Jesus gets up before daylight and goes off alone to pray. The scene above it shows Him kneeling, with a beam of light coming down. We wrote more about pictures like these in <a class=\"text-navy-700 underline\" href=\"/churches/window-symbols/\">what church window symbols mean</a>."]),
            ("WHAT CHANGED", ["The old panes stopped short of the top of the opening. The stained glass goes all the way up, so the windows look taller than they did before."]),
            ("DOES YOUR CHURCH HAVE PLAIN WINDOWS?", ["Take the same two kinds of photos: the whole wall from across the room, and one window straight on. Add the rough width and height, and any verse or name you would like in the glass. Our page on <a class=\"text-navy-700 underline\" href=\"/services/new-church-windows/\">new church windows</a> covers what to decide first."]),
        ],
        "links": [("/churches/", "Stained glass for churches"), ("/gallery/church-windows/", "Church window photos"), ("/gallery/rock-springs-church/", "Rock Springs Church"), ("/locations/georgia/", "Our work in Georgia")],
        "cta": ("PLAIN WINDOWS IN YOUR SANCTUARY?", "Send photos of the wall and tell us where the church is. Estimates are free."),
    },
]
