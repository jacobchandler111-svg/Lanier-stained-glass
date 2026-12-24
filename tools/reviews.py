"""The /reviews/ page: ratings and jobs customers described in public reviews on HomeAdvisor and Google.

Tell each job in our own words and link to the source. No customer names, and never add a town the review does not give.
Update RATINGS, and the same numbers on the homepage, About page and locations.py, when the live profiles change.
"""

CHECKED = "Checked December 24, 2026."

# key in BIZ, site name, score, number of reviews
RATINGS = [
    ("homeadvisor", "HomeAdvisor", "4.9", 84),
    ("maps", "Google", "5.0", 4),
]

JOBS = [
    ("CHURCH AND MEMORIAL WINDOWS", [
        ("The windows at Rock Springs Church in Elberton, Georgia. The church thanked us for the work and said the windows give the sanctuary a new feel.", "From the church. Restored in 2024"),
        ("A memorial window from a family church that burned down. It came out of the fire in three damaged pieces. We repaired it and cut it down from about 4 by 8 feet so it would fit in the customer's home office.", "HomeAdvisor, 2022"),
    ], [("/gallery/rock-springs-church/", "The Rock Springs project"), ("/services/church-restoration/", "Church window restoration"), ("/churches/", "Stained glass for churches")]),
    ("FRONT DOORS", [
        ("A glass insert in a front door, rebuilt so the design matches the original.", "HomeAdvisor, 2020"),
        ("A cracked insert in a front door, repaired.", "HomeAdvisor, 2023"),
        ("Leaded glass in a front door, replaced.", "HomeAdvisor, 2021"),
    ], [("/services/door-glass-repair/", "Front door glass repair"), ("/services/stained-leaded-glass/", "Stained glass doors")]),
    ("WINDOWS AT HOME", [
        ("Four broken pieces in a leaded bathroom window, repaired.", "HomeAdvisor, 2025"),
        ("A large stained glass window over a tub that had cracked, repaired.", "HomeAdvisor, 2019"),
        ("A bathroom window. The customer posted before and after photos.", "Google"),
    ], [("/services/residential-repair/", "Stained glass repair"), ("/services/colored-textured-glass/", "Glass for bathrooms and entries")]),
    ("LAMPS", [
        ("A lamp made by the customer's mother with one broken panel. After the repair the customer could not tell which panel had been replaced.", "Google, 2026"),
        ("A family lamp the customer had been told could not be fixed. We put the pieces back together.", "HomeAdvisor, 2020"),
        ("A Coca-Cola lamp with broken glass. We repaired the glass and touched up the paint.", "Google"),
    ], [("/services/lamp-repair/", "Stained glass lamp repair")]),
]

FAQS = [
    ("Where can I read the full reviews?", "On HomeAdvisor and Google. Both ratings at the top of this page link to them."),
    ("Can I see photos of the work?", 'Yes. The gallery has <a href="/gallery/church-windows/" class="text-navy-700 underline">church windows</a> and <a href="/gallery/doors-and-windows/" class="text-navy-700 underline">doors and home windows</a>.'),
    ("How do I leave a review?", "If we have done work for you, use the Google review button on this page. You need a Google account."),
]
