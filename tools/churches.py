"""Copy for /churches/ and the three church guides under it.

Sources (read Dec 23, 2026). Recheck the grant dates before each cycle:
- NPS Preservation Brief 33, The Preservation and Repair of Historic Stained and Leaded Glass
- NPS article on caring for stained glass: https://www.nps.gov/articles/000/stained-glass.htm
- https://savingplaces.org/preserving-black-churches-guidelines
- https://www.fundforsacredplaces.org/apply/ and /what-we-offer/eligibility/
- https://www.georgiatrust.org/resources/grants-fellowships/
General guidance is stated as general guidance. Nothing here promises a price, a schedule or a process
for Lanier Stained Glass until Ricky confirms it.
"""

BRIEF_33 = ("National Park Service, Preservation Brief 33: The Preservation and Repair of Historic Stained and Leaded Glass",
            "https://www.nps.gov/orgs/1739/upload/preservation-brief-33-stained-leaded-glass.pdf")
NPS_CARE = ("National Park Service, Stained Glass", "https://www.nps.gov/articles/000/stained-glass.htm")

HUB_FAQS = [
    ("What does the church need to send for an estimate?",
     "A photo of each window from inside, close-ups of any damage, the number of windows, rough sizes and the town. Email them to <a class=\"underline\" href=\"mailto:LanierStainedGlass@gmail.com\">LanierStainedGlass@gmail.com</a>. Estimates are free."),
    ("Our church is moving. Can the windows come with us?",
     "Often a window can be taken out and refitted for a new opening. We cut down a memorial window from a church that burned so it would fit a customer's home office. Send photos of the windows and the measurements of the new openings."),
    ("Can you add windows that match the ones we have?",
     "Send us photos of the existing windows. Older glass cannot always be matched exactly, so it is worth looking at that before anything else is decided."),
    ("How far do you travel for church work?",
     "In every county of Georgia, Tennessee, South Carolina, North Carolina, Alabama and Florida. The studio is in Buford, Georgia. See our <a class=\"underline\" href=\"/locations/\">service area</a>."),
]

