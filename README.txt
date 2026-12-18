DDSL WEBSITES · TWO SITES FROM ONE SOURCE · 16 DECEMBER 2026

  ddslgroup.co.uk   the main commercial site: housebuilders, developers, main contractors
                    Pages: Home, Offers (One Package, Rescue Crew, Make Good), Contact, Privacy, Thanks, 404
  ddsldevon.co.uk   the homeowner site
                    Pages: Home (four offers, Home Club, Top Coat newsletter), Contact, Privacy, Thanks, 404

Each site links to the other in its header and footer.
(Older single-site versions: 'site - full version (1 Dec 2026)' and 'source - full version (1 Dec 2026)'.)

site/ddslgroup.co.uk/   Upload to the host for ddslgroup.co.uk
site/ddsldevon.co.uk/   Upload to the host for ddsldevon.co.uk
                        Netlify: make two sites and drag each folder onto app.netlify.com/drop. Forms then work with no setup.
source/                 How the sites are made. Words live in content.py; run:  python3 build.py ../site

BEFORE THEY GO LIVE
1. Confirm the offers, prices and guarantees (they are the growth plan's proposals).
   Have a construction lawyer read the guarantee wording.
2. Check the mailboxes: alan@ddslgroup.co.uk (live) and neil@ddslgroup.co.uk (shown on every page).
3. Forms: on Netlify they work as-is. Elsewhere set "form_action" in content.py (e.g. a Formspree URL).
4. In content.py set "preview": False. That removes the yellow ribbon and lets search engines index the sites
   (robots.txt blocks them while preview is on).
5. Point each domain at its host, turn on HTTPS, add both sites to Google Search Console,
   and put ddsldevon.co.uk on the Google Business Profile (that is where homeowners search).
