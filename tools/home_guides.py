"""Copy for /guides/: general stained glass questions people search for.

Sources (read Dec 23, 2026):
- NPS, Preservation Matters: Stained Glass: https://www.nps.gov/articles/000/stained-glass.htm
- NPS Preservation Brief 33
Repair methods are described as methods in general, not as what Lanier Stained Glass will do on a job,
until Ricky confirms how he works. No prices.
"""
from churches import BRIEF_33, NPS_CARE

# Read Dec 23, 2026. Neither page says whether a leaded window in a home is a hazard, so the copy says so.
EPA_LEAD = ("US Environmental Protection Agency, Protect Your Family from Sources of Lead", "https://www.epa.gov/lead/protect-your-family-sources-lead")
CDC_LEAD = ("Centers for Disease Control and Prevention, About Lead Exposure", "https://www.cdc.gov/lead-prevention/about/index.html")

EMAIL = '<a class="underline" href="mailto:LanierStainedGlass@gmail.com">LanierStainedGlass@gmail.com</a>'

HOME_GUIDES = {
    "repair-cracked-stained-glass": {
        "photo": ("leaded-clear-quatrefoil", "Square leaded glass window with a beveled center and an amber border"),
        "card": ("Can It Be Repaired?", "What can be done about a cracked piece, and when the whole panel needs work."),
        "title": "Can Cracked Stained Glass Be Repaired? | Lanier Stained Glass",
        "description": "Yes, most cracked stained and leaded glass can be repaired. How cracks are fixed, when to replace a piece, and what to do with a broken panel today.",
        "h1": ("CAN IT BE REPAIRED?", "cracked and broken stained glass"),
        "intro": "Usually, yes. A stained glass panel is made of many separate pieces, so one broken piece does not mean the whole panel is lost.",
        "lead": "To have us look at yours, see <a class=\"text-navy-700 underline\" href=\"/services/residential-repair/\">stained glass window repair</a>.",
        "sections": [
            ("WHAT TO DO FIRST", """<ul class="list-disc pl-5 space-y-2"><li>Keep people and pets away from loose glass</li><li>Do not push on a panel that is bulging</li><li>Save every broken piece, even the small ones. They help with the shape and the color match</li><li>Take one photo of the whole panel and one close-up of the break</li><li>Leave household glue and caulk off it. They can make the proper repair harder</li></ul>"""),
            ("REPLACING THE PIECE", """<p>The broken piece comes out and a new one is cut to the same shape. This suits plain colored or clear glass that can still be matched. Old glass was made in many colors and textures, so a match can be close without being exact.</p>"""),
            ("KEEPING THE CRACKED PIECE", """<p>Sometimes the original is worth saving, such as a painted face or lettering. The National Park Service describes three ways to do it:</p>
<ul class="mt-3 list-disc pl-5 space-y-2"><li><strong>Copper foil.</strong> Thin copper tape goes along the broken edges and is soldered. It is strong and leaves a fine line</li><li><strong>Silicone.</strong> Easier to undo later, but weaker and sometimes visible</li><li><strong>Epoxy.</strong> Almost invisible, but slow, costly and hard to undo. It also breaks down in sunlight</li></ul>"""),
            ("WHEN IT IS MORE THAN ONE PIECE", """<p>A new crack with no obvious cause can mean the panel is moving. Look along the surface from the side. Bulges, rattling, split lead or broken solder joints point to the lead, and a new piece of glass will not fix that.</p>
<p class="mt-3">The Park Service treats a bulge of more than about an inch and a half as a reason for concern. A panel that far gone usually has to come out to be flattened or rebuilt.</p>"""),
        ],
        "faqs": [
            ("Can I fix cracked stained glass myself?", "A small copper foil piece is a fair project if you already solder. A leaded window is harder, because the lead has to be opened without cracking the pieces beside it. Lead and lead solder also need care, so keep children away and wash your hands."),
            ("Can you match the color of old glass?", "Often closely. An exact match is not always available for older glass."),
            ("What should I send you?", f"One photo of the whole panel, one close-up of the damage, and the rough size. Email them to {EMAIL}."),
        ],
        "sources": [NPS_CARE, BRIEF_33],
        "links": [("residential-repair", "Stained glass repair"), ("door-glass-repair", "Front door glass repair"), ("lamp-repair", "Lamp repair")],
        "cta": ("SEND A PHOTO OF THE BREAK", "One picture of the whole panel and one close-up is a good start. Estimates are free."),
    },
    "old-stained-glass-windows": {
        "published": "2026-12-28",
        "photo": ("historic-arched-julia-brown", "Arched stained glass window with a round Nativity scene and streaked amber glass"),
        "card": ("Old Stained Glass Windows", "How to hang, frame, fit or save an old stained glass window."),
        "title": "What to Do With Old Stained Glass Windows | Lanier",
        "description": "Ideas for old and vintage stained glass windows: how to hang or frame one, fit it to a new opening, use it with double-pane windows, and tell if it needs repair.",
        "h1": ("OLD STAINED GLASS WINDOWS", "how to hang, frame, fit or save one"),
        "intro": "Maybe it came from a family church, an old house or a salvage yard, and now it is leaning against a wall in the garage. An old window can often be used again, even when it is cracked or the wrong size.",
        "lead": "If yours is cracked or sagging, start with <a class=\"text-navy-700 underline\" href=\"/services/residential-repair/\">stained glass repair</a>.",
        "sections": [
            ("CHECK IT BEFORE YOU HANG IT", """<p>Look along the panel from the side. A slight wave is normal in an old window. If it bulges more than about an inch and a half, or moves when you press it gently, it should be repaired before it goes up.</p>
<ul class="mt-3 list-disc pl-5 space-y-2"><li>Look for split lead and broken solder joints, mostly around the edges</li><li>Push a fingernail into the wood frame. Soft wood will not hold a screw</li><li>Photograph any name or mark, often in the lower right corner</li><li>Wash your hands after handling old lead, and keep children away from loose bits</li></ul>
<p class="mt-3">Cracked pieces do not rule it out. See <a class="text-navy-700 underline" href="/guides/repair-cracked-stained-glass/">whether it can be repaired</a>.</p>"""),
            ("HOW TO HANG A STAINED GLASS WINDOW", """<p>Hang it from the frame and never from the lead. Lead is soft, and a loop soldered to the edge of a large panel can pull it apart over time.</p>
<ul class="mt-3 list-disc pl-5 space-y-2"><li>Weigh it first. Stand on a bathroom scale with it and then without it</li><li>Use two hangers, one near each top corner, each rated for more than the full weight</li><li>Screw into a stud, a beam or solid window trim, not only drywall</li><li>Add a small bumper or hook at the bottom so it cannot swing</li></ul>
<p class="mt-3">For a tall or heavy window, a ledge or a pair of brackets under the frame is safer than chain alone.</p>"""),
            ("FRAMING AN OLD PANEL", """<p>A bare panel needs a frame before it is hung or moved much. Wood is the usual choice. The groove has to be deep enough to cover the edge lead, and the panel should sit in it without being squeezed. A big panel may also need a bar across the back.</p>"""),
            ("USING IT WITH DOUBLE-PANE WINDOWS", """<p>You can keep the window you have. The old panel goes on the room side, either hung in front of the glass or set into the trim, and the newer window still keeps out the weather. Leave a little air space between the two so damp is not trapped.</p>"""),
            ("MAKING IT FIT A DIFFERENT OPENING", """<p>If the panel is too small, a wider frame or a border of plain glass can make up the space. If it is too big, it can sometimes be cut down.</p>
<p class="mt-3">One customer had a memorial window from a family church that burned. It came out of the fire in three damaged pieces. We repaired it and cut it down from about 4 by 8 feet, so it would fit in their home office. More on <a class="text-navy-700 underline" href="/services/custom-design/">custom sizes and installation</a>.</p>"""),
            ("OTHER PLACES FOR ONE", """<ul class="list-disc pl-5 space-y-2"><li>Between two rooms, or over an inside doorway</li><li>In a pantry or office door</li><li>In front of a bathroom window that faces the neighbors</li><li>In a church hall or chapel, when a congregation moves and takes its windows along</li></ul>
<p class="mt-3">If the window belonged to a church, read about <a class="text-navy-700 underline" href="/churches/memorial-windows/">saving a memorial window</a>.</p>"""),
            ("MOVING AND STORING IT", """<p>Carry it upright on its edge, with two people if it is large. Lying flat with nothing under it, a leaded panel can fold in the middle. Store it standing up too, somewhere dry, with padding behind it and nothing leaning on it.</p>"""),
        ],
        "faqs": [
            ("How long does stained glass last?", "The glass can last for centuries. The lead wears out first. The National Park Service says lead usually lasts 75 to 200 years, depending on its quality, the design and the weather. After that the same glass can be put back together with new lead."),
            ("Are old stained glass windows valuable?", "Some are. It depends on who made it, its age, its condition and who wants it. A signature helps, so photograph the lower right corner. An appraiser can put a figure on it."),
            ("Can you install a window I already have?", "Often, yes. Send a photo of the window, a photo of the opening and the measurements of both."),
            ("Can I hang one outside?", "It is hard on the lead, the putty and a wood frame. Indoors, or behind other glass, it will stay in better shape."),
            ("Can you still see the design if it is not in a window?", "Colored glass needs light behind it. On a plain wall it looks dark unless a light is placed behind the panel."),
        ],
        "sources": [NPS_CARE, BRIEF_33],
        "links": [("residential-repair", "Stained glass repair"), ("historic-window-restoration", "Stained glass restoration"), ("custom-design", "Custom design and installation")],
        "cta": ("HAVE AN OLD WINDOW?", "Send one photo of the whole panel, one from the side, and the measurements. Estimates are free."),
    },
    "stained-glass-repair-cost": {
        "photo": ("residential-arched-diamond-entry", "Arched front door with leaded glass in the door, sidelights and transom"),
        "card": ("What Repair Costs", "The things that move the price of a repair up or down."),
        "title": "Stained Glass Repair Cost: What Changes It | Lanier Stained Glass",
        "description": "What changes the cost of repairing a stained or leaded glass window, door or lamp, and how to get a useful estimate from photos. Estimates are free.",
        "h1": ("WHAT REPAIR COSTS", "stained glass windows, doors and lamps"),
        "intro": "A repair is priced by the work, not by the size of the crack. Two panels with the same crack can take very different amounts of time.",
        "lead": "What we fix is listed on our <a class=\"text-navy-700 underline\" href=\"/services/residential-repair/\">stained glass repair</a> page.",
        "sections": [
            ("HOW MANY PIECES ARE BROKEN", """<p>One broken piece near the edge is simpler than one in the middle, because there is less to open up to reach it. Several breaks close together can mean rebuilding that part of the panel.</p>"""),
            ("THE KIND OF GLASS", """<p>Clear and common colored glass is easier to replace than streaky, textured or beveled glass. Painted glass takes the most work, since the painting has to be copied onto new glass and fired.</p>"""),
            ("THE LEAD AND SOLDER", """<p>If the lead is sound, the repair can stay small. If it is split, stretched or loose all over, fixing one piece will not last, and it makes more sense to rebuild the panel.</p>"""),
            ("WHERE THE PANEL IS", """<p>A panel you can lift out is simpler than one sealed in a door, set between two panes or high above a stairway. Distance matters too. For one small piece a long way from Buford, the trip can cost more than the repair, and we would rather say so on the phone.</p>"""),
            ("REPAIR OR REPLACE", """<p>For a panel you care about, an older one or one that was made for the opening, repair is usually worth pricing first. For a mass-produced door insert, ask for both. A new insert is sometimes the cheaper answer. More on <a class="text-navy-700 underline" href="/services/door-glass-repair/">front door glass repair</a>.</p>"""),
        ],
        "faqs": [
            ("Can you give me a price over the phone?", "Photos work better. With a picture of the whole panel, a close-up and the rough size, we can tell you what kind of job it is."),
            ("Is there a price per square foot?", "Size is only one part of it. Two panels the same size can be very different jobs if one has a single cracked piece and the other needs all new lead. That is why we ask for photos along with the measurements."),
            ("Do you charge for estimates?", "No. Estimates are free."),
            ("What about church windows?", "Those have their own page. See <a class=\"underline\" href=\"/churches/restoration-cost/\">what church window restoration costs</a>."),
        ],
        "sources": [NPS_CARE, BRIEF_33],
        "links": [("residential-repair", "Stained glass repair"), ("door-glass-repair", "Front door glass repair"), ("lamp-repair", "Lamp repair")],
        "cta": ("GET A FREE ESTIMATE", "Send photos, the rough size and your town."),
    },
    "stained-glass-window-cost": {
        "photo": ("custom-geometric-circles", "Leaded window of clear textured glass with circles and pale amber accents"),
        "card": ("What a New Window Costs", "Why there is no price list, and what makes one window more work than another."),
        "title": "How Much Does a Stained Glass Window Cost? | Lanier",
        "description": "What changes the cost of a new stained or leaded glass window for a home or church, and what to send for a free estimate. No set prices.",
        "h1": ("WHAT A NEW WINDOW COSTS", "stained glass for homes and churches"),
        "intro": "We do not have a price list or a starting price. Each window is made for one opening, so we price it by estimate, and the estimate is free. These are the things that change the number.",
        "lead": "To see how we plan one, read about <a class=\"text-navy-700 underline\" href=\"/services/custom-design/\">custom stained glass windows</a>.",
        "sections": [
            ("HOW MANY PIECES IT HAS", """<p>Every piece of glass is cut, fitted and joined by hand. A pattern of large diamonds goes together faster than a garden scene with hundreds of small leaves, even when both fill the same opening.</p>
<p class="mt-3">This is often the easiest place to save money. Ask for a simpler drawing with bigger pieces, and keep the detail for the part people will look at.</p>"""),
            ("THE SIZE OF THE OPENING", """<p>A bigger window takes more glass and more lead. Past a certain size it is also divided into sections, with bars behind it to hold it flat.</p>"""),
            ("THE GLASS YOU CHOOSE", """<p>Clear textured glass is usually the simpler choice. Some colors cost more to make than others, reds and pinks among them, and handmade sheets cost more than machine-made ones. Beveled pieces are ground and polished along the edges, which adds to the price too.</p>"""),
            ("PAINTED DETAIL", """<p>Faces, hands, folds in clothing and lettering are painted onto the glass and fired in a kiln, sometimes more than once. A window with painted figures takes far more hours than one made only of colored shapes.</p>"""),
            ("THE SHAPE", """<p>Straight sides are simplest. Arches, circles and pointed tops need a careful pattern taken from the opening itself, and more of the glass has to be cut on a curve.</p>"""),
            ("GETTING IT IN PLACE", """<p>A panel that hangs in front of a window you already have is a small job. One that goes into a door, up a stairwell or high in a sanctuary wall takes more time and more equipment. How far you are from Buford matters as well.</p>"""),
            ("FOR A CHURCH", """<p>The number of windows and how alike they are both count. A set that shares one border and changes only the picture in the middle is less drawing than eight separate designs. Some churches do one wall first and the rest later. Our pages on <a class="text-navy-700 underline" href="/services/new-church-windows/">new church windows</a> and <a class="text-navy-700 underline" href="/churches/memorial-windows/">memorial windows</a> go through the planning.</p>"""),
            ("WHAT TO SEND FOR AN ESTIMATE", """<ul class="list-disc pl-5 space-y-2"><li>A photo of the opening, taken straight on</li><li>The width and height of the glass you can see</li><li>One or two pictures of windows you like</li><li>Colors you want, or clear glass only</li><li>The town, and how high off the floor the window is</li></ul>
<p class="mt-3">If you have an amount in mind, say so at the start. It is easier to draw something that fits than to cut a design down afterward.</p>"""),
        ],
        "faqs": [
            ("Is there a price per square foot?", "We do not quote one. Two windows of the same size can be days apart in work if one is plain diamonds and the other has painted figures."),
            ("How much do church stained glass windows cost?", "It depends on the number of windows, their size and how much painting there is. Send photos and rough measurements of each opening and we will work out an estimate for the set."),
            ("Do you have a minimum or a starting price?", "No. Tell us what you want and we will estimate that job. Estimates are free."),
            ("Is leaded glass with no color cheaper?", "It can be, but the pattern matters more than the color. A clear window full of small bevels can be more work than a simple colored one."),
            ("What if I already have a window that needs fixing?", "That is a different kind of job. See <a class=\"underline\" href=\"/guides/stained-glass-repair-cost/\">what repair costs</a>, or <a class=\"underline\" href=\"/churches/restoration-cost/\">what church restoration costs</a>."),
        ],
        "published": "2026-12-27",
        "sources": [],
        "links": [("custom-design", "Custom stained glass"), ("new-church-windows", "New church windows"), ("stained-leaded-glass", "Stained glass doors and leaded glass"), ("bathroom-windows", "Bathroom windows")],
        "cta": ("GET A FREE ESTIMATE", "Send a photo of the opening, its rough size and your town."),
    },
    "cleaning-stained-glass": {
        "photo": ("residential-bathroom-arched-tub", "Arched leaded glass window with two side panels above a bathtub"),
        "card": ("How to Clean It", "Safe ways to clean stained and leaded glass, and what to keep off it."),
        "title": "How to Clean Stained Glass Windows | Lanier Stained Glass",
        "description": "How to clean stained and leaded glass windows and lamps: start with water, why to skip Windex and vinegar, and when to leave old painted glass alone.",
        "h1": ("HOW TO CLEAN IT", "stained and leaded glass windows"),
        "intro": "Most stained glass needs very little cleaning. A dry, soft cloth takes care of dust, and plain water takes care of most of the rest.",
        "lead": "If you find a crack or loose lead while you clean, see <a class=\"text-navy-700 underline\" href=\"/services/residential-repair/\">stained glass repair</a>.",
        "sections": [
            ("LOOK BEFORE YOU WIPE", """<p>Check for loose pieces, split lead, sharp bits of solder that could snag the cloth, and paint that is flaking. If you find any of those, stop. If the panel moves when you touch it, it needs repair before it needs cleaning.</p>"""),
            ("STEP BY STEP", """<ol class="list-decimal pl-5 space-y-2"><li>Dust it with a dry, soft cloth</li><li>Dampen a clean, soft cloth with water. Wet the cloth, not the window</li><li>Work from the top down, a small area at a time</li><li>If water is not enough, add a drop of mild dish soap. The National Park Service names Ivory and Dawn as examples</li><li>Go over it again with clean water so no soap is left behind</li><li>Dry it with a soft cloth, including along the lead</li></ol>"""),
            ("WHAT TO KEEP OFF IT", """<ul class="list-disc pl-5 space-y-2"><li>Scouring pads, wire brushes and gritty cleaners</li><li>Spray aimed straight at the glass, which can run in behind the lead</li><li>Glass cleaners with ammonia in them, which is most of the ones sold for house windows</li><li>Vinegar and other acidic or strong cleaners. The Park Service asks for a neutral cleaner</li><li>Metal polish on the lead</li></ul>
<p class="mt-3">Water left sitting on a window can etch the glass and corrode the metal, so drying matters as much as washing.</p>"""),
            ("CAN YOU USE WINDEX, VINEGAR OR PEROXIDE?", """<ul class="list-disc pl-5 space-y-2"><li><strong>Windex and other window sprays:</strong> no. The Park Service says most household glass cleaners contain ammonia and should not be used on stained or leaded glass</li><li><strong>Vinegar:</strong> no. It is an acid, and the same advice rules out acidic cleaners because they can damage the glass</li><li><strong>Hydrogen peroxide:</strong> the Park Service pages we read do not mention it. We would stay with water and mild soap</li></ul>"""),
            ("PAINTED AND VERY OLD GLASS", """<p>Faces, lettering and folds in clothing are often painted on. Old paint can come off with the dirt. Test one small spot that nobody will notice. If any color comes off on the cloth, leave the window alone and ask someone who works on stained glass.</p>"""),
            ("CHURCH WINDOWS", """<p>Candle and incense smoke can leave a dark film on the inside over the years, and it builds up slowly enough that nobody notices. Cleaning it off can bring back a lot of light. Church glass is often painted, so test first, and leave high windows to someone with the right equipment. Our <a class="text-navy-700 underline" href="/churches/inspection-checklist/">window checklist</a> covers what to look for from the floor.</p>"""),
            ("STAINED GLASS LAMPS", """<ol class="list-decimal pl-5 space-y-2"><li>Unplug the lamp and let the bulb cool</li><li>Dust the shade inside and out with a dry, soft cloth or a soft brush</li><li>Wipe it with a barely damp cloth, and keep water away from the socket and wiring</li><li>Dry it right away</li></ol>
<p class="mt-3">If a piece is loose or the solder has split, stop there. See <a class="text-navy-700 underline" href="/services/lamp-repair/">lamp repair</a>.</p>"""),
            ("LEAD", """<p>The strips between the pieces are lead. Wash your hands afterward, and do not sand or scrape them. A white powder on the lead is corrosion, so leave it alone and have it looked at.</p>"""),
        ],
        "faqs": [
            ("Can I use vinegar on stained glass?", "We would skip it. Vinegar is an acid, and the Park Service recommends a neutral cleaner. Water and a drop of mild soap will handle normal dirt."),
            ("How often should it be cleaned?", "The Park Service suggests a dry wipe about once a month and a light cleaning up to twice a year. Leave heavy cleaning to a professional."),
            ("What do you clean stained glass with?", "Water on a soft cloth, tried first. If that is not enough, add a drop of mild dish soap, then go over it again with clean water and dry it."),
        ],
        "sources": [NPS_CARE, BRIEF_33],
        "links": [("residential-repair", "Stained glass repair"), ("historic-window-restoration", "Historic window restoration"), ("church-restoration", "Church window restoration")],
        "cta": ("FOUND SOMETHING LOOSE?", "Send a photo of it. We will tell you whether it needs work."),
    },
    "stained-glass-vs-leaded-glass": {
        "photo": ("leaded-clear-floral-medallion", "Clear leaded glass panel with a beveled floral center"),
        "card": ("Stained or Leaded?", "What stained, leaded, beveled and textured glass each mean."),
        "title": "What Is Leaded Glass? Stained vs. Leaded | Lanier",
        "description": "What leaded glass is, how it differs from stained, beveled and textured glass, and what the EPA and CDC say about lead at home. In plain words.",
        "h1": ("STAINED OR LEADED?", "what the words mean"),
        "intro": "Stained is about the color of the glass. Leaded is about how the pieces are held together. One window can be both.",
        "sections": [
            ("STAINED GLASS", """<p>Strictly, stained glass is colored glass, or glass with color painted on and fired. In everyday use, people say it for almost any window made of small pieces.</p>"""),
            ("WHAT IS LEADED GLASS?", """<p>Leaded glass is a window or panel built from separate pieces of glass, joined by strips of lead called came. The glass can be colored or completely clear. Many front doors have leaded glass with no color in it at all. See <a class="text-navy-700 underline" href="/services/stained-leaded-glass/">stained glass doors and leaded glass</a>.</p>
<p class="mt-3">The lead is in the strips and in the solder at the joints. Lead crystal, the kind used for drinking glasses, is a different thing.</p>"""),
            ("COPPER FOIL", """<p>Each piece is wrapped in thin copper tape and soldered to the next. The lines can be finer than lead came, so it is common in lamps and small, detailed panels.</p>"""),
            ("BEVELED GLASS", """<p>Clear glass with its edges ground at an angle. The edges bend the light and can throw small rainbows. It is popular in front doors and sidelights.</p>"""),
            ("TEXTURED GLASS", """<p>Glass with a pattern in the surface, such as ripples, seeds or hammering. It lets light through and blurs the view, which makes it useful beside front doors and in <a class="text-navy-700 underline" href="/services/bathroom-windows/">bathroom windows</a>.</p>"""),
            ("TINTED GLASS", """<p>This one usually means something else: car windows, or a film put on plain window glass to cut heat and glare. That is a different trade. If what you want is color in the glass itself, that is stained glass.</p>"""),
            ("IS LEADED GLASS SAFE AT HOME?", """<p>The CDC and the EPA say people are exposed to lead by swallowing it or breathing in its dust, and that young children are most at risk because they put their hands and other things in their mouths. The pages we read do not say whether a leaded window in a house is a risk by itself.</p>
<p class="mt-3">These habits follow from that:</p>
<ul class="mt-3 list-disc pl-5 space-y-2"><li>Do not sand, scrape or cut the lead lines. That is what makes dust</li><li>Keep small children from touching or mouthing the lead</li><li>Wash your hands after handling a leaded panel, and before you eat</li><li>If the lead is crumbling or shedding powder, leave it alone and ask someone who works with it</li></ul>
<p class="mt-3">If you are worried about a child, ask their doctor about a blood lead test.</p>"""),
        ],
        "faqs": [
            ("How can I tell what I have?", "Look at the lines between the pieces. Flat, gray strips of even width are usually lead came. Thin, rounded lines are usually copper foil and solder. If the lines sit on one single sheet of glass, it is an imitation."),
            ("Why is it called leaded glass?", "Because of the lead strips between the pieces. The name says how the panel is put together, not what color it is."),
            ("Which one is stronger?", "It depends more on the size, the design and how it is supported than on the name. Large leaded panels usually have bars behind them to hold them flat."),
            ("Do you work with all of these?", "We make and repair stained, leaded, textured and beveled panels. For window tint or film, call a window tint company."),
        ],
        "sources": [NPS_CARE, BRIEF_33, EPA_LEAD, CDC_LEAD],
        "links": [("stained-leaded-glass", "Stained glass doors and leaded glass"), ("beveled-glass", "Beveled glass repair"), ("colored-textured-glass", "Colored and textured glass"), ("custom-design", "Custom design")],
        "cta": ("NOT SURE WHAT YOU HAVE?", "Send a photo and we will tell you what we can see."),
    },
}
