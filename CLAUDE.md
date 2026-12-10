# VOILAb website

## About

- **Purpose:** a new website for VOILAb, an independent research group led by Ignazio Maria Viola whose members are affiliated with different institutions (including the University of Edinburgh and the University of Bologna), built as a static site and hosted for free on GitHub Pages.
- **Starting content:** the School-hosted site at https://eng.ed.ac.uk/voilab (18 pages), copied on 2026-12-04.
- **Folder layout:**
  - `content/`: one Markdown file per page (front matter between `---` lines, then text). `content/people/` holds one file per member; `content/research/` holds themes (`kind: theme`) and flagship projects (`kind: project`). (`build.py` still supports dated news in `content/news/`, but the News section was removed on 2026-12-04.)
  - `templates/base.html`: the shared page frame (header, navigation, footer).
  - `assets/`: `css/style.css`, `js/site.js` (menu, click-to-load YouTube, publication search), `images/` (people, research, video thumbnails, favicon).
  - `site.json`: site title, address (`site_url`, `base_url`) and navigation menu.
  - `build.py`: stdlib-only Python build; `python3 build.py` writes the site to `docs/`, `--serve` previews it at http://localhost:8000.
  - `docs/`: the built site (generated; GitHub Pages serves it from `main` / `docs`). Never edit by hand.
  - `source/original-site/`: the old site's HTML, text and full-size images, kept locally for reference (not in git).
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

- **Published (2026-12-04):** live at https://vortex-interaction-laboratory.github.io/ from the public repository Vortex-Interaction-Laboratory/Vortex-Interaction-Laboratory.github.io (VOILAb GitHub organisation, Ignazio is admin), served from `main` / `docs`. To update: `python3 build.py`, check `git status` shows no deleted pages, then `git add -A`, `git commit`, `git push`; the site refreshes within a minute or two. Ignazio asked (2026-12-10) that changes he requests be published without asking each time; still ask before deletions he did not request or changes he did not ask for. After every publish, check the changed pages on the live site: the text reads correctly and every link on them works. ("voilab" on GitHub belongs to an unrelated company, voilab.ch.)
- **Site content:** 30 pages (home; research overview, 5 themes, 2 flagship projects, sail benchmarks; people, 13 profiles, alumni; publications with topic menu and search, 84 entries; media, 1 radio interview (BBC World Service, 8 Dec 2026, mp3 in `assets/audio/`, `{{audio}}` component), 11 videos and 2 images; join us; EDI; contact with Prof. Viola's Edinburgh and Bologna details, ORCID and Google Scholar). Restyled after the slide templates; News removed; presented as an independent group; affiliations confirmed by Ignazio. Changes from the old site: PhD and postdoc pages merged into "Join us", typos fixed, videos added to research pages, new home headings, "COVID aerodynamics" renamed "Aerosol virus transmission".
- **Content checked against the CV (Dec 2026) on 2026-12-08:** publications (Nature 2026 rubber blades, Annual Review accepted, IMEJ in press added; years and volumes corrected), research pages brought up to date, patents linked to Google Patents. The CV is at the Dropbox link on Prof. Viola's profile.
- **Search and China:** each page has a description, sharing tags and schema.org data; `robots.txt` and a dated sitemap; Ignazio's profile lists his other profiles (`same_as`). Video thumbnails are stored on the site, so pages load no Google or YouTube resources until a video is played (YouTube itself is blocked in China; Bilibili links set aside for now).
- **Old address voilab.eng.ed.ac.uk replaced (2026-12-04)** on the School staff profile, ORCID, unibo.it (Personal website, Highlights, Research in IT and EN), Pure (saved; public portal refreshes later), and the GitHub organisation (website field and README).
- **Open, waiting on Ignazio:**
  - Personal GitHub website field still shows voilab.eng.ed.ac.uk (change at github.com/settings/profile).
  - Check the Edinburgh Research Explorer public page shows the new links after Pure refreshes.
  - Optional: ask members to update their own sites (ckessler2.github.io, shuji123.github.io, chandanbose.github.io); ask the School web team for 301 redirects from voilab.eng.ed.ac.uk and eng.ed.ac.uk/voilab (now behind a login).
  - Review the text and design on the live site.
  - Check the statement kept from the old site: "Wind energy already contributes to more than 50% of the worldwide electrical generation" (wind and tidal page).
  - Alumni: years for Dr Anushka Goyal and Mohamed Yassir Laalej (shown as 2026) are not in the CV; confirm. Lilian Orain (visiting Master student, 04/26-11/26 in the CV) is not on the site.
  - Review the research text updated from the CV on 2026-12-08 (Morphing Blades, Dandidrone, all five themes), especially "working with Michelin" for the Nature 2026 rubber blades and the Dandidrone team list.
  - Sail benchmarks data files (IMViola-et-2014OE-Geo.igs, Viola-et-al-IJSCT2010.xlsx, two .igs geometries) had no links on the old site: supply them to host or link.
  - PhD adverts on Join us: remove or update "Aerodynamics of small flyers" after it closes on 16 December 2026, and "Wind-dispersed sensing networks for defence and security" (SPADS CDT, with Dr Anne Bernassau) after 31 January 2027.
  - Any Bologna-based members or projects to add; larger research images for banners, if wanted.
  - LinkedIn: decide between no feed, hand-picked embedded posts, or a third-party feed widget.
  - University crests: left off (brand rules); add only if Ignazio confirms both universities allow it.
  - Short address: edin.ac/voilab dropped (it implies University endorsement; an unused edin.ac/3Vx96tP still points to the site). If wanted later, an own domain: voilab.eu, voilab.co.uk and voilab.uk were free on 2026-12-04; voilab.org and voilab.net are taken.
- **Search engines (2026-12-08):** Google Search Console and Bing Webmaster Tools both verified (HTML tag; codes in `verification` in `site.json`, keep them) and `sitemap.xml` submitted to both, in Ignazio's own accounts. Baidu still needs an account with a Chinese phone number.
- **Links checked (2026-12-08):** all internal links work; external links checked with a script (in the session scratchpad, not kept). Publisher DOIs often answer 403 to scripts (anti-bot) but open in a browser; LinkedIn shows a sign-in wall to visitors who are not logged in.
- **Git:** the folder is a git repository (branch `main`, remote `origin`). `.gitignore` leaves out `source/` and `.claude/`. OneDrive can rename folders in `docs/` (e.g. "people 2") as a sync conflict: rename them back before committing; `build.py` now overwrites in place and refuses to run while renamed folders exist.
