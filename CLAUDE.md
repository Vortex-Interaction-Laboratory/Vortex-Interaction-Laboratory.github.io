# VOILAb website

## About

- **Purpose:** a new website for VOILAb, an independent research group led by Ignazio Maria Viola whose members are affiliated with different institutions (including the University of Edinburgh and the University of Bologna), built as a static site and hosted for free on GitHub Pages.
- **Starting content:** the School-hosted site at https://eng.ed.ac.uk/voilab (18 pages), copied on 2026-12-04.
- **Folder layout:**
  - `content/`: one Markdown file per page (front matter between `---` lines, then text). `content/people/` holds one file per member; `content/research/` holds themes (`kind: theme`) and flagship projects (`kind: project`). (`build.py` still supports dated news in `content/news/`, but the News section was removed on 2026-12-04.)
  - `templates/base.html`: the shared page frame (header, navigation, footer).
  - `assets/`: `css/style.css`, `js/site.js` (menu, click-to-load YouTube, publication search), `images/` (people, research, favicon).
  - `site.json`: site title, address (`site_url`, `base_url`) and navigation menu.
  - `build.py`: stdlib-only Python build; `python3 build.py` writes the site to `docs/`, `--serve` previews it at http://localhost:8000.
  - `docs/`: the built site (generated; GitHub Pages serves it from `main` / `docs`). Never edit by hand.
  - `source/original-site/`: the old site's HTML, text and full-size images, kept for reference.
  - `README.md`: editing guide for group members.
- **Conventions:**
  - British spelling.
  - Do not use the University crest or logo unless the University's brand rules have been checked.
  - Videos are YouTube embeds loaded only on click (youtube-nocookie); only short compressed clips would be stored in the site.
  - Look follows Ignazio's slide templates (Desktop, Template2025*.potx): black/white/greys, "VOILAb" wordmark with the stacked tagline "Vortex Interaction Laboratory", both in Arial bold, at a 60:14 size ratio, thin black rules; pastel accents (blue, sage, lilac, peach, butter). No logo mark. Photos in grids are greyscale, colour on hover (full colour tried on 2026-12-04 and rejected).
  - Fonts are system font stacks (Arial for the wordmark and home title, Helvetica Neue/Arial elsewhere); no external font requests.
  - VOILAb is presented as an independent group, not as part of, or a joint venture between, any university: no university names on the home page or in the footer; institutions appear only as individual members' affiliations (e.g. Prof. Viola's on Contact and his profile).
  - The home page title is Arial bold, like the wordmark. Home introduction: fundamental fluid mechanics and its applications to robotics, renewable energy, naval architecture and health (the four application areas covered by the research themes and publications).
  - The home figure (dandelion diptych) is always shown whole, never cropped or shaded.
  - The folder is in OneDrive: keep it set to "Always Keep on This Device" and edit from one computer at a time (git and OneDrive sync).
- **People:** Ignazio Maria Viola (group lead, owner of the site).

## Current state

- **Standing reminder (asked by Ignazio, 2026-12-04):** every time Claude reads this file, remind Ignazio to register the site with Google Search Console and Bing Webmaster Tools ("HTML tag" method) and to send Claude the verification codes, which go in `verification` in `site.json`. Remove this line once both codes are on the live site.
- **Done (2026-12-04):** 34 pages (home, research overview, 5 themes (aerodynamics, biomechanics, aerosol virus transmission, sail aerodynamics, wind and tidal energy), 2 flagship projects, sail benchmarks, people, 17 profiles, alumni, publications with topic menu and search (81 entries; "COVID Aerodynamics" renamed "Aerosol Virus Transmission"), media (11 videos, 2 images), join us, EDI, contact with Prof. Viola's Edinburgh and Bologna details). Restyled after the slide templates; News removed; presented as an independent group. Members' affiliations (front matter `affiliation:`) confirmed by Ignazio on 2026-12-04. Links checked; previewed on desktop and mobile.
- **Changes from the old site:** PhD and postdoc pages merged into "Join us"; typos fixed (e.g. "no recruiting", "Morphng", "Mullener", "hubleness"); relevant videos added to research pages; new short headings on the home page ("Learning from the vortices of nature", "Where we are heading", "What we study").
- **Open, waiting on Ignazio:**
  - Review the text and design in the preview.
  - Check two statements kept from the old site: "Wind energy already contributes to more than 50% of the worldwide electrical generation" (wind and tidal page) and the duplicate DOI for Arredondo-Galeana 2023 / Souppez and Viola 2024 (sail page).
  - Sail benchmarks data files (IMViola-et-2014OE-Geo.igs, Viola-et-al-IJSCT2010.xlsx, two .igs geometries) had no links on the old site: supply them to host or link.
  - Larger research images for banners, if wanted.
  - Any Bologna-based members or projects to add (Bologna contact details are in, from Ignazio's University of Bologna page).
  - The PhD advert "Aerodynamics of small flyers" closes on 16 December 2026: remove or update it on Join us after that date.
  - Old address voilab.eng.ed.ac.uk (updated 2026-12-04): School staff profile, ORCID, unibo.it (Personal website, Highlights, Research tab in IT and EN), Pure (link, research interests, websites, PhD projects; saved 16:23, public portal refreshes later) and the GitHub organisation README all point to the new site. Still to do: Ignazio's personal GitHub website field (Chrome not signed in to GitHub); members' own sites (ckessler2.github.io, shuji123.github.io, chandanbose.github.io); ask the School web team for 301 redirects from voilab.eng.ed.ac.uk and eng.ed.ac.uk/voilab.
  - Search engines (on-site work published 2026-12-04): Ignazio to register the site with Google Search Console and Bing Webmaster Tools (HTML-tag codes go in `verification` in `site.json`); Baidu needs an account with a Chinese phone number, perhaps via a colleague in China. Ask a colleague in mainland China to check the site loads. Done: the 11 YouTube thumbnails are stored locally (`assets/images/video/`) and the GitHub organisation's website field points to the new site. Optional: a short Chinese-language page, a Bilibili copy of key videos, ORCID/Google Scholar links in profiles (`same_as`), and links to the site from ORCID, Google Scholar, university pages.
  - LinkedIn: decide between no feed, hand-picked embedded posts, or a third-party feed widget.
  - University crests: left off (brand rules); add only if Ignazio confirms both universities allow it.
  - Domain: the site is on the free address https://vortex-interaction-laboratory.github.io/ ("voilab" on GitHub belongs to an unrelated company, voilab.ch). Optional later: voilab.org (about £10–15 a year), set up as a custom domain on the repository.
- **Published (2026-12-04):** live at https://vortex-interaction-laboratory.github.io/, from the public repository Vortex-Interaction-Laboratory/Vortex-Interaction-Laboratory.github.io (VOILAb GitHub organisation, Ignazio is admin), served from `main` / `docs`. To update: `python3 build.py`, then `git add -A`, `git commit`, `git push`; the site refreshes within a minute or two. Claude pushes only with Ignazio's approval.
- **Git:** the folder is a git repository (branch `main`, remote `origin`). `.gitignore` leaves out `source/` (the old site's copy stays local only) and `.claude/`. If OneDrive ever renames a folder in `docs/` (e.g. "people 2"), it is a sync conflict: rename it back before committing (the build refuses to run until then). Before every commit, check `git status` shows no deleted pages.
