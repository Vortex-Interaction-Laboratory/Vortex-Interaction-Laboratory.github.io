# Log

## 2026-12-04

- Started the project. Chose a static site on GitHub Pages; project folder in OneDrive (Edinburgh/Website).
- Found the current site's 18 VOILAb pages through the School's sitemap. The home page was private, and Ignazio made it public.
- Saved all 18 pages to `source/original-site/html/` and `text/`, and listed the 31 images in `source/original-site/images.csv` (resized copies of 25 public full-size originals, 13.6 MB in total; not downloaded yet).
- Created CLAUDE.md and LOG.md.
- Downloaded the 25 full-size images (13.6 MB) to `source/original-site/images/`, with Ignazio's approval. Most are 720 px wide.
- Built the first version of the new site: stdlib-only `build.py` (Markdown in `content/` → `docs/`), `templates/base.html`, `assets/css/style.css`, `assets/js/site.js`, `site.json`, `README.md`. 35 pages, 11 YouTube videos, 25 images (converted to JPEG in `assets/images/`).
- Design: "modern elegant", with serif headings and a sans-serif body, ink/paper/teal palette, full-screen dandelion hero, card grids, portrait grid, searchable publications, click-to-load videos.
- Decided: merge PhD and postdoc pages into "Join us"; fix obvious typos; keep questionable statements for Ignazio to check (listed in CLAUDE.md).
- Answered: no need to buy a domain; start on github.io, add voilab.org or a University subdomain later if wanted.
- Second round of changes: removed the logo mark; restyled after Ignazio's slide templates (black/grey with pastel accents, VOILAb wordmark with stacked serif tagline); added the University of Bologna (home, footer, contact); added a topic menu to Publications; removed the News page and menu entry. Files: `templates/base.html`, `assets/css/style.css`, `assets/js/site.js`, `build.py` (`{{toc}}`), `content/index.md`, `content/contact.md`, `content/publications.md`, `site.json`, `README.md`.
- Third round: VOILAb now presented as an independent group whose members are affiliated with different institutions; removed university names from the home page (hero, Edinburgh/Bologna panel), footer and site description; contact sections relabelled as Prof. Viola's Edinburgh and Bologna details. Home title set in the templates' bold serif. Files: `content/index.md`, `templates/base.html`, `assets/css/style.css`, `site.json`, `content/contact.md`.
- Reworded the home page introduction, footer and site description to Ignazio's text: fundamental fluid mechanics and its applications to robotics, energy and naval architecture.

- Wordmark: "VOILAb" and "Vortex Interaction Laboratory" both in Arial bold, sizes in a 60:14 ratio (as Ignazio specified); home title back to Arial bold. File: `assets/css/style.css`.
- Home figure now shown whole (no crop, no dark shading). Renamed the theme "COVID aerodynamics" to "Aerosol virus transmission" (new address /research/aerosol-virus-transmission/; added a paragraph on current aerosol work from Sergejs Afanasjevs's and Hernán Barrio-Zhang's bios) and the matching publication topic. Application list set to robotics, renewable energy, naval architecture and health.
- Replaced Prof. Viola's profile text with Ignazio's new version; CV link set to the Dropbox PDF (checked: opens). Join us: added the open PhD "Aerodynamics of small flyers" (closing 16 December 2026, funded, supervisors Viola and Attili) and removed the "not recruiting" notice. Contact: Bologna details from unibo.it (email ignaziomaria.viola@unibo.it; Viale del Risorgimento 2, Bologna; replaces the old "47121 Forlì" address). Files: `content/people/ignazio-maria-viola.md`, `content/opportunities.md`, `content/contact.md`.
- Contact: Prof. Viola's calendar link moved to a note above both locations, since it covers Edinburgh and Bologna.
- Contact: calendar note reworded to Ignazio's text (view calendar; email the relevant address to arrange a meeting).
- People: added an `affiliation` field to every member (shown under the role on the People cards and as a label on each profile). Contact: calendar note now reads "Prof. Viola's calendar can be viewed at this link (linked). To arrange a meeting, email Prof. Viola at his relevant email address below." Files: `build.py`, `assets/css/style.css`, `content/people/*.md`, `content/contact.md`, `README.md`.
- Ignazio confirmed all members' affiliations as listed.
- People: Prof. Viola's role shortened to "Professor" (card and profile header; full title stays in his bio).
- Prof. Viola's profile: separate Edinburgh and Bologna labels, and both email addresses (ed.ac.uk and unibo.it). `email:` now accepts several addresses separated by `;`.

