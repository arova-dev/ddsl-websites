# DDSL websites content (16 Dec 2026). Two sites from one source:
#   ddslgroup.co.uk  commercial (builders, developers, contractors)
#   ddsldevon.co.uk  homeowners
# Edit words here, then run:  python3 build.py OUT_DIR   (builds OUT_DIR/ddslgroup.co.uk and OUT_DIR/ddsldevon.co.uk)
# Prices and guarantees are the growth plan's proposals: confirm them, and have the guarantee wording checked, before launch.

SITE = {
    "group": "https://www.ddslgroup.co.uk",   # commercial site
    "devon": "https://www.ddsldevon.co.uk",   # homeowner site
    "name": "DDSL",
    "legal": "Decorating & Drylining Solutions Ltd",
    "company_no": "14512176",
    "vat": "429532779",
    "address": ["Unit 1A, Onyx Business Park", "Enterprise Road", "Barnstaple", "EX31 3ZD"],
    "alan_tel": "07802 373796",
    "neil_tel": "07590 383938",
    "email": "neil@ddslgroup.co.uk",
    "alan_email": "alan@ddslgroup.co.uk",
    "form_action": "thanks.html",   # fallback (Netlify forms) when a site has no Formspree endpoint below
    "form_host": "Netlify",         # named in the privacy notice when Netlify forms are used
    # Formspree endpoints per site and form, e.g. "https://formspree.io/f/abcd1234". None = use Netlify forms.
    "formspree": {"group": {"quote": "https://formspree.io/f/mrpkakoa"}, "devon": {"quote": None, "newsletter": None}},
    # Web host per site, named in the privacy notice.
    "host": {"group": "Vercel", "devon": "Netlify"},
    "preview": {"group": False, "devon": True},  # per site. False = live: no ribbon, search engines allowed
    "reply": "We reply the same working day.",
    "newsletter": "Top Coat",
}

# Homeowner newsletter. Monthly, short, written for people who own a home in North Devon.
NEWSLETTER = dict(
    name="Top Coat",
    tagline="The monthly email for North Devon homes.",
    parts=[("One job, start to finish", "A real room, bathroom or kitchen we finished nearby, with the before and after."),
           ("The season's job", "What to do to your home this month, and what to leave."),
           ("Ask Neil", "Your question, answered by the man on site."),
           ("Slots", "Which weeks we have free, first to Home Club members.")],
)

TRADES = [
    ("01", "Carpentry", "First fix to the last skirting. Our own carpenters.", "t-kraft"),
    ("02", "Metal framing", "Partitions, linings and ceilings, built straight.", "t-ink"),
    ("03", "Drylining", "Boarded, taped and jointed flat.", "t-skim"),
    ("04", "Plastering", "Skim that passes the torch test.", "t-board"),
    ("05", "Decoration", "Clean lines. Every colour recorded.", "t-acoustic"),
]

# ---------------- For your home
HOME_OFFERS = [
    dict(id="perfect-room", name="The Perfect Room", kicker="Any room · 5 days",
         promise="One room. Five days. Fixed price. No mess.",
         price="From £1,750 a room",
         stack=["Walls and ceiling re-skimmed or re-boarded",
                "Decorated in your colours",
                "Old cracked ceilings taken down and replaced",
                "Dust sheets, protection and a daily clean-up",
                "Fixed price agreed at the survey"],
         guarantee="Done in five working days, or the decorating is free.",
         small="Hidden problems found when we open up are priced and agreed with you in writing before we carry on.",
         bonus="Second room booked at the same time: 10% off."),
    dict(id="spring-exterior", name="The Spring Exterior", kicker="Book by 28 February",
         promise="Book your spring exterior. We decorate your hall, stairs and landing free.",
         price="From £4,550, typical 3-bed",
         stack=["Free hall, stairs and landing, done in January to March",
                "Exterior from April: walls, woodwork and fascias",
                "Preparation and minor timber repairs included",
                "Colours chosen with samples at your door",
                "Fixed price agreed at the survey"],
         guarantee="If our exterior paint flakes or peels within five years, we put it right free.",
         small="Covers our finish only, not timber rot, render cracks or movement. The exterior is at our normal price. The free part is never priced into it.",
         bonus="Limited winter slots. When they are gone, they are gone."),
    dict(id="bathroom", name="The Bathroom, Plus One", kicker="Bathroom + free cloakroom",
         promise="A new bathroom, and your downstairs loo refreshed free.",
         price="From £10,200",
         stack=["Design visit and fixed price within five working days",
                "Our carpenters, with our own trusted plumbers and electricians",
                "Boarding, plaster, tiling and decoration",
                "Cloakroom WC refreshed free in the same visit",
                "En suite at half the fitting price if done together"],
         guarantee="A working toilet every night, and finished in ten working days from strip-out, or we pay you £100 a day.",
         small="Capped at £1,000. Excludes hidden defects found on strip-out, agreed in writing, and late delivery of items you supply. The bathroom is at our normal price.",
         bonus="One team, one price, one person to call."),
    dict(id="kitchen", name="The Kitchen, Utility Free", kicker="Kitchen + free utility",
         promise="A new kitchen, with your utility room fitted free.",
         price="From £16,800",
         stack=["Design visit and fixed price within five working days",
                "Kitchen and utility units at trade prices",
                "Plumbing and electrics by our own trusted trades",
                "Ceiling, walls and decoration finished by us",
                "Knock-throughs and open plan, boarded and finished"],
         guarantee="Cooking again within fifteen working days of strip-out, or we pay you £100 a day.",
         small="Capped at £1,000. Excludes structural work found on opening up, building control holds and appliances you supply. The kitchen is at our normal price.",
         bonus="Fixed means fixed, unless you change the design in writing."),
]