GUIDES = {
    "restoration-cost": {
        "photo": ("church-arched-medallion", "Arched stained glass window with a round painted scene of Christ in prayer"),
        "card": ("What Restoration Costs", "What moves the price up or down, and what to have ready before you ask for an estimate."),
        "title": "Church Stained Glass Restoration Cost | Lanier Stained Glass",
        "description": "What changes the cost of church stained glass repair and restoration: the lead, the size, access and how much glass is broken. Free estimates.",
        "h1": ("WHAT RESTORATION COSTS", "church stained glass windows"),
        "intro": "There is no honest flat price for a church window. Two windows the same size can need very different work. These are the things that change the number.",
        "lead": "What the work itself involves is on our page about <a class=\"text-navy-700 underline\" href=\"/services/church-restoration/\">church stained glass repair and restoration</a>.",
        "sections": [
            ("THE CONDITION OF THE LEAD", """<p>The lead strips between the pieces, called came, wear out long before the glass does. The National Park Service puts their usual life at 75 to 200 years.</p>
<p class="mt-3">If the lead is sound, a window may only need a few pieces replaced, or fresh cement to seal it. If the lead is worn out, the window has to be taken apart and rebuilt with new lead. That is the most expensive kind of work, because every piece is removed, cleaned and put back by hand.</p>"""),
            ("HOW FAR IT HAS BOWED", """<p>A little sagging is normal in an old window. The Park Service treats a bulge of more than about an inch and a half as the point where a window should come out to be flattened.</p>"""),
            ("BROKEN AND PAINTED GLASS", """<p>Plain colored glass is simpler to replace than glass with a painted face, lettering or drapery. Older glass can also be hard to match.</p>"""),
            ("SIZE, HEIGHT AND ACCESS", """<p>A window you can reach from a stepladder costs less to work on than one that needs scaffolding. Outside covers, stuck frames and rotten wood add work too.</p>"""),
            ("WAITING", """<p>Resealing a window that is still sound costs far less than rebuilding one that was left too long. If money is tight, ask which windows need work now and which can wait.</p>"""),
            ("BEFORE YOU ASK FOR AN ESTIMATE", """<ul class="list-disc pl-5 space-y-2"><li>Count the windows and measure a few of them</li><li>Photograph each one from inside, in daylight</li><li>Take close-ups of cracks, gaps and bulges</li><li>Note any names or dates in the glass</li><li>Find out about earlier repairs, if anyone remembers</li></ul>
<p class="mt-3">Ask any studio, including us, to put in writing what is covered, what happens to the opening while a window is out, and who is insured while it is being moved.</p>"""),
        ],
        "faqs": [
            ("Can we do a few windows at a time?", "That is a common way to spread the cost. Start with the ones that are loose, leaking or badly bowed."),
            ("Is an estimate free?", "Yes. Send photos and rough sizes, or call <a class=\"underline\" href=\"tel:+16787761325\">(678) 776-1325</a>."),
        ],
        "sources": [BRIEF_33, NPS_CARE],
        "cta": ("ASK ABOUT YOUR WINDOWS", "Photos and rough sizes are enough to start. Estimates are free."),
    },
    "protective-glazing": {
        "photo": ("church-paired-rose-medallion", "Pair of stained glass windows with round cross medallions"),
        "card": ("Protective Covers", "When an outside cover helps a stained glass window, and when it does harm."),
        "title": "Protective Glazing for Church Stained Glass | Lanier Stained Glass",
        "description": "Storm windows and covers over church stained glass can protect it or trap heat and moisture. What to check on your building and what to ask.",
        "h1": ("PROTECTIVE COVERS", "storm glazing over stained glass"),
        "intro": "Many churches have clear plastic or glass over the outside of their stained glass. It can stop a rock. Put on badly, it can also shorten the life of the window behind it.",
        "lead": "If the window behind the cover bows, rattles or has broken pieces, start with <a class=\"text-navy-700 underline\" href=\"/services/church-restoration/\">church window repair</a>.",
        "sections": [
            ("WHAT A COVER CAN DO", """<p>It can take wind pressure off the window, protect it from vandalism and block some weather. If your building has a real problem with broken glass, a cover may be worth having.</p>"""),
            ("WHAT CAN GO WRONG", """<p>A sealed cover traps air. The space heats up in the sun and moisture collects on the glass. The window then expands and contracts more than it should, and the lead and wood frame suffer for it.</p>
<p class="mt-3">The National Park Service warns that a poorly installed cover can speed up the decay of a stained glass window, and that a cover does not replace maintenance.</p>"""),
            ("PLASTIC OR GLASS", """<p>Plastic sheets are light and strong, but they scratch, haze and turn yellow over the years. Glass is heavier and costs more. It stays clear, and laminated glass adds impact resistance.</p>"""),
            ("WHAT TO CHECK ON YOUR BUILDING", """<ul class="list-disc pl-5 space-y-2"><li>Fog, drops or water stains between the cover and the stained glass</li><li>No gaps or vent holes at the top and bottom of the cover</li><li>Dirt or insects collecting in the space</li><li>Plastic that has gone yellow or cloudy</li><li>Soft or peeling wood around the window</li></ul>"""),
        ],
        "faqs": [
            ("Should we take our old covers off?", "Not without having the windows looked at first. A cover sometimes hides glass that is loose or badly bowed. Photos from inside and outside are a good start."),
            ("Does a cover need vents?", "In most cases, yes. The Park Service describes leaving gaps or drilling holes at the top and bottom so air can move, with small screens to keep insects out."),
        ],
        "sources": [BRIEF_33, NPS_CARE],
        "cta": ("NOT SURE ABOUT YOUR COVERS?", "Send photos of the windows from inside and outside, and tell us what you are seeing."),
    },
    "grants": {
        "photo": ("church-sanctuary-pews-three", "Church sanctuary with stained glass windows along a white wall"),
        "card": ("Grants for Church Windows", "Programs that have helped churches pay for this work, with current dates."),
        "title": "Grants for Church Stained Glass Restoration | Lanier Stained Glass",
        "description": "Grant programs that can help historic churches pay for building restoration, with match rules and 2027 dates. Checked December 2026.",
        "h1": ("GRANTS", "for church window restoration"),
        "intro": "Restoring a set of church windows is a big expense for a congregation. These programs fund work on historic church buildings. We do not run them or decide who gets one, so check each program's own page before you plan around it.",
        "lead": "A grant application usually has to describe the work. Our page on <a class=\"text-navy-700 underline\" href=\"/services/historic-window-restoration/\">historic stained glass restoration</a> explains it in plain words.",
        "sections": [
            ("NATIONAL FUND FOR SACRED PLACES", """<ul class="list-disc pl-5 space-y-2"><li>Matching grants of $50,000 to $500,000</li><li>For active congregations in buildings first built as houses of worship</li><li>The building needs historic, cultural or architectural significance. A National Register listing is not required</li><li>Every dollar must be matched in cash</li><li>Next round opens January 12, 2027 and closes March 3, 2027</li></ul>
<p class="mt-3">The fund looks for urgent repairs to the building itself, and it does not pay for religious art such as murals. Ask them how they treat stained glass before you apply.</p>
<p class="mt-2"><a class="text-navy-700 underline" href="https://www.fundforsacredplaces.org/apply/" rel="noopener">National Fund for Sacred Places</a></p>"""),
            ("PRESERVING BLACK CHURCHES", """<ul class="list-disc pl-5 space-y-2"><li>For historically Black churches, usually at least 50 years old</li><li>Building project grants from $50,000 up to $500,000 for active congregations</li><li>No match required for building projects</li><li>The 2027 round closed September 11, 2026. The date of the next one is not posted yet</li></ul>
<p class="mt-3">In June 2026, First African Baptist Church in Savannah announced a $500,000 grant from this program for its stained glass windows.</p>
<p class="mt-2"><a class="text-navy-700 underline" href="https://savingplaces.org/preserving-black-churches-guidelines" rel="noopener">Preserving Black Churches guidelines</a></p>"""),
            ("GEORGIA TRUST: CALLAHAN INCENTIVE GRANTS", """<ul class="list-disc pl-5 space-y-2"><li>Matching grants of up to $5,000 for nonprofits in Georgia</li><li>The building must be on the National Register or eligible for it</li><li>The match can be cash or recorded volunteer hours</li><li>Letters of interest for 2027 were due November 20, 2026</li></ul>
<p class="mt-3">The Georgia Trust also handles the 1772 Foundation grants, but those cannot go to buildings in use as churches.</p>
<p class="mt-2"><a class="text-navy-700 underline" href="https://www.georgiatrust.org/resources/grants-fellowships/" rel="noopener">Georgia Trust grants</a></p>"""),
            ("GETTING READY TO APPLY", """<p>Applications tend to ask for the same things: photos, the building's history, a written account of the condition and a cost estimate. Start on those early, since most rounds are open for only a few weeks.</p>"""),
        ],
        "faqs": [
            ("Does our church have to be on the National Register?", "Not for the two national programs on this page. The Callahan grant does ask for a building that is listed or eligible."),
            ("Can you give us an estimate for an application?", "Yes, estimates are free. Tell us which program it is for and when it is due."),
        ],
        "sources": [("National Fund for Sacred Places, eligibility", "https://www.fundforsacredplaces.org/what-we-offer/eligibility/"),
                    ("National Trust for Historic Preservation, Preserving Black Churches", "https://savingplaces.org/preserving-black-churches-guidelines"),
                    ("Georgia Trust for Historic Preservation, grants", "https://www.georgiatrust.org/resources/grants-fellowships/"),
                    ("WTOC, June 4, 2026", "https://www.wtoc.com/2026/06/04/first-african-baptist-church-receives-500000-grant-restoration/")],
        "checked": "Program details checked December 23, 2026.",
        "cta": ("NEED AN ESTIMATE FOR A GRANT?", "Send photos of the windows, rough sizes and the application deadline."),
    },
    "window-symbols": {
        "card": ("What the Symbols Mean", "The dove, the fish, IHS, the crown and cross and more, with photos of real windows."),
        "title": "Church Stained Glass Symbols and Meanings | Lanier Stained Glass",
        "description": "What church stained glass symbols mean: dove, lamb, fish, anchor, IHS, Chi Rho, Alpha and Omega, crown and cross and more, with photos of real windows.",
        "h1": ("WHAT THE SYMBOLS MEAN", "church stained glass windows"),
        "intro": "Church windows have always told stories in pictures. These are the symbols you are most likely to see and what each one usually stands for, with photos from our gallery where we have one.",
        "lead": "Thinking about a window with one of these in it? See <a class=\"text-navy-700 underline\" href=\"/services/new-church-windows/\">new stained glass windows for churches</a>. We also <a class=\"text-navy-700 underline\" href=\"/services/church-restoration/\">repair old church windows</a>.",
        "scripts": True,
        "sections": [
            ("SYMBOLS AT A GLANCE", """<table class="w-full text-left"><thead><tr class="border-b border-brass-600/40"><th scope="col" class="py-2 pr-4 font-semibold text-navy-900">Symbol</th><th scope="col" class="py-2 font-semibold text-navy-900">What it usually means</th></tr></thead><tbody><tr class="border-b border-brass-600/20"><th scope="row" class="py-2 pr-4 font-semibold align-top">Cross</th><td class="py-2">Jesus, his death and his resurrection</td></tr><tr class="border-b border-brass-600/20"><th scope="row" class="py-2 pr-4 font-semibold align-top">Alpha and Omega</th><td class="py-2">God as the beginning and the end</td></tr><tr class="border-b border-brass-600/20"><th scope="row" class="py-2 pr-4 font-semibold align-top">Chi Rho</th><td class="py-2">Christ, from the first two letters of the word in Greek</td></tr><tr class="border-b border-brass-600/20"><th scope="row" class="py-2 pr-4 font-semibold align-top">IHS</th><td class="py-2">Jesus, from the first three letters of his name in Greek</td></tr><tr class="border-b border-brass-600/20"><th scope="row" class="py-2 pr-4 font-semibold align-top">Crown</th><td class="py-2">The reward after this life</td></tr><tr class="border-b border-brass-600/20"><th scope="row" class="py-2 pr-4 font-semibold align-top">Dove</th><td class="py-2">The Holy Spirit, or peace</td></tr><tr class="border-b border-brass-600/20"><th scope="row" class="py-2 pr-4 font-semibold align-top">Lamb</th><td class="py-2">Jesus as the Lamb of God</td></tr><tr class="border-b border-brass-600/20"><th scope="row" class="py-2 pr-4 font-semibold align-top">Fish</th><td class="py-2">Jesus Christ, God's Son, Savior</td></tr><tr class="border-b border-brass-600/20"><th scope="row" class="py-2 pr-4 font-semibold align-top">Anchor</th><td class="py-2">Hope</td></tr><tr class="border-b border-brass-600/20"><th scope="row" class="py-2 pr-4 font-semibold align-top">Flame</th><td class="py-2">The Holy Spirit</td></tr><tr class="border-b border-brass-600/20"><th scope="row" class="py-2 pr-4 font-semibold align-top">Lily</th><td class="py-2">Purity, and the resurrection at Easter</td></tr><tr class="border-b border-brass-600/20"><th scope="row" class="py-2 pr-4 font-semibold align-top">Vine and grapes</th><td class="py-2">Christ and his followers, and communion</td></tr><tr class="border-b border-brass-600/20"><th scope="row" class="py-2 pr-4 font-semibold align-top">Lion, ox, eagle, winged man</th><td class="py-2">The four gospel writers</td></tr></tbody></table>"""),
            ("THE CROSS", """<p>The most common symbol of all. An empty cross points to the resurrection as well as the crucifixion. Rays behind it are often read as light or glory.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-cross-sunrise-closeup.jpg" alt="White cross with rays of gold, orange and red" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">A white cross with sun rays</figcaption></figure>"""),
            ("ALPHA AND OMEGA", """<p>The first and last letters of the Greek alphabet. They come from the book of Revelation, where God says, "I am Alpha and Omega." Look for them as a pair, one on each side of a window.</p>"""),
            ("CHI RHO", """<p>It looks like a P with an X through it. It is made from the first two letters of "Christ" in Greek, chi and rho, and it is one of the oldest Christian signs. In the window below it sits at the very top, above the cross, with Alpha on the left and Omega on the right.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-gothic-cathedral-cross.jpg" alt="Gothic window with a cross, Alpha, Omega and a Chi Rho at the top" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">Chi Rho at the top, Alpha and Omega at the sides</figcaption></figure>"""),
            ("CROWN AND CROSS", """<p>The cross stands for suffering in this life, and the crown for the reward after it. It is a frequent choice for <a class="text-navy-700 underline" href="/churches/memorial-windows/">memorial windows</a>. The one below also has a green branch, a sign of victory and of life.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-arched-cross-crown.jpg" alt="Crown and cross in a round medallion" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">Crown and cross with a green branch</figcaption></figure>"""),
            ("CHRIST PRAYING IN THE GARDEN", """<p>Jesus kneels in the Garden of Gethsemane on the night before the crucifixion. A beam of light usually falls from above.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-tiffany-christ-medallion.jpg" alt="Round window of Christ in prayer" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">Christ in prayer, in a round window</figcaption></figure>"""),
            ("THE NATIVITY AND THE BAPTISM", """<p>The birth of Jesus and his baptism in the Jordan River are often placed near each other, as the start of his life and the start of his ministry. A small painted circle is enough to tell each story.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-paired-arched-red.jpg" alt="Two arched windows with round scenes of the Nativity and the baptism of Jesus" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">The Nativity on the left, the baptism on the right</figcaption></figure>"""),
            ("DOVE, LAMB AND LILY", """<ul class="list-disc pl-5 space-y-2"><li><strong>Dove:</strong> the Holy Spirit, from the baptism of Jesus. With an olive branch it recalls Noah, and peace</li><li><strong>Lamb:</strong> Jesus, whom John the Baptist calls the Lamb of God. It often carries a banner with a cross</li><li><strong>Lily:</strong> purity, often shown with Mary. The white Easter lily stands for the resurrection</li></ul>"""),
            ("FISH, ANCHOR AND IHS", """<ul class="list-disc pl-5 space-y-2"><li><strong>Fish:</strong> in Greek, the letters of the word for fish are the first letters of "Jesus Christ, God's Son, Savior"</li><li><strong>Anchor:</strong> hope. The book of Hebrews calls hope an anchor for the soul (Hebrews 6:19)</li><li><strong>IHS:</strong> the first three letters of the name Jesus in Greek. The middle letter only looks like an H. It is a Greek letter called eta. "In His Service" is a later reading of the same letters</li></ul>"""),
            ("LION, OX, EAGLE AND WINGED MAN", """<p>Four winged figures, often one in each corner, stand for the writers of the four gospels:</p>
<ul class="mt-3 list-disc pl-5 space-y-2"><li><strong>Winged man or angel:</strong> Matthew</li><li><strong>Lion:</strong> Mark</li><li><strong>Ox:</strong> Luke</li><li><strong>Eagle:</strong> John</li></ul>
<p class="mt-3">The four creatures come from the visions in Ezekiel 1 and Revelation 4. The Bible itself does not match them to the writers. That came later, in church tradition.</p>"""),
            ("FLAME, VINE AND PELICAN", """<ul class="list-disc pl-5 space-y-2"><li><strong>Flame:</strong> the Holy Spirit, from the tongues of fire at Pentecost (Acts 2:3)</li><li><strong>Vine and grapes:</strong> the tie between Christ and his followers, and the wine of communion</li><li><strong>Pelican feeding her young:</strong> the sacrifice of Jesus. People in the Middle Ages believed she wounded her own breast to feed them</li><li><strong>Peacock:</strong> eternal life</li></ul>"""),
            ("COLORS", """<p>Meanings vary from one church to another, but these are common:</p>
<ul class="mt-3 list-disc pl-5 space-y-2"><li><strong>Blue:</strong> heaven, and often Mary</li><li><strong>Red:</strong> sacrifice, and the Holy Spirit</li><li><strong>White:</strong> purity and joy</li><li><strong>Green:</strong> life and growth</li><li><strong>Gold:</strong> glory</li><li><strong>Purple:</strong> royalty, and repentance</li></ul>"""),
            ("CHOOSING SYMBOLS FOR A NEW WINDOW", """<p>Start with what matters to your church: a verse, a ministry, a person being remembered. One clear symbol usually reads better from the back pew than five small ones. For whole-window ideas with photos, see <a class="text-navy-700 underline" href="/churches/design-ideas/">church stained glass designs</a>. The shape of the opening matters too. See <a class="text-navy-700 underline" href="/churches/window-types/">church window types</a>.</p>"""),
        ],
        "faqs": [
            ("What do stained glass windows represent in churches?", "Most show a Bible story, a person or a symbol of the faith. Many also carry a name, because the window was given in memory of someone."),
            ("What does IHS mean on a church window?", "It is a short form of the name Jesus, made from its first three letters in Greek."),
            ("Can one window have more than one symbol?", "Yes. Many have a main symbol in the middle and smaller ones at the top or in the borders."),
            ("Can you copy a symbol from one of our old windows?", "Send a clear photo of it, straight on and in daylight. We can tell you what would be involved."),
        ],
        "sources": [("Wikipedia, Christian symbolism", "https://en.wikipedia.org/wiki/Christian_symbolism"), ("Wikipedia, Christogram", "https://en.wikipedia.org/wiki/Christogram"), ("Wikipedia, Four Evangelists", "https://en.wikipedia.org/wiki/Four_Evangelists")],
        "cta": ("PLANNING A WINDOW?", "Tell us the symbol, verse or name you have in mind, and send a photo of the opening."),
    },
    "window-types": {
        "published": "2026-12-26",
        "card": ("Church Window Types", "Lancet, rose, lunette and more: what each shape is called, with drawings and photos."),
        "title": "Types of Church Windows: Shapes and Names | Lanier",
        "description": "Church window names: lancet, rose, lunette, clerestory, Jesse and more, with drawings of each shape and photos of real stained glass.",
        "h1": ("CHURCH WINDOW TYPES", "shapes, names and styles"),
        "intro": "Most church windows are named for the shape of the opening. The glass inside it has its own names. Here are both, with drawings, and photos from our gallery.",
        "lead": "We are a stained glass studio in Buford, Georgia. We do <a class=\"text-navy-700 underline\" href=\"/services/church-restoration/\">church window repair and restoration</a> and make <a class=\"text-navy-700 underline\" href=\"/services/new-church-windows/\">new church windows</a>.",
        "scripts": True,
        "sections": [
            ("WHAT ARE CHURCH WINDOWS CALLED?", """<p>Most people call them stained glass windows, and that is the right name for the glass. The window can also have a name of its own, from its shape, where it sits in the building or what it shows.</p>
<ul class="mt-3 list-disc pl-5 space-y-2"><li><strong>Lancet window:</strong> tall and narrow with a pointed top</li><li><strong>Rose window:</strong> a large circle with a pattern like petals</li><li><strong>Oculus:</strong> a small, plain round window</li><li><strong>Lunette:</strong> a half circle, often over a door</li><li><strong>Transom:</strong> any window above a door or above another window</li><li><strong>Clerestory window:</strong> one of a row set high in the wall, above the roof of the side aisles, to light the middle of the church. Say it "clear story"</li><li><strong>Jesse window:</strong> a family tree of Jesus. It grows from Jesse, the father of King David, who is usually lying at the bottom</li><li><strong>Memorial window:</strong> given in memory of someone, often with a name near the bottom. See <a class="text-navy-700 underline" href="/churches/memorial-windows/">memorial windows</a></li></ul>
<p class="mt-3">One window can have more than one of these names. A lancet with a name at the bottom is a memorial window too.</p>"""),
            ("CHURCH WINDOW SHAPES", """<ul class="grid grid-cols-2 sm:grid-cols-3 gap-4"><li class="border border-brass-600/30 bg-white rounded p-4 text-center"><svg viewBox="0 0 100 120" width="80" height="96" class="mx-auto" aria-hidden="true"><path d="M28 112V48a22 22 0 0 1 44 0v64z" fill="none" stroke="#1F4E8C" stroke-width="4" stroke-linejoin="round"/></svg><p class="mt-2 font-semibold text-navy-900">Round arch</p><p class="mt-1 text-sm">Straight sides and a half circle on top</p></li><li class="border border-brass-600/30 bg-white rounded p-4 text-center"><svg viewBox="0 0 100 120" width="80" height="96" class="mx-auto" aria-hidden="true"><path d="M34 112V44Q36 22 50 8Q64 22 66 44V112z" fill="none" stroke="#1F4E8C" stroke-width="4" stroke-linejoin="round"/></svg><p class="mt-2 font-semibold text-navy-900">Lancet</p><p class="mt-1 text-sm">Tall and narrow with a sharp point</p></li><li class="border border-brass-600/30 bg-white rounded p-4 text-center"><svg viewBox="0 0 100 120" width="80" height="96" class="mx-auto" aria-hidden="true"><path d="M14 112V60Q18 28 50 8Q82 28 86 60V112z" fill="none" stroke="#1F4E8C" stroke-width="4" stroke-linejoin="round"/><path d="M38 112V62Q40 48 50 40Q60 48 62 62V112M14 66Q18 54 26 48Q36 54 38 66M62 66Q64 54 74 48Q82 54 86 66M38 62Q40 34 50 8M62 62Q60 34 50 8" fill="none" stroke="#1F4E8C" stroke-width="2.5"/></svg><p class="mt-2 font-semibold text-navy-900">Gothic arch with lights</p><p class="mt-1 text-sm">Tall panels grouped under one point</p></li><li class="border border-brass-600/30 bg-white rounded p-4 text-center"><svg viewBox="0 0 100 120" width="80" height="96" class="mx-auto" aria-hidden="true"><circle cx="50" cy="60" r="44" fill="none" stroke="#1F4E8C" stroke-width="4" stroke-linejoin="round"/><circle cx="50" cy="60" r="11" fill="none" stroke="#1F4E8C" stroke-width="2.5"/><ellipse cx="50" cy="32" rx="9.5" ry="15.5" transform="rotate(0 50 60)" fill="none" stroke="#1F4E8C" stroke-width="2.5"/><ellipse cx="50" cy="32" rx="9.5" ry="15.5" transform="rotate(45 50 60)" fill="none" stroke="#1F4E8C" stroke-width="2.5"/><ellipse cx="50" cy="32" rx="9.5" ry="15.5" transform="rotate(90 50 60)" fill="none" stroke="#1F4E8C" stroke-width="2.5"/><ellipse cx="50" cy="32" rx="9.5" ry="15.5" transform="rotate(135 50 60)" fill="none" stroke="#1F4E8C" stroke-width="2.5"/><ellipse cx="50" cy="32" rx="9.5" ry="15.5" transform="rotate(180 50 60)" fill="none" stroke="#1F4E8C" stroke-width="2.5"/><ellipse cx="50" cy="32" rx="9.5" ry="15.5" transform="rotate(225 50 60)" fill="none" stroke="#1F4E8C" stroke-width="2.5"/><ellipse cx="50" cy="32" rx="9.5" ry="15.5" transform="rotate(270 50 60)" fill="none" stroke="#1F4E8C" stroke-width="2.5"/><ellipse cx="50" cy="32" rx="9.5" ry="15.5" transform="rotate(315 50 60)" fill="none" stroke="#1F4E8C" stroke-width="2.5"/></svg><p class="mt-2 font-semibold text-navy-900">Rose</p><p class="mt-1 text-sm">Round, with a pattern like petals</p></li><li class="border border-brass-600/30 bg-white rounded p-4 text-center"><svg viewBox="0 0 100 120" width="80" height="96" class="mx-auto" aria-hidden="true"><circle cx="50" cy="60" r="40" fill="none" stroke="#1F4E8C" stroke-width="4" stroke-linejoin="round"/></svg><p class="mt-2 font-semibold text-navy-900">Round, or oculus</p><p class="mt-1 text-sm">A plain circle with no stone pattern</p></li><li class="border border-brass-600/30 bg-white rounded p-4 text-center"><svg viewBox="0 0 100 120" width="80" height="96" class="mx-auto" aria-hidden="true"><path d="M6 84a44 44 0 0 1 88 0z" fill="none" stroke="#1F4E8C" stroke-width="4" stroke-linejoin="round"/><path d="M50 84V40M50 84L19 53M50 84L81 53" fill="none" stroke="#1F4E8C" stroke-width="2.5"/></svg><p class="mt-2 font-semibold text-navy-900">Lunette</p><p class="mt-1 text-sm">A half circle, often above a door</p></li><li class="border border-brass-600/30 bg-white rounded p-4 text-center"><svg viewBox="0 0 100 120" width="80" height="96" class="mx-auto" aria-hidden="true"><path d="M34.4 51A18 18 0 1 1 65.6 51A18 18 0 1 1 50 78A18 18 0 1 1 34.4 51z" fill="none" stroke="#1F4E8C" stroke-width="4" stroke-linejoin="round"/></svg><p class="mt-2 font-semibold text-navy-900">Trefoil</p><p class="mt-1 text-sm">Three rounded lobes</p></li><li class="border border-brass-600/30 bg-white rounded p-4 text-center"><svg viewBox="0 0 100 120" width="80" height="96" class="mx-auto" aria-hidden="true"><path d="M34 44A16 16 0 1 1 66 44A16 16 0 1 1 66 76A16 16 0 1 1 34 76A16 16 0 1 1 34 44z" fill="none" stroke="#1F4E8C" stroke-width="4" stroke-linejoin="round"/></svg><p class="mt-2 font-semibold text-navy-900">Quatrefoil</p><p class="mt-1 text-sm">Four rounded lobes</p></li><li class="border border-brass-600/30 bg-white rounded p-4 text-center"><svg viewBox="0 0 100 120" width="80" height="96" class="mx-auto" aria-hidden="true"><rect x="24" y="10" width="52" height="102" fill="none" stroke="#1F4E8C" stroke-width="4" stroke-linejoin="round"/><path d="M32 104V48a18 18 0 0 1 36 0v56z" fill="none" stroke="#1F4E8C" stroke-width="2.5"/></svg><p class="mt-2 font-semibold text-navy-900">Rectangle</p><p class="mt-1 text-sm">Square corners. An arch can be drawn in the glass</p></li></ul>"""),
            ("ROUND ARCH WINDOWS", """<p>The sides run straight up and the top is a half circle. You will see this shape in brick and white-frame churches all over the South. If the frame is square at the top, the arch is often made in the glass instead, with colored corners around it.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-arched-medallion.jpg" alt="Stained glass window with a round arch drawn in colored glass inside a rectangular frame" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:3/4;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">A rectangular frame with a round arch made in the glass</figcaption></figure>"""),
            ("LANCET AND GOTHIC WINDOWS", """<p>A lancet is a tall, narrow window with a pointed top. It was a common window in early Gothic churches in England, and later church builders copied it.</p>
<p class="mt-3">When several tall panels share one big pointed arch, each panel is called a light. The upright bars between them are mullions. The open pattern at the top is called tracery.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-gothic-cathedral-cross.jpg" alt="Blue stained glass window with three tall panels under one large pointed arch" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">Three lights under one pointed arch</figcaption></figure>"""),
            ("ROSE WINDOWS AND ROUND WINDOWS", """<p>A rose window is a large circle divided into a pattern like the petals of a flower. If the bars run straight out from the middle like spokes, it is often called a wheel window. A small round window with no pattern of bars is an oculus.</p>
<p class="mt-3">Many churches have a plain round window high on the front wall. One picture or symbol can fill the whole circle, as it does here.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-tiffany-christ-medallion.jpg" alt="Round stained glass window of Christ in prayer against a blue sky" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:4/3;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">One scene in a round window</figcaption></figure>"""),
            ("LUNETTES AND TRANSOMS", """<p>A lunette is a half circle. A transom is any window that sits above a door or above another window, so a half circle over a door is both. In the photo below, one sits over a pair of tall windows.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-sanctuary-arched-pair.jpg" alt="Half-circle stained glass window above a pair of tall stained glass windows" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">A half circle over a pair of windows</figcaption></figure>"""),
            ("TREFOILS AND QUATREFOILS", """<p>A trefoil has three rounded lobes and a quatrefoil has four. They are usually small, and they often fill the space at the top of a Gothic window. In churches, three lobes are often taken to stand for the Trinity, and four for the writers of the Gospels.</p>"""),
            ("TYPES OF STAINED GLASS DESIGN", """<p>The same opening can be filled in very different ways:</p>
<ul class="mt-3 list-disc pl-5 space-y-2"><li><strong>Picture windows:</strong> a full Bible scene or figure, with the faces and clothing painted on the glass and fired</li><li><strong>Medallion windows:</strong> a small round scene set in a simple background</li><li><strong>Symbol windows:</strong> a cross, a crown or a dove instead of a whole scene. See <a class="text-navy-700 underline" href="/churches/window-symbols/">what the symbols mean</a></li><li><strong>Geometric windows:</strong> squares, diamonds and borders with no picture</li><li><strong>Opalescent windows:</strong> milky, streaked glass that glows and hides the view outside. Louis Comfort Tiffany and John La Farge made it famous</li></ul>
<p class="mt-3">A medallion or a symbol takes less work than a full painted scene, so it is a common choice when a church wants a whole wall to match.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-paired-arched-red.jpg" alt="Two arched stained glass windows with small round scenes and red and blue borders" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">Medallion windows with a different scene in each</figcaption></figure>"""),
            ("WHICH TYPE DOES YOUR CHURCH HAVE?", """<ol class="list-decimal pl-5 space-y-2"><li>Look at the opening first: round top, pointed top, circle or square corners</li><li>Count the lights, if there is more than one panel under the same arch</li><li>Look at the glass: a picture, a small round scene, a symbol or a pattern</li><li>Check the bottom edge for a name or a date, and the lower right corner for a studio's mark</li></ol>
<p class="mt-3">Those four things, with a photo, tell a repair studio a lot before anyone makes a trip. Our <a class="text-navy-700 underline" href="/churches/inspection-checklist/">window checklist</a> covers what to look for next.</p>"""),
            ("NEW GLASS FOR AN OLD SHAPE", """<p>Almost any shape can hold stained glass. Curves and points need a pattern made to fit, so send a straight-on photo and the width and height at the widest and tallest points. A church with plain rectangular windows can still have arches. See <a class="text-navy-700 underline" href="/gallery/shiloh-baptist-church/">the before and after at Shiloh Baptist Church</a>.</p>"""),
        ],
        "faqs": [
            ("What is the colored glass in a church called?", "Stained glass. When the pieces are held together with strips of lead, it can also be called leaded glass. See <a class=\"underline\" href=\"/guides/stained-glass-vs-leaded-glass/\">stained glass and leaded glass compared</a>."),
            ("What is the round window in a church called?", "A rose window, if it is divided into a pattern like petals. A wheel window has straight spokes. A small, plain round one is an oculus."),
            ("What is the pointed church window called?", "A lancet, if it is a single tall, narrow window. A wider pointed window with several panels is usually just called a Gothic window."),
            ("How old are most church windows in America?", "The National Park Service calls the years from about 1870 to 1930 the high point for stained glass in the United States. Many churches opened with plain glass and added stained glass later, as money allowed, so a window can be newer than the building."),
        ],
        "sources": [BRIEF_33, ("Looking at Buildings, Gothic Windows and Tracery", "https://lookingatbuildings.org.uk/styles/medieval/walls-and-windows/gothic-windows-and-tracery.html"),
                    ("Britain Express, Dictionary of Church Architecture: Lancet", "https://www.britainexpress.com/church-history.htm?term=Lancet"), ("Wikipedia, Rose window", "https://en.wikipedia.org/wiki/Rose_window"),
                    ("Wikipedia, Clerestory", "https://en.wikipedia.org/wiki/Clerestory"), ("Wikipedia, Tree of Jesse", "https://en.wikipedia.org/wiki/Tree_of_Jesse")],
        "cta": ("NOT SURE WHAT YOU HAVE?", "Send a photo of the window and the town the church is in. We will tell you what we can see."),
    },
    "design-ideas": {
        "published": "2026-12-28",
        "card": ("Design Ideas", "One cross, a matching wall, painted scenes or plain color, with photos of each."),
        "title": "Church Stained Glass Designs and Ideas | Lanier",
        "description": "Church stained glass design ideas with photos: a cross behind the pulpit, matching sanctuary walls, Bible scenes, modern patterns and simple color.",
        "h1": ("CHURCH STAINED GLASS DESIGNS", "ideas for old and new sanctuaries"),
        "intro": "You do not need a finished drawing to get started. It helps to know what kind of window you like and where people will see it from. These are the main choices, with photos from our gallery.",
        "lead": "When you are ready to plan one, see how <a class=\"text-navy-700 underline\" href=\"/services/new-church-windows/\">new church windows</a> go from design to installation.",
        "scripts": True,
        "sections": [
            ("ONE CROSS UP FRONT", """<p>A single window behind the pulpit or over the platform is where everyone is already looking. A cross is the plainest choice and it reads from the back pew.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-gothic-sanctuary-finished.jpg" alt="Blue Gothic-arched stained glass window with a white cross above a church platform, between two screens" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">A white cross on blue, above the platform</figcaption></figure>
<p class="mt-4">If your church uses screens or stage lights, take a photo with everything switched on. A window beside a bright screen needs strong shapes and deep color to hold its own.</p>"""),
            ("A MATCHING WALL", """<p>When a sanctuary has a row of openings, the same frame and colors in each one ties the room together. The picture in the middle can change from window to window.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-installation-six-windows.jpg" alt="Row of blue arched stained glass windows along a church wall" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">One frame and color, with a round scene in each</figcaption></figure>
<p class="mt-4">You can also start with two or three windows and add the others later. Draw the whole wall first, so the last window still matches the first. The photos from <a class="text-navy-700 underline" href="/gallery/shiloh-baptist-church/">Shiloh Baptist Church</a> show plain windows turned into a set.</p>"""),
            ("BIBLE SCENES IN A CIRCLE", """<p>A full painted scene takes a lot of work. A round scene in the middle of a simpler window still tells the story, and the rest of the glass can stay light.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-arched-medallion.jpg" alt="Arched stained glass window with a round painted scene of Christ kneeling in prayer" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:3/4;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">Christ in prayer, with pale glass around the scene</figcaption></figure>"""),
            ("SYMBOLS IN PLACE OF PICTURES", """<p>A cross, a dove, a crown or grapes on a vine can say a good deal with no painted faces. Symbols also suit a small opening, where a whole scene would be hard to make out. See <a class="text-navy-700 underline" href="/churches/window-symbols/">what the symbols mean</a>.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-paired-rose-medallion.jpg" alt="Pair of stained glass windows with round cross medallions and small gold crosses at the base" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">Round crosses at the top and small gold ones below</figcaption></figure>"""),
            ("MODERN CHURCH STAINED GLASS", """<p>Modern windows lean on shape and color more than pictures. Bands of one color, rays from a corner or a loose cross made of straight lines all work in a newer building with plain walls.</p>
<p class="mt-3">Glass can be clear, too. Textured and beveled pieces catch the light and blur the parking lot without changing the color of the room. The panel below is not from a church, but a chapel or an entry hall could use the same idea.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/custom-modern-abstract.jpg" alt="Modern leaded glass panel with circles, bars and several clear textures" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:3/4;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">Circles and bars in clear textured glass</figcaption></figure>"""),
            ("BAPTIST, CATHOLIC, METHODIST AND OTHER CHURCHES", """<p>There is no one rule, and two churches of the same kind can be very different. In general, Catholic, Episcopal and Lutheran churches are more likely to show Mary, the saints or the sacraments. Many Baptist churches keep to a cross, a dove, an open Bible or scenes from the life of Jesus.</p>
<p class="mt-3">If you would like your denomination's emblem in the glass, find out first whether it has rules for using it.</p>"""),
            ("HOW MUCH LIGHT DO YOU WANT?", """<p>Deep reds and blues make a room darker. Pale and streaked glass lets more daylight in. Stand in the sanctuary on a Sunday morning and again in the late afternoon, and notice where the sun lands and whether anyone is squinting.</p>
<p class="mt-3">A common answer is strong color in the border and the middle, with lighter glass around them.</p>"""),
            ("HELPING A COMMITTEE AGREE", """<ul class="list-disc pl-5 space-y-2"><li>Ask each person to bring two photos of windows they like and one they do not</li><li>Pick the verse, symbol or subject before the colors</li><li>Decide who has the last word</li><li>Look at the drawing from as far away as the back pew</li><li>Check that names, dates and verses are spelled right before anything is made</li></ul>"""),
        ],
        "faqs": [
            ("Do Protestant churches have stained glass windows?", "Many do. Some show Bible scenes, and others use a cross, a symbol or plain colored glass."),
            ("Can we bring our own drawing or idea?", "Yes. A sketch, a photo of a window you like or just a verse is enough to start the conversation. Send it with a photo of the opening."),
            ("Can a new window match the old ones?", "It can be drawn to go with them, using the same border, layout and main colors. An exact match to old glass is not always available."),
            ("What does a church window cost?", "We do not have a set price. Size, the number of pieces and any painting all change it. See <a class=\"underline\" href=\"/guides/stained-glass-window-cost/\">what changes the cost of a new window</a>. Estimates are free."),
        ],
        "sources": [],
        "cta": ("HAVE AN IDEA IN MIND?", "Send a photo of the opening and anything you like the look of. Estimates are free."),
    },
    "memorial-windows": {
        "published": "2026-12-26",
        "card": ("Memorial Windows", "What to write on one, where the name goes, and what to do with an old one."),
        "title": "Memorial Stained Glass Windows for Churches | Lanier",
        "description": "Planning a memorial stained glass window for a church: wording for the inscription, choosing a design, church approval, and saving an old one.",
        "h1": ("MEMORIAL WINDOWS", "stained glass given in someone's memory"),
        "intro": "A memorial window keeps a name in the church long after the people who knew it are gone. It can be a new window, or a name added when an old one is rebuilt.",
        "lead": "For a brand new one, see <a class=\"text-navy-700 underline\" href=\"/services/new-church-windows/\">new stained glass windows for churches</a>.",
        "scripts": True,
        "sections": [
            ("WHAT TO WRITE ON A MEMORIAL WINDOW", """<p>Shorter is better. The lettering is small, and people read it from a pew or from the aisle. These are common ways to word it:</p>
<ul class="mt-3 list-disc pl-5 space-y-2"><li>In loving memory of [name]</li><li>In memory of [name], [year] to [year]</li><li>To the glory of God and in memory of [name]</li><li>Given by the family of [name]</li><li>In honor of [name], for a person who is still living</li><li>In memory of those who served, for a group</li></ul>
<p class="mt-3">Have two people check the spelling and the dates before the glass is made. A verse can go in too, or just the reference if there is no room for the words.</p>"""),
            ("WHERE THE NAME GOES", """<p>Usually along the bottom, on a strip or a small plate of glass that is part of the design. That keeps it readable without pulling the eye away from the picture.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/historic-arched-julia-brown.jpg" alt="Arched stained glass window with a round Nativity scene and a small line of lettering near the bottom" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:3/4;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">A memorial window. The names are on the strip near the bottom</figcaption></figure>"""),
            ("CHOOSING A DESIGN", """<p>Start with the person. A favorite verse, the work they did in the church or the hymn everyone connects with them gives you more to go on than a catalog does.</p>
<p class="mt-3">A crown and cross is a frequent choice for a memorial. So are a dove, a lamb, a lily, or Christ praying in the garden. We explain these in <a class="text-navy-700 underline" href="/churches/window-symbols/">what the symbols mean</a>.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-arched-cross-crown.jpg" alt="Pointed stained glass window with a crown and cross in a round scene" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">A crown and cross</figcaption></figure>"""),
            ("MAKE IT FIT THE OTHER WINDOWS", """<p>One new window next to older ones should look like it belongs. Match the border, the main colors and the height of the picture. If the church hopes to fill the rest of the wall later, plan the whole wall now, even if only one window is made this year. Each one can then carry a different name.</p>"""),
            ("BEFORE THE CHURCH SAYS YES", """<p>A window becomes part of the building, so the family and the church should agree on a few things in writing:</p>
<ul class="mt-3 list-disc pl-5 space-y-2"><li>Who approves the design and the wording</li><li>Which opening it goes in</li><li>Who pays for the window, the installation and later repairs</li><li>What happens to it if the church moves, builds or closes</li><li>Whether a historic building needs permission before anything changes</li></ul>"""),
            ("CARING FOR AN OLD MEMORIAL WINDOW", """<p>Take a clear photo of the lettering now, while it can still be read. Names are often painted on, and old paint can come off with cleaning. Read <a class="text-navy-700 underline" href="/guides/cleaning-stained-glass/">how to clean stained glass</a> before anyone wipes it.</p>
<p class="mt-3">Write down what the church knows about the family. The date on a plaque is not always the age of the window. The National Park Service notes that windows were often put in before a donor was found.</p>
<p class="mt-3">If the glass is cracked or the panel has bowed, the lettering and painted pieces can often be kept while the lead around them is replaced. More on <a class="text-navy-700 underline" href="/services/church-restoration/">church window repair</a>.</p>"""),
            ("WHEN A CHURCH CLOSES, MOVES OR BURNS", """<p>A memorial window does not have to be lost with the building. One of our customers had a window from a family church that burned down. It came out of the fire in three damaged pieces. We repaired it and cut it down from about 4 by 8 feet, so it would fit in the customer's home office.</p>
<p class="mt-3">If a building is about to be sold or torn down, ask who owns the windows, take photos, and do not pull them out yourself. Send us the photos first. Our guide to <a class="text-navy-700 underline" href="/guides/old-stained-glass-windows/">old stained glass windows</a> covers hanging, framing and fitting one somewhere new.</p>"""),
        ],
        "faqs": [
            ("How much does a memorial window cost?", "It depends on the size, the detail and how high the opening is. We do not have a set price. Send a photo of the opening and the rough size, and the estimate is free."),
            ("Can a name be added to a window we already have?", "Sometimes. It is simplest when the window is already coming apart for repair, because one plain piece near the bottom can be replaced with a lettered one."),
            ("Can several families share one window?", "Yes. The names can go on one strip, or each family can take one window in a matching set."),
            ("Can a memorial window go in a home?", "Yes. A smaller panel can hang in a window or be built into one. See <a class=\"underline\" href=\"/services/custom-design/\">custom stained glass</a>."),
        ],
        "sources": [BRIEF_33],
        "cta": ("PLANNING A MEMORIAL?", "Tell us the name, the verse or the idea you have in mind, and send a photo of the opening."),
    },
    "inspection-checklist": {
        "photo": ("church-sanctuary-arched-pair", "Two arched stained glass windows and an arched transom above church pews"),
        "card": ("Window Checklist", "A yearly walk-around for a trustee or building committee, with no ladder needed."),
        "title": "Church Stained Glass Inspection Checklist | Lanier Stained Glass",
        "description": "A yearly checklist for church stained glass: bowing, cracks, loose lead, leaks and frames. What to photograph and when to call someone.",
        "h1": ("WINDOW CHECKLIST", "a yearly look at your church's stained glass"),
        "intro": "One person with a phone can do this from the floor. The National Park Service suggests that someone at the building looks over the windows every year, and that a specialist looks every three to five years.",
        "lead": "If you find damage, our page on <a class=\"text-navy-700 underline\" href=\"/services/church-restoration/\">church stained glass repair</a> explains what can be fixed and what to send us.",
        "sections": [
            ("BEFORE YOU START", """<ul class="list-disc pl-5 space-y-2"><li>Pick a bright day</li><li>Give every window a number and mark it on a simple floor plan</li><li>Use the same numbers every year</li><li>Stay on the floor. Do not lean on a window or press on a bulge</li></ul>"""),
            ("FROM INSIDE", """<ul class="list-disc pl-5 space-y-2"><li>Look along the window from the side. Is it flat, or does it belly in or out?</li><li>Cracked, missing or slipped pieces</li><li>Thin lines of daylight where the glass meets the lead</li><li>Rattling when a door shuts or the wind blows</li><li>White powder on the lead</li><li>Paint that is flaking from faces or lettering</li><li>Water stains on the sill or the wall below</li></ul>"""),
            ("FROM OUTSIDE", """<ul class="list-disc pl-5 space-y-2"><li>Soft or peeling wood, rusted metal, or missing mortar around the frame</li><li>Covers that are cracked, yellow or cloudy</li><li>Fog, drops or dirt between a cover and the stained glass</li><li>Branches or sprinklers that reach the window</li></ul>
<p class="mt-3">If your windows have covers, read our page on <a class="text-navy-700 underline" href="/churches/protective-glazing/">protective covers</a> too.</p>"""),
            ("TAKE THE SAME PHOTOS EVERY YEAR", """<p>Take one straight-on photo of each window and one from the side. Put the window number and the date in the file name. Two photos a year apart will show movement that nobody would notice from week to week. They also help with insurance and grant applications.</p>"""),
            ("WHEN TO CALL SOMEONE", """<ul class="list-disc pl-5 space-y-2"><li><strong>Now:</strong> glass that is loose or falling, or a panel that moves when touched. Keep people out from under it</li><li><strong>Soon:</strong> a bulge of more than about an inch and a half, new cracks, or water coming in</li><li><strong>Keep watching:</strong> a slight, steady curve in an old window with no cracks</li></ul>"""),
        ],
        "faqs": [
            ("Why is our stained glass window leaking?", "Water can come in around the frame, or between the glass and the lead once the old sealing putty has dried out. The National Park Service says a leaded window cannot be properly sealed while it is still in place, so it has to come out for that. Check the frame and any outside cover first."),
            ("Who should do the yearly check?", "Anyone careful who knows the building, such as a trustee or custodian. Having the same person do it each year makes changes easier to spot."),
            ("Can you look at our photos?", "Yes. Send the straight-on and side photos with the window numbers. Estimates are free."),
        ],
        "sources": [NPS_CARE, BRIEF_33],
        "cta": ("FOUND SOMETHING?", "Send the photos with your window numbers, and tell us where the church is."),
    },
    "choosing-a-studio": {
        "photo": ("church-installation-progress", "Church hall with stained glass windows in place and building materials on the floor"),
        "card": ("Choosing a Studio", "What to ask any stained glass studio, including us, before you sign."),
        "title": "How to Choose a Church Stained Glass Company | Lanier",
        "description": "Questions a church should ask before hiring a stained glass company: references, written scope, insurance, lead safety and who covers the openings.",
        "h1": ("CHOOSING A STUDIO", "questions to ask before you hire anyone"),
        "intro": "Church windows are hard to replace, so take your time. These questions are fair to ask any stained glass company or restoration contractor, including us.",
        "lead": "To see what we do, read about our <a class=\"text-navy-700 underline\" href=\"/services/church-restoration/\">church window repair and restoration</a> and <a class=\"text-navy-700 underline\" href=\"/services/new-church-windows/\">new church windows</a>.",
        "sections": [
            ("ABOUT THEIR WORK", """<ul class="list-disc pl-5 space-y-2"><li>Can we see church windows you have worked on, and talk to someone there?</li><li>Who will do the work, and where?</li><li>Have you worked on windows of this age, or with painted glass?</li></ul>
<p class="mt-3">The National Park Service suggests getting at least three bids and checking references. It also recommends firms accredited by the Stained Glass Association of America. Ask about that, and check references whatever the answer.</p>"""),
            ("ABOUT YOUR WINDOWS", """<ul class="list-disc pl-5 space-y-2"><li>Which windows need work now, and which can wait?</li><li>Can it be repaired in place, or does it have to come out? Why?</li><li>How much of the original glass will be kept?</li><li>What will you do if a piece cannot be matched?</li></ul>
<p class="mt-3">Be careful with anyone who wants to take out every window without explaining why. The Park Service's advice is that the less done to old stained glass, the better.</p>"""),
            ("WHAT SHOULD BE IN WRITING", """<ul class="list-disc pl-5 space-y-2"><li>What will be done to each window, listed one by one</li><li>The price for each part, and what could change it</li><li>Who is insured, for what, and whether that covers glass in transit</li><li>How the openings will be closed and kept dry while windows are out</li><li>How lead dust will be handled</li><li>Before and after photos for the church's records</li></ul>"""),
            ("COMPARING BIDS", """<p>Put them side by side, window by window. If one is much lower, look for what is missing. It may leave out new lead, frame repairs, scaffolding or putting the windows back.</p>"""),
        ],
        "faqs": [
            ("Does the lowest bid ever make sense?", "It can, if it covers the same work. Compare the written list for each window before you compare the totals."),
            ("Do we need three bids for a small repair?", "Probably not for one cracked piece. For a full set of windows, or a grant application, it is worth the time."),
        ],
        "sources": [NPS_CARE, BRIEF_33],
        "cta": ("ASK US THESE QUESTIONS", "Call, or send photos of the windows and the town the church is in."),
    },
}