## 2026-12-04 (publishing)

- Published the site at https://vortex-interaction-laboratory.github.io/ from the new public repository Vortex-Interaction-Laboratory/Vortex-Interaction-Laboratory.github.io (GitHub Pages, `main` / `docs`). All 34 pages checked live.
- `site.json`: `site_url` set to the new address. Added `.gitignore` (leaves out `source/` and `.claude/`). Folder is now a git repository.
- https://voilab.github.io is not available: the GitHub name "voilab" belongs to voilab.ch, an unrelated company.
- `build.py`: empties `docs/` instead of deleting it, after OneDrive renamed it "docs 2" during a rebuild.

- Trial, not published: grid photos (people, research cards) shown in full colour instead of greyscale-until-hover (`assets/css/style.css`; gentle zoom on hover kept). Waiting for Ignazio to decide.
- Colour trial reverted at Ignazio's request: grid photos stay greyscale until hover.

## 2026-12-04 (search visibility)

- `build.py`: every page now has a description (profiles get one from their role, affiliations and first sentence), Open Graph and Twitter tags with an image, schema.org data (ResearchOrganization on home, Person on profiles, WebPage on research pages), `robots.txt`, `lastmod` dates in `sitemap.xml`, `noindex` on the 404 page, and slots for Google, Bing and Baidu verification codes. Videos use a local thumbnail from `assets/images/video/<id>.jpg` when one exists.
- `site.json`: added `keywords`, `share_image`, `same_as` and `verification`. Ignazio's profile: `same_as` links to Edinburgh Research Explorer, unibo.it and LinkedIn. README: new "Search engines" section.
- Fixed "honors" → "honours" (Zhang). Published the same day; all 34 pages checked live.
- OneDrive renamed six `docs/` subfolders ("people 2" etc.) mid-session; a notes commit (7b989a3) therefore published them as deleted, and those pages were offline for a few minutes. Restored (rebuilt and pushed), all 34 pages checked live. `build.py` now overwrites files in place, never deletes folders, removes only leftover files, and stops if it finds renamed folders.
- Stored the 11 YouTube thumbnails in `assets/images/video/` (168 KB), so video previews show where YouTube is blocked (e.g. mainland China); videos still play from YouTube. Set the GitHub organisation's website field to https://vortex-interaction-laboratory.github.io (was voilab.eng.ed.ac.uk).
- CLAUDE.md: standing reminder added at Ignazio's request (register with Google Search Console and Bing Webmaster Tools, send the codes) until done.
- Checked where the old address voilab.eng.ed.ac.uk appears (details in CLAUDE.md, Current state). Site: LinkedIn link updated to /in/ignaziomariaviola/ (footer, Contact, profile), ORCID and Google Scholar added to Contact and to Ignazio's `same_as`. Not yet published.
- Replaced the old address with the new site: unibo.it Highlights (title now "VOILAb: Vortex Interaction Laboratory, Prof. Viola's research group") and Research description (saved as draft, not published), Pure profile (link, Current Research Interests, Websites, PhD projects → /opportunities/; "Istagram" → "Instagram"), GitHub organisation README (also "COVID aerodynamics" → "Aerosol virus transmission").
- Published the unibo.it Research description (IT and EN) with the new link and Ignazio's May 2026 wording; no old address left on the unibo.it profile.
- Published the LinkedIn, ORCID and Google Scholar link updates.
- Created the short link https://edin.ac/3Vx96tP → site (University URL shortener); custom edin.ac/voilab needs an email request to website.support@ed.ac.uk (drafted for Ignazio). Checked domains: voilab.eu, voilab.co.uk, voilab.uk free; voilab.org, voilab.net taken.
- Dropped the edin.ac/voilab request at Ignazio's decision; no email sent.