HOME_CLUB = [
    ("A yearly home check", "A free visit each spring. Walls, ceilings, sealant and paintwork checked."),
    ("First in the diary", "Members are booked first for spring exteriors and winter interiors."),
    ("10% off the next job", "Every job after the first."),
    ("£250 for every referral", "When a friend's job goes ahead and is paid for."),
]

# ---------------- For builders
TRADE_OFFERS = [
    dict(id="one-package", name="One Package", kicker="Housebuilders and developers",
         promise="Five trades. One package. A hand-over date for every plot.",
         price="Fixed price per house type, held for 12 months",
         stack=["Carpentry, framing, drylining, plaster and decoration under one manager",
                "One programme. One invoice.",
                "Valuations on your template within 24 hours",
                "Site report every Friday by 4pm",
                "Snags on our trades closed within 48 hours",
                "Torch test on every plot before your inspection"],
         guarantee="A hand-over date for every plot, or £100 per plot per day late.",
         small="Capped at 3% of plot value. Applies when plots are released and drawings are frozen on the agreed dates.",
         bonus="We take two new sites a quarter, so the same manager runs every phase."),
    dict(id="rescue-crew", name="The Rescue Crew", kicker="Main contractors",
         promise="Your finishing package failed. We're on site in 72 hours.",
         price="Fixed take-over price within 48 hours of survey",
         stack=["Survey within 24 hours of your call",
                "Fixed price to finish within 48 hours",
                "Gang on site within 72 hours of written order",
                "Recorded condition survey of what was left",
                "Pre-qualification pack ready when you ask"],
         guarantee="Not on site within 72 hours of your written order, and the first week of our labour is free.",
         small="Excludes delays to site access.",
         bonus="Rates held for 12 months for your next package."),
    dict(id="make-good", name="Make Good", kicker="Customer care teams and landlords",
         promise="A finishing crew on call for defects and repairs. One monthly fee.",
         price="Mist £350 · Skim £750 · Finish £1,400 a month",
         stack=["Response in 5 days, 48 hours or 24 hours, by tier",
                "Homeowner booked, with a text the day before",
                "Colour-matched touch-ups",
                "Photo close-out of every call",
                "Monthly report of every call-out and its cause"],
         guarantee="Miss a response time through our fault and that call-out is free.",
         small="Excludes visits where the homeowner gives no access.",
         bonus="One named contact and a WhatsApp group.",
         tiers=[("Mist", "£350", "5 working days", "skim-20"), ("Skim", "£750", "48 hours", "skim"), ("Finish", "£1,400", "24 hours", "ink")]),
]

PROBLEMS = [
    ("Five subcontractors blaming each other", "One manager. One invoice."),
    ("Plots not ready on the day", "A hand-over date, with money behind it"),
    ("Snags that drag on for weeks", "Closed in 48 hours"),
    ("Applications you can't check", "Your template, line by line, in 24 hours"),
]
