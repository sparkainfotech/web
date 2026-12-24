# SPARKA INFOTECH website

## Folders
- `site/` — the website. Upload the **contents** of this folder to your web host.
- `src/build.py` — page text and layout. Edit, then run `python3 src/build.py` to regenerate `site/*.html`.
- `site/assets/` — styles, script, fonts and your logo (the original file, unchanged).
- `previews/` — desktop and mobile screenshots.

## Run it on your computer
1. Extract the ZIP and open a terminal in the extracted folder.
2. Run `python3 -m http.server 8000 -d site` (on Windows: `py -m http.server 8000 -d site`).
3. Open http://localhost:8000

Double-clicking `site/index.html` shows the pages, but test the form through the address above or your live site.

## Activate the enquiry form (required, once)
1. Open the Contact page (preferably on the live website) and submit a test enquiry.
2. The first attempt shows "could not be sent". This is expected before activation.
3. In sparkainfotech@gmail.com (check Spam too), open the FormSubmit email and click the activation link.
4. Submit again. You should see the success message and receive the enquiry.
5. If you later move to a new domain, test again and activate again if asked.

Spam protection: a hidden trap field and a minimum fill time. These stop only simple bots.
The activation email may give you a random code to use in place of your address. To hide the address from the form,
replace it in `ENDPOINT` (`site/assets/main.js`) and in the form `action` (`src/build.py`).
The email address still appears on the site as a contact detail.

## When the domain is final
Add canonical links, `og:url`, an `og:image`, `sitemap.xml` and `robots.txt`. These need full addresses, so they are left out for now.

## Still to add
- Surya Anand's photo
- Real product screenshots
- Product pricing, maintenance terms and availability (change "In Development" in `src/build.py`)
