"""Photo pages under /gallery/. Each caption says only what can be seen in the photo.

Do not add a church name, a town, a year, or whether a window is new or restored until Ricky confirms it.
"""

GALLERIES = {
    "church-windows": {
        "name": "Church Windows",
        "title": "Church Stained Glass Window Photos | Lanier Stained Glass",
        "description": "Photos of church stained glass by Lanier Stained Glass: crosses, painted medallions, Gothic arches and full sanctuary walls. Buford, GA.",
        "h1": ("CHURCH WINDOWS", "photos of our work"),
        "intro": "Crosses, painted scenes and walls of matching windows. Click any photo to see it full size.",
        "photos": [
            ("church-gothic-cathedral-cross", "BLUE GOTHIC WINDOW", "Pointed-arch stained glass window with a white cross, Alpha and Omega, and a Chi Rho at the top", "Three tall panels under a pointed arch. A white cross stands in the middle, with Alpha on one side, Omega on the other and the Chi Rho above."),
            ("church-gothic-sanctuary-finished", "THE SAME WINDOW FROM THE FLOOR", "Blue Gothic-arched stained glass window above a church platform, between two screens", "Seen across the room, above the platform."),
            ("church-messiah-murphy", "EPISCOPAL CHURCH OF THE MESSIAH, MURPHY, NORTH CAROLINA", "Pointed-arch stained glass window in pink, blue, green and gold, set in a dark wood wall", "A pointed window in two parts, with pink columns, curling green leaves and a panel of deep blue at the base."),
            ("shiloh-baptist-window", "SHILOH BAPTIST CHURCH, CARLTON, GEORGIA", "Tall arched stained glass window with a blue and red border and a round scene of Christ kneeling in prayer", "Christ kneeling in prayer, with Mark 1:35 lettered at the bottom. The <a class=\"text-navy-700 underline\" href=\"/gallery/shiloh-baptist-church/\">before and after photos</a> show the plain windows that were there."),
            ("church-installation-six-windows", "A WALL OF MATCHING WINDOWS", "Row of blue arched stained glass windows along a church wall", "Blue arched windows set in dark frames along one wall, each with a round scene near the top."),
            ("church-installation-progress", "WORK STILL GOING ON", "Church hall with stained glass windows in place and building materials on the floor", "The windows are in, and the boxes and trim are still on the floor."),
            ("church-cross-sunrise-closeup", "CROSS WITH SUN RAYS", "White cross with rays of gold, orange and red above green glass", "A white cross with gold, orange and red rays, and green below."),
            ("church-cross-sunrise-pews", "CROSS WITH SUN RAYS, FROM THE PEWS", "Stained glass window with a white cross and colored rays, seen over wooden pews", "The arched top is easier to see from here."),
            ("church-arched-medallion", "CHRIST IN PRAYER, ARCHED WINDOW", "Arched stained glass window with a round painted scene of Christ kneeling in prayer", "A round painted scene of Christ kneeling, set in pale streaked glass with red, gold and blue borders."),
            ("church-tiffany-christ-medallion", "CHRIST IN PRAYER, ROUND WINDOW", "Round stained glass window of Christ in prayer against a deep blue sky", "The same subject in a round window, with a deep blue sky."),
            ("church-paired-arched-red", "PAIR WITH PAINTED SCENES", "Two arched church windows with red and blue borders and round painted scenes", "Two arched windows side by side. One shows the Nativity and the other the baptism of Jesus."),
            ("church-arched-cross-crown", "CROWN AND CROSS", "Pointed-arch stained glass window with a crown and cross in a round medallion", "A gold crown crossed by a wooden cross and a green branch, inside a red ring."),
            ("church-paired-rose-medallion", "PAIR WITH ROUND CROSSES", "Pair of stained glass windows with round cross medallions and small crosses at the base", "Round crosses at the top, small gold crosses with green vines at the base."),
            ("church-sanctuary-arched-pair", "OVER THE AISLE", "Two arched stained glass windows and an arched transom above church pews", "A pair of arched windows with an arched transom above them."),
            ("church-sanctuary-pews-three", "FROM THE BACK PEW", "Church sanctuary with stained glass windows along a white wall", "How the windows look from across the sanctuary."),
            ("historic-arched-julia-brown", "MEMORIAL WINDOW", "Arched stained glass window with a round Nativity scene and a memorial inscription at the base", "A round Nativity scene above amber streaked glass. The lettering at the base is a memorial."),
        ],
        "links": [("/services/church-restoration/", "Church repair and restoration"), ("/services/new-church-windows/", "New church windows"), ("/churches/window-symbols/", "What the symbols mean"), ("/churches/window-types/", "Church window types"), ("/churches/design-ideas/", "Design ideas"), ("/churches/memorial-windows/", "Memorial windows"), ("/gallery/rock-springs-church/", "Rock Springs Church"), ("/gallery/shiloh-baptist-church/", "Shiloh Baptist Church")],
        "cta": ("HAVE WINDOWS LIKE THESE?", "Send photos and the town the church is in. Estimates are free."),
    },
    "doors-and-windows": {
        "name": "Doors and Home Windows",
        "title": "Leaded and Stained Glass Front Door Photos | Lanier",
        "description": "Photos of leaded glass front doors, stained glass double doors, modern panels, bathroom windows and bevels by Lanier Stained Glass, Buford, GA.",
        "h1": ("LEADED AND STAINED GLASS DOORS", "and home windows, photos of our work"),
        "intro": "Front doors, modern panels, bathroom windows and clear leaded glass. If you see something close to what you want, tell us which photo. Planning a new one? Read about <a class=\"text-navy-700 underline\" href=\"/services/stained-leaded-glass/\">leaded glass front doors</a>. Have a broken one? See <a class=\"text-navy-700 underline\" href=\"/services/door-glass-repair/\">front door glass repair</a>.",
        "photos": [
            ("residential-double-door-entry", "STAINED GLASS DOUBLE DOORS", "White double front doors with arched stained glass panels", "Two arched panels with a blue top, clear textured glass and green accents."),
            ("residential-arched-diamond-entry", "LEADED GLASS FRONT DOOR", "Arched front door with leaded glass in the door, sidelights and curved transom", "Clear leaded glass in the door, the sidelights and the curved transom, made to read as one design."),
            ("custom-modern-abstract", "MODERN PANEL", "Modern leaded glass panel with circles, bars and several clear textures", "Large circles and slanted bars, in several kinds of clear textured glass."),
            ("custom-geometric-circles", "CIRCLES AND LINES", "Leaded window with circles, crossing lines and pale amber accents", "Circles and crossing lines in several clear textures, with a little amber."),
            ("residential-bathroom-arched-tub", "ARCHED WINDOW OVER A TUB", "Arched leaded glass window with two side panels above a bathtub", "Diamond pattern glass with a blue border and a panel on each side."),
            ("residential-bathroom-three-panels", "THREE PANELS IN A BATHROOM", "Three stained glass panels of potted plants around a bathtub", "A potted plant in each panel, on pale green and amber glass."),
            ("leaded-clear-arched-diamond", "CLEAR DIAMONDS", "Clear leaded glass panel with a diamond lattice inside an arch", "Textured clear glass in a diamond lattice, inside a beveled arch. The trees outside are only a blur."),
            ("leaded-clear-floral-medallion", "BEVELED CENTER", "Clear leaded glass panel with a beveled floral center and scrolled corners", "Bevels in the middle and in the corners, with textured glass around them."),
            ("leaded-clear-cross-floral", "BEVELED FLOWER", "Tall clear leaded glass window with a beveled flower design", "A tall clear window at sunset. The bevels pick up the color of the sky."),
            ("leaded-clear-quatrefoil", "SQUARE WITH AMBER BORDER", "Square leaded glass window with a beveled center and an amber border", "Beveled center, textured background and a thin amber border."),
            ("leaded-moorish-geometric", "REPEATING PATTERN", "Clear leaded glass window in a repeating curved lattice pattern", "Clear glass in a repeating curved lattice. You can still see straight through it."),
        ],
        "links": [("/services/stained-leaded-glass/", "Stained glass doors"), ("/services/beveled-glass/", "Beveled glass repair"), ("/services/colored-textured-glass/", "Colored and textured glass"), ("/services/bathroom-windows/", "Bathroom windows"), ("/services/custom-design/", "Custom design")],
        "cta": ("SEE SOMETHING CLOSE?", "Tell us which photo, and send one of your door or window."),
    },
}
