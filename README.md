# SPARKA INFOTECH

Company website for SPARKA INFOTECH.

## Repository structure

```text
SPARKA-INFOTECH/
├── index.html              # GitHub Pages homepage
├── about.html              # About page
├── contact.html            # Contact and enquiry page
├── services.html           # Services page
├── solutions.html          # Software solutions page
├── assets/
│   ├── fonts/              # Local web fonts and font licences
│   ├── logo.jpeg
│   ├── main.js
│   ├── desktop.css         # PC and tablet design
│   └── phone.css           # Phone design
├── previews/               # Desktop and mobile page previews
├── src/
│   └── build.py            # Source generator for all five HTML pages
├── .nojekyll
├── .gitignore
└── README.md
```

## Run locally

This is a static website. No Node.js or package installation is required.

1. Download or clone this repository.
2. Open `index.html` in a browser.

To regenerate the five HTML pages from `src/build.py`, run:

```bash
python src/build.py
```

The build script writes the generated pages directly into the repository root, which is compatible with GitHub Pages.

## Publish with GitHub Pages

1. Push the contents of this project to the **root** of your GitHub repository.
2. Open the repository on GitHub.
3. Go to **Settings → Pages**.
4. Under **Build and deployment**, select **Deploy from a branch**.
5. Select branch **main** and folder **/(root)**, then save.
6. Wait for GitHub Pages to finish deploying. The site URL will be shown in the Pages settings.

Make sure `index.html` remains in the repository root.

## Phone and PC designs

Screens below 768px (and phones held sideways) load `assets/phone.css`; everything else loads `assets/desktop.css`. The two files are independent, so a change to one does not affect the other. A change meant for both must be made in both.

## Contact form

The contact form uses FormSubmit's AJAX endpoint and provides a WhatsApp fallback. The first submission may require confirming the activation email sent by FormSubmit to `sparkainfotech@gmail.com`.

## Notes

- This is a static frontend; no private API keys or server environment variables are required for the site itself.
- Keep the `assets/` folder alongside the HTML files so styles, scripts, fonts, and the logo load correctly.
- Desktop/mobile reference screenshots are stored in `previews/`.