## 2026-12-04 (end of session)

- Tidied the Current state section of CLAUDE.md (merged publishing, search and old-address notes; open items regrouped).

## 2026-12-08 (link check)

- Checked every link on the built site: internal links all work; of 110 external links, 10 were broken.
- `build.py`: Markdown links whose address contains brackets (old Pure links "...(uuid).html") were cut short; now parsed correctly. Fixes the 8 Research Explorer links on the sail benchmarks page.
- Aerodynamics: dead School news link for the ERC grant replaced with the CORDIS project page. Morphing blades: retired EPSRC Grants on the Web link replaced with UKRI Gateway to Research. Wind and tidal: PCT/GB2024/050216 unlinked (Edinburgh Innovations page removed).
- Remaining 403/999 answers are publisher and LinkedIn bot checks; spot-checked in a browser, they work.
- Published the link fixes; checked live.
- Google Search Console: added https://vortex-interaction-laboratory.github.io/ (URL prefix) in Ignazio's signed-in account, put the HTML-tag code in `site.json`, published, verified, submitted `sitemap.xml`. Bing waits for Ignazio to sign in at bing.com/webmasters.
- Bing Webmaster Tools: site added manually (import from Google declined, as it needs access to the Google account), `msvalidate.01` code in `site.json`, published, verified, sitemap submitted. Standing reminder removed from CLAUDE.md.

## 2026-12-08 (content checked against CV)

- Compared every page with the CV (Dec 2026). Publications: added Zhang et al. 2026 (Nature), Viola & Williamson 2027 (Annual Review, accepted) and Frankowski et al. 2026 (IMEJ, in press); corrected years/volumes of five entries. Fixed the duplicate DOI on the sail page (Souppez & Viola 2024 → Exp. Fluids).
- Research pages updated with 2024–2026 results: Morphing Blades (project ended 05/2025; passive pitch results, rubber blades, patents section, team), wind and tidal (tip cavitation), Dandidrone (results, team), aerodynamics, biomechanics (insects in updrafts), sail (Annual Review, canoe hulls), aerosol (BMJ Open protocol, sampler patent).
- Removed leftovers from the old site: 13 profiles ended with the next person's name, and Publications ended with a stray "[". Fixed "Voilab"/"VOILab" typos.
- People changes suggested by the CV left for Ignazio (see Current state). Not yet published.

## 2026-12-08 (SPADS PhD advert)

- Added the SPADS CDT PhD "Wind-dispersed sensing networks for defence and security" (Dr Anne Bernassau principal supervisor, with Prof. Viola; closes 31 Jan 2027) to Join us (`content/opportunities.md`). Published.

## 2026-12-10 (Pietro Cassottana added)

- Added PhD student Pietro Cassottana (University of Bologna, since November 2025) after Colin Kessler: profile `content/people/pietro-cassottana.md` with the bio Ignazio supplied, edited; photo cropped to 3:4. Visitors moved down one place (order 15–18). Email added. Published.

## 2026-12-10 (Pietro supervisors)

- Added Pietro Cassottana's supervisors (Prof. Viola, Prof. Alessandro Talamelli, Dr Guglielmo Minelli) to his profile. Published.
- Moved Dr Sergejs Afanasjevs and the four visiting researchers (Goyal, Ribaric, Laalej, Lugaresi) to Alumni; removed their profiles and photos and the Visiting researchers section of People. Published.

## 2026-12-10 (BBC interview on Media)

- Added the BBC World Service interview of 8 Dec 2026 on the Nature rubber-blades paper to Media (new Interviews section; 7-min, 3.4-MB mp3 in `assets/audio/`). Added an `{{audio}}` component to `build.py` and its style to `style.css`; Media now has Interviews, Videos and Images headings. Published.
- Ignazio: publish requested changes without asking each time (CLAUDE.md updated).
- Ignazio: after every publish, check the live text and links of the changed pages (CLAUDE.md updated). Media checked live: caption correct, 19 links fine apart from the known anti-bot answers (LinkedIn, Research Explorer).
- Corrected the interview caption: the interviewee is Dr Zhehong "Wilson" Zhang (first author), not Prof. Viola. Published.
