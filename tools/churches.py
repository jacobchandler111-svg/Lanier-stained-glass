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
     "Within about an eight-hour drive of Buford, Georgia. That covers Georgia, Tennessee, the Carolinas, Alabama, and Florida as far as Orlando and Tampa. See our <a class=\"underline\" href=\"/locations/\">service area</a>."),
]

GUIDES = {
    "restoration-cost": {
        "card": ("What Restoration Costs", "What moves the price up or down, and what to have ready before you ask for an estimate."),
        "title": "Church Stained Glass Restoration Cost | Lanier Stained Glass",
        "description": "What changes the cost of church stained glass repair and restoration: the lead, the size, access and how much glass is broken. Free estimates.",
        "h1": ("WHAT RESTORATION COSTS", "church stained glass windows"),
        "intro": "There is no honest flat price for a church window. Two windows the same size can need very different work. These are the things that change the number.",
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
        "card": ("Protective Covers", "When an outside cover helps a stained glass window, and when it does harm."),
        "title": "Protective Glazing for Church Stained Glass | Lanier Stained Glass",
        "description": "Storm windows and covers over church stained glass can protect it or trap heat and moisture. What to check on your building and what to ask.",
        "h1": ("PROTECTIVE COVERS", "storm glazing over stained glass"),
        "intro": "Many churches have clear plastic or glass over the outside of their stained glass. It can stop a rock. Put on badly, it can also shorten the life of the window behind it.",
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
        "card": ("Grants for Church Windows", "Programs that have helped churches pay for this work, with current dates."),
        "title": "Grants for Church Stained Glass Restoration | Lanier Stained Glass",
        "description": "Grant programs that can help historic churches pay for building restoration, with match rules and 2027 dates. Checked December 2026.",
        "h1": ("GRANTS", "for church window restoration"),
        "intro": "Restoring a set of church windows is a big expense for a congregation. These programs fund work on historic church buildings. We do not run them or decide who gets one, so check each program's own page before you plan around it.",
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
}
