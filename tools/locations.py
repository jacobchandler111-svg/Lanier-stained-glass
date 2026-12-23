"""Service-area data for the location pages.

Facts only. Drive times:
- Nearby towns: Google Maps directions from 5221 Palmero Ct, Buford, Dec 23, 2026 (fastest route shown).
- State cities: road miles from OSRM; minutes are OSRM estimates scaled by 0.89 to match Google Maps
  (checked against Google for Chattanooga, Charlotte, Birmingham, Jacksonville, Nashville, Orlando and
  Greenville SC, where the Google figure is used as is). Pages say "about" and round.
Service radius (about an eight-hour drive: GA, FL, NC, SC, AL, TN) is from Jacob, Dec 23, 2026.

Each page has its own subject so the set does not read as one page with the town name swapped.
Customer jobs come from public reviews that do not give a town: never imply the job was in that town.
"""

PHONE = '<a class="underline" href="tel:+16787761325">(678) 776-1325</a>'
EMAIL = '<a class="underline" href="mailto:LanierStainedGlass@gmail.com">LanierStainedGlass@gmail.com</a>'

TOWNS = [
    {
        "slug": "buford-ga", "name": "Buford", "minutes": 0, "miles": 0, "route": "", "home": True,
        "title": "Stained Glass Studio in Buford, GA | Lanier Stained Glass",
        "h1": "STAINED GLASS STUDIO",
        "summary": "Ricky Dorsey's stained glass studio in Buford, GA. Church windows, repairs and custom leaded glass. Visits by appointment.",
        "feature": ["church-restoration", "residential-repair", "custom-design"],
        "note": "Lanier Stained Glass is Ricky Dorsey's studio on Palmero Court in Buford. New windows, repairs and church restoration all start here.",
        "focus_title": "VISITING THE STUDIO",
        "focus": ["Visits are by appointment, so call first.",
                  "Bring or send a photo of the window, a rough width and height, and a close-up of any damage. If you are planning something new, bring pictures of glass you like.",
                  "Customers rate us 4.9 out of 5 from 84 reviews on HomeAdvisor and 5.0 from 3 reviews on Google, as of December 2026."],
        "faqs": [("Do I have to come to the studio?", f"No. You can start by phone or by emailing photos to {EMAIL}."),
                 ("Do you only work in Buford?", "No. We take on work within about an eight-hour drive, which covers Georgia and parts of five nearby states. See the <a class=\"underline\" href=\"/locations/\">service area</a>.")],
    },
    {
        "slug": "flowery-branch-ga", "name": "Flowery Branch", "minutes": 11, "miles": 5.2, "route": "GA-13 N",
        "title": "Stained Glass Lamp and Panel Repair in Flowery Branch, GA",
        "h1": "LAMP AND PANEL REPAIR",
        "summary": "Repair for stained glass lamps, hanging panels and windows near Flowery Branch, GA.",
        "feature": ["residential-repair", "stained-leaded-glass", "custom-design"],
        "note": "Flowery Branch is a short run up GA-13 from the studio, which makes small repairs easy to arrange.",
        "focus_title": "LAMPS AND SMALL PANELS",
        "focus": ["Most stained glass lamps are put together with copper foil. Each piece is wrapped in thin copper tape and soldered to the next one. When a piece breaks, it can usually be taken out and replaced without rebuilding the shade.",
                  "One customer had us replace a broken panel in a lamp their mother had made.",
                  "Do not throw the broken pieces away. They help with matching the color and the shape."],
        "faqs": [("Do you repair Tiffany-style lamps?", f"Yes. Email a photo of the whole lamp and a close-up of the break to {EMAIL}."),
                 ("Can you match the old glass?", "Often we can get close. An exact match is not always available for older glass.")],
    },
    {
        "slug": "sugar-hill-ga", "name": "Sugar Hill", "minutes": 14, "miles": 7.2, "route": "Peachtree Industrial Blvd",
        "title": "Leaded Glass Doors in Sugar Hill, GA | Lanier Stained Glass",
        "h1": "LEADED GLASS DOORS",
        "summary": "Leaded glass for front doors, sidelights and transoms in Sugar Hill, GA, new or repaired.",
        "feature": ["stained-leaded-glass", "residential-repair", "custom-design"],
        "note": "We make and repair leaded glass for front doors, sidelights and transoms. Sugar Hill is just down Peachtree Industrial Blvd from the studio.",
        "focus_title": "FRONT DOORS AND SIDELIGHTS",
        "focus": ["A leaded panel can go in the door, in the narrow windows beside it, in the transom above, or in all of them as one design.",
                  "Think about privacy early. Textured glass lets in light and blurs the view. Bevels catch the light but stay mostly see-through.",
                  "One customer had us repair a cracked glass insert in a front door, so a crack does not always mean a new door."],
        "faqs": [("Can you repair the glass without replacing the door?", "Often, yes. It depends on how the panel is held in. A photo of the door from both sides helps."),
                 ("What do you need to price a new panel?", "The visible width and height of each opening, a photo of the door, and an idea of the style you like.")],
    },
    {
        "slug": "suwanee-ga", "name": "Suwanee", "minutes": 20, "miles": 13.8, "route": "I-985 S",
        "title": "Custom Stained Glass in Suwanee, GA | Lanier Stained Glass",
        "h1": "CUSTOM STAINED GLASS",
        "summary": "Custom stained glass windows and panels for homes in Suwanee, GA, from design to installation.",
        "feature": ["custom-design", "stained-leaded-glass", "new-church-windows"],
        "note": "If you have a window in mind for your home, we can work it out with you, from the design to the installation.",
        "focus_title": "PLANNING A CUSTOM WINDOW",
        "focus": ["Start with the opening and the light. A window that gets strong afternoon sun looks different from one on the shaded side of the house.",
                  "Then decide how much color you want. Several windows in our gallery use only clear glass, with the pattern made by the lead and the textures.",
                  "Bathrooms, stairwells and front entries are common places for it, because they need daylight and some privacy."],
        "faqs": [("Can you work from a picture I found?", "Yes, a picture is a good way to show us the style. We work out a design for your opening from there."),
                 ("Can a panel hang in front of a window I already have?", "Yes. A framed panel can hang inside an existing window, which leaves the window itself alone.")],
    },
    {
        "slug": "gainesville-ga", "name": "Gainesville", "minutes": 25, "miles": 15.9, "route": "I-985 N",
        "title": "Church Window Repair in Gainesville, GA | Lanier Stained Glass",
        "h1": "CHURCH WINDOW REPAIR",
        "summary": "Church stained glass repair and restoration in Gainesville, GA and Hall County.",
        "feature": ["church-restoration", "new-church-windows", "residential-repair"],
        "note": "We take on church window repair and restoration in Gainesville and around Hall County. The studio is about 25 minutes south on I-985.",
        "focus_title": "A QUICK CHECK FOR YOUR SANCTUARY",
        "focus": ["Stand to the side of each window and look along it. A panel that bulges toward you or away from you is starting to move.",
                  "Listen on a windy day. Glass that rattles has lost the cement that holds it tight in the lead.",
                  "Look at the sill for water stains, bits of dry cement or slivers of glass. Then photograph anything you find and send it to us."],
        "faqs": [("Do you make new church windows too?", "Yes. See <a class=\"underline\" href=\"/services/new-church-windows/\">new church windows</a>."),
                 ("Is this Gainesville, Florida?", "No, this page is for Gainesville, Georgia. We also take on work in Florida, as far as about Orlando and Tampa. See our <a class=\"underline\" href=\"/locations/florida/\">Florida page</a>.")],
    },
    {
        "slug": "lawrenceville-ga", "name": "Lawrenceville", "minutes": 37, "miles": 23.6, "route": "I-985 S",
        "title": "Stained Glass Window Repair in Lawrenceville, GA",
        "h1": "STAINED GLASS WINDOW REPAIR",
        "summary": "Repair for cracked, sagging or leaking stained and leaded glass windows in Lawrenceville, GA.",
        "feature": ["residential-repair", "church-restoration", "historic-window-restoration"],
        "note": "Cracked pieces, sagging lead and broken solder can usually be fixed without replacing the whole window.",
        "focus_title": "REPAIR IT OR REPLACE IT?",
        "focus": ["If a few pieces are cracked and the panel is still flat, repair usually makes sense. One customer had us repair four broken pieces in a leaded bathroom window.",
                  "If the whole panel is sagging or the lead has split in several places, it may need to be rebuilt. The original glass can often be used again.",
                  "Tape over a crack to hold it, and do not push on a panel that bulges."],
        "faqs": [("Does the window have to come out?", "That depends on the damage. Small repairs can sometimes be done in place. A bowed panel normally has to come out."),
                 ("What does a repair cost?", f"It depends on the size, how many pieces are broken and how easy the panel is to remove. Estimates are free. Call {PHONE}.")],
    },
    {
        "slug": "atlanta-ga", "name": "Atlanta", "minutes": 60, "miles": 41, "route": "I-85 S",
        "title": "Stained Glass Repair and Restoration in Atlanta, GA",
        "h1": "STAINED GLASS REPAIR AND RESTORATION",
        "summary": "Stained glass repair and restoration for churches and older homes in Atlanta, GA.",
        "feature": ["church-restoration", "historic-window-restoration", "residential-repair"],
        "note": "We take on stained and leaded glass work for churches and older homes in Atlanta. The studio is about 41 miles up I-85.",
        "focus_title": "REPAIR OR RESTORATION?",
        "focus": ["A repair fixes one problem, like a cracked piece or a broken solder joint. The rest of the window stays as it is.",
                  "Restoration deals with the whole window. It can mean taking the panel apart, cleaning the glass and putting it back together with new lead. In 2024 we restored the windows at <a class=\"underline\" href=\"/gallery/rock-springs-church/\">Rock Springs Church</a> in Elberton.",
                  "A lot of old glass does not need restoring yet. Photos of each window help us tell you which kind of job it is."],
        "faqs": [("My house is in a historic district. Do I need approval?", "You might. Local historic districts can have rules about changes to the outside of a house, so check with the city before work starts."),
                 ("Do you work inside the Perimeter?", "Yes, all over Atlanta. Tell us about parking and access when you call.")],
    },
]

