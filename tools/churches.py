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
        "photo": ("church-arched-medallion", "Arched stained glass window with a round painted scene of Christ in prayer"),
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
        "photo": ("church-paired-rose-medallion", "Pair of stained glass windows with round cross medallions"),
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
        "photo": ("church-sanctuary-pews-three", "Church sanctuary with stained glass windows along a white wall"),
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
    "window-symbols": {
        "card": ("What the Symbols Mean", "Alpha and Omega, the Chi Rho, the crown and cross, and the scenes in our own windows."),
        "title": "Church Stained Glass Symbols and Meanings | Lanier Stained Glass",
        "description": "What common church stained glass symbols mean: Alpha and Omega, Chi Rho, crown and cross, the Nativity and more, with photos of real windows.",
        "h1": ("WHAT THE SYMBOLS MEAN", "church stained glass windows"),
        "intro": "Church windows have always told stories in pictures. These are symbols and scenes from windows in our gallery, and what each one usually stands for.",
        "scripts": True,
        "sections": [
            ("THE CROSS", """<p>The most common symbol of all. An empty cross points to the resurrection as well as the crucifixion. Rays behind it are often read as light or glory.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-cross-sunrise-closeup.jpg" alt="White cross with rays of gold, orange and red" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">A white cross with sun rays</figcaption></figure>"""),
            ("ALPHA AND OMEGA", """<p>The first and last letters of the Greek alphabet. They come from the book of Revelation, where God says, "I am Alpha and Omega." Look for them as a pair, one on each side of a window.</p>"""),
            ("CHI RHO", """<p>It looks like a P with an X through it. It is made from the first two letters of "Christ" in Greek, chi and rho, and it is one of the oldest Christian signs. In the window below it sits at the very top, above the cross, with Alpha on the left and Omega on the right.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-gothic-cathedral-cross.jpg" alt="Gothic window with a cross, Alpha, Omega and a Chi Rho at the top" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">Chi Rho at the top, Alpha and Omega at the sides</figcaption></figure>"""),
            ("CROWN AND CROSS", """<p>The cross stands for suffering in this life, and the crown for the reward after it. It is a frequent choice for memorial windows. The one below also has a green branch, a sign of victory and of life.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-arched-cross-crown.jpg" alt="Crown and cross in a round medallion" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">Crown and cross with a green branch</figcaption></figure>"""),
            ("CHRIST PRAYING IN THE GARDEN", """<p>Jesus kneels in the Garden of Gethsemane on the night before the crucifixion. A beam of light usually falls from above.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-tiffany-christ-medallion.jpg" alt="Round window of Christ in prayer" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">Christ in prayer, in a round window</figcaption></figure>"""),
            ("THE NATIVITY AND THE BAPTISM", """<p>The birth of Jesus and his baptism in the Jordan River are often placed near each other, as the start of his life and the start of his ministry. A small painted circle is enough to tell each story.</p>
<figure class="mt-4 max-w-xs"><img src="/assets/photos/church-paired-arched-red.jpg" alt="Two arched windows with round scenes of the Nativity and the baptism of Jesus" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:1/1;object-fit:cover;" loading="lazy" data-sizes="320px" /><figcaption class="mt-2 text-xs text-lead-900/70">The Nativity on the left, the baptism on the right</figcaption></figure>"""),
            ("COLORS", """<p>Meanings vary from one church to another, but these are common:</p>
<ul class="mt-3 list-disc pl-5 space-y-2"><li><strong>Blue:</strong> heaven, and often Mary</li><li><strong>Red:</strong> sacrifice, and the Holy Spirit</li><li><strong>White:</strong> purity and joy</li><li><strong>Green:</strong> life and growth</li><li><strong>Gold:</strong> glory</li><li><strong>Purple:</strong> royalty, and repentance</li></ul>"""),
            ("CHOOSING SYMBOLS FOR A NEW WINDOW", """<p>Start with what matters to your church: a verse, a ministry, a person being remembered. One clear symbol usually reads better from the back pew than five small ones.</p>"""),
        ],
        "faqs": [
            ("Can one window have more than one symbol?", "Yes. Many have a main symbol in the middle and smaller ones at the top or in the borders."),
            ("Can you copy a symbol from one of our old windows?", "Send a clear photo of it, straight on and in daylight. We can tell you what would be involved."),
        ],
        "sources": [],
        "cta": ("PLANNING A WINDOW?", "Tell us the symbol, verse or name you have in mind, and send a photo of the opening."),
    },
    "inspection-checklist": {
        "photo": ("church-sanctuary-arched-pair", "Two arched stained glass windows and an arched transom above church pews"),
        "card": ("Window Checklist", "A yearly walk-around for a trustee or building committee, with no ladder needed."),
        "title": "Church Stained Glass Inspection Checklist | Lanier Stained Glass",
        "description": "A yearly checklist for church stained glass: bowing, cracks, loose lead, leaks and frames. What to photograph and when to call someone.",
        "h1": ("WINDOW CHECKLIST", "a yearly look at your church's stained glass"),
        "intro": "One person with a phone can do this from the floor. The National Park Service suggests that someone at the building looks over the windows every year, and that a specialist looks every three to five years.",
        "sections": [
            ("BEFORE YOU START", """<ul class="list-disc pl-5 space-y-2"><li>Pick a bright day</li><li>Give every window a number and mark it on a simple floor plan</li><li>Use the same numbers every year</li><li>Stay on the floor. Do not lean on a window or press on a bulge</li></ul>"""),
            ("FROM INSIDE", """<ul class="list-disc pl-5 space-y-2"><li>Look along the window from the side. Is it flat, or does it belly in or out?</li><li>Cracked, missing or slipped pieces</li><li>Thin lines of daylight where the glass meets the lead</li><li>Rattling when a door shuts or the wind blows</li><li>White powder on the lead</li><li>Paint that is flaking from faces or lettering</li><li>Water stains on the sill or the wall below</li></ul>"""),
            ("FROM OUTSIDE", """<ul class="list-disc pl-5 space-y-2"><li>Soft or peeling wood, rusted metal, or missing mortar around the frame</li><li>Covers that are cracked, yellow or cloudy</li><li>Fog, drops or dirt between a cover and the stained glass</li><li>Branches or sprinklers that reach the window</li></ul>
<p class="mt-3">If your windows have covers, read our page on <a class="text-navy-700 underline" href="/churches/protective-glazing/">protective covers</a> too.</p>"""),
            ("TAKE THE SAME PHOTOS EVERY YEAR", """<p>Take one straight-on photo of each window and one from the side. Put the window number and the date in the file name. Two photos a year apart will show movement that nobody would notice from week to week. They also help with insurance and grant applications.</p>"""),
            ("WHEN TO CALL SOMEONE", """<ul class="list-disc pl-5 space-y-2"><li><strong>Now:</strong> glass that is loose or falling, or a panel that moves when touched. Keep people out from under it</li><li><strong>Soon:</strong> a bulge of more than about an inch and a half, new cracks, or water coming in</li><li><strong>Keep watching:</strong> a slight, steady curve in an old window with no cracks</li></ul>"""),
        ],
        "faqs": [
            ("Who should do the yearly check?", "Anyone careful who knows the building, such as a trustee or custodian. Having the same person do it each year makes changes easier to spot."),
            ("Can you look at our photos?", "Yes. Send the straight-on and side photos with the window numbers. Estimates are free."),
        ],
        "sources": [NPS_CARE, BRIEF_33],
        "cta": ("FOUND SOMETHING?", "Send the photos with your window numbers, and tell us where the church is."),
    },
    "choosing-a-studio": {
        "photo": ("church-installation-progress", "Church hall with stained glass windows in place and building materials on the floor"),
        "card": ("Choosing a Studio", "What to ask any stained glass studio, including us, before you sign."),
        "title": "How to Choose a Stained Glass Restoration Studio | Lanier",
        "description": "Questions a church should ask before hiring a stained glass studio: references, written scope, insurance, lead safety and what happens while windows are out.",
        "h1": ("CHOOSING A STUDIO", "questions to ask before you hire anyone"),
        "intro": "Church windows are hard to replace, so take your time. These questions are fair to ask any studio, including us.",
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