HOME_NOTE = "We also make and repair stained glass for homes. For a small repair a long way from Buford, call first and we will tell you whether the trip makes sense."


def register_faq(office):
    return ("Our church is on the National Register. Does that change anything?",
            "Being listed does not normally limit what a church does with its own money. Grants and local historic districts can add rules, though. "
            f"The state office to ask is the {office}.")


# States: cities as (name, road miles, minutes), shortest drive first.
STATES = [
    {
        "slug": "georgia", "name": "Georgia", "abbr": "GA",
        "cities": [("Atlanta", 41, 60), ("Athens", 45, 61), ("Carlton", 63, 85), ("Elberton", 74, 93),
                   ("Rome", 98, 109), ("Dalton", 117, 121), ("Macon", 121, 125), ("Columbus", 149, 154),
                   ("Augusta", 137, 162), ("Albany", 219, 224), ("Valdosta", 265, 263), ("Savannah", 285, 284),
                   ("Brunswick", 312, 338)],
        "lead": "Georgia is home. The studio is in Buford, and the whole state is within about six hours, from the mountains to the coast.",
        "second": "We restore and repair church windows, make new ones, and build and fix leaded glass for homes.",
        "projects": True,
        "focus_title": "WORK CLOSE TO HOME",
        "focus": ["Around Buford and North Georgia we take on small jobs as well as large ones, from one cracked piece in a front door to a whole sanctuary.",
                  "For churches farther south, it saves a trip if you photograph every window first. We can then talk through which ones need work."],
        "faqs": [("How far do you travel in Georgia?", "Anywhere in the state. Atlanta is about an hour from our Buford studio, Macon about two hours, and Savannah a little under five."),
                 ("Are there grants for church windows in Georgia?", "There are a few. We keep a short list with dates on our <a class=\"underline\" href=\"/churches/grants/\">grants page</a>."),
                 register_faq("Georgia Historic Preservation Division, part of the Department of Community Affairs")],
    },
    {
        "slug": "tennessee", "name": "Tennessee", "abbr": "TN",
        "cities": [("Chattanooga", 146, 151), ("Cleveland", 116, 156), ("Knoxville", 184, 231),
                   ("Murfreesboro", 245, 249), ("Johnson City", 218, 250), ("Nashville", 277, 281),
                   ("Clarksville", 322, 328), ("Jackson", 400, 399), ("Memphis", 423, 423)],
        "lead": "Chattanooga and Cleveland are about two and a half hours from our studio in Buford, Georgia. Knoxville is about four, and Nashville a little more.",
        "second": "We repair and restore church windows in Tennessee, and we make new ones.",
        "focus_title": "IF A WINDOW IS BOWING",
        "focus": ["Bowing is one of the most common problems in older church windows. The lead gets weak, the panel starts to sag, and pieces crack as it moves.",
                  "A slight curve can be left alone and watched. Once a bulge passes about an inch and a half, the usual advice is to take the panel out and flatten it. Our <a class=\"underline\" href=\"/churches/restoration-cost/\">cost guide</a> explains what that involves."],
        "faqs": [("Do you travel to Tennessee?", "Yes. Chattanooga, Cleveland and Knoxville are the shortest trips. Memphis is about seven hours and still inside our range."),
                 register_faq("Tennessee Historical Commission")],
    },
    {
        "slug": "south-carolina", "name": "South Carolina", "abbr": "SC",
        "cities": [("Anderson", 87, 101), ("Clemson", 90, 102), ("Greenville", 112, 124), ("Spartanburg", 138, 155),
                   ("Aiken", 161, 182), ("Columbia", 200, 217), ("Rock Hill", 201, 218), ("Florence", 278, 295),
                   ("Beaufort", 255, 313), ("Charleston", 310, 327), ("Myrtle Beach", 345, 378)],
        "lead": "The Upstate is one of our shortest trips out of Georgia. Anderson and Clemson are under two hours up I-85, and Greenville is about two.",
        "second": "We restore, repair and build church windows across South Carolina, from the Upstate to the coast.",
        "focus_title": "A PROJECT JUST ACROSS THE LINE",
        "focus": ["In 2024 we restored the windows at <a class=\"underline\" href=\"/gallery/rock-springs-church/\">Rock Springs Church</a> in Elberton, Georgia, a short drive from the South Carolina line. The sanctuary there dates to the early 1900s.",
                  "If your church has windows of that age, start with photos taken from inside in daylight, plus a close-up of any names or dates in the glass."],
        "faqs": [("Do you work in Charleston and on the coast?", "Yes. Charleston and Myrtle Beach are about five and a half to six and a half hours from the studio, so we plan those trips around the whole job."),
                 register_faq("South Carolina Department of Archives and History")],
    },
    {
        "slug": "north-carolina", "name": "North Carolina", "abbr": "NC",
        "cities": [("Franklin", 91, 108), ("Murphy", 93, 111), ("Asheville", 159, 188), ("Hickory", 224, 239),
                   ("Charlotte", 211, 240), ("Winston-Salem", 285, 301), ("Greensboro", 298, 312),
                   ("Durham", 348, 365), ("Fayetteville", 360, 375), ("Raleigh", 371, 392), ("Wilmington", 402, 422)],
        "lead": "Franklin and Murphy are about two hours from our studio in Buford, Georgia. Asheville is about three, and Charlotte about four.",
        "second": "We make new church windows as well as restoring old ones, and we travel across North Carolina for both.",
        "focus_title": "PLANNING A NEW SANCTUARY",
        "focus": ["If your church is building or remodeling, bring up the windows early. The size of the openings, the direction they face and the frames all affect the glass.",
                  "You do not have to do every window at once. Some churches start with one behind the baptistry or pulpit and add others later. See <a class=\"underline\" href=\"/services/new-church-windows/\">new church windows</a>."],
        "faqs": [("Do you travel as far as Raleigh and Wilmington?", "Yes. Raleigh is about six and a half hours from Buford and Wilmington about seven."),
                 register_faq("North Carolina State Historic Preservation Office")],
    },
    {
        "slug": "alabama", "name": "Alabama", "abbr": "AL",
        "cities": [("Anniston", 132, 138), ("Auburn", 149, 155), ("Gadsden", 161, 170), ("Birmingham", 188, 204),
                   ("Montgomery", 202, 204), ("Huntsville", 208, 240), ("Tuscaloosa", 245, 244), ("Dothan", 247, 263),
                   ("Florence", 302, 313), ("Mobile", 369, 364)],
        "lead": "Birmingham and Montgomery are each about three and a half hours from our studio in Buford, Georgia. Anniston and Auburn are closer.",
        "second": "We take on church window restoration, repairs and new windows across Alabama.",
        "focus_title": "MEMORIAL WINDOWS",
        "focus": ["Many church windows carry the name of a family or a member. Before any work starts, photograph the lettering and write down what the church knows about it.",
                  "A memorial window can sometimes be moved or resized when a building changes. We cut down one from a church that burned so it would fit a customer's home office."],
        "faqs": [("Do you travel to Mobile and Huntsville?", "Yes. Huntsville is about four hours from the studio and Mobile about six."),
                 register_faq("Alabama Historical Commission")],
    },
    {
        "slug": "florida", "name": "Florida", "abbr": "FL",
        "cities": [("Lake City", 324, 319), ("Tallahassee", 297, 327), ("Jacksonville", 382, 359),
                   ("Panama City", 329, 360), ("Gainesville", 367, 366), ("Pensacola", 365, 375), ("Ocala", 401, 392),
                   ("St. Augustine", 421, 417), ("Orlando", 475, 442), ("Daytona Beach", 470, 467), ("Tampa", 492, 480)],
        "lead": "Florida is the far edge of the area we cover. Tallahassee, Jacksonville and Pensacola are about five and a half to six hours from Buford, and Orlando and Tampa are about seven and a half to eight.",
        "second": "We travel to Florida for church restoration, repairs and new windows. South Florida is past our usual range, so call first if you are south of Tampa.",
        "focus_title": "HEAT, HUMIDITY AND COVERS",
        "focus": ["Heat and damp are hard on a window that has a sealed cover over the outside. Moisture collects in the space between the two and stays there.",
                  "If you see fog or drops behind the cover, have it looked at. Our page on <a class=\"underline\" href=\"/churches/protective-glazing/\">protective covers</a> lists what to check."],
        "faqs": [("How far into Florida do you go?", "As far as about Orlando, Daytona Beach and Tampa. Call us if you are farther south."),
                 register_faq("Florida Division of Historical Resources")],
    },
]
