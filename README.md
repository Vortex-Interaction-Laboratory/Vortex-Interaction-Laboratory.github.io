# VOILAb website

The website of VOILAb, the Vortex Interaction Laboratory at the University of Edinburgh.

## How it works

- Every page is a Markdown text file in `content/`. Its address follows its file name:
  `content/research/aerodynamics.md` becomes `/research/aerodynamics/`.
- `python3 build.py` turns the pages into the finished website in `docs/`, which GitHub Pages publishes.
  It needs only Python 3, which every Mac already has.
- `python3 build.py --serve` builds the site and shows it at http://localhost:8000.

## Editing a page

Open the `.md` file in any text editor. The top of each file, between the `---` lines, holds the page settings:

```
---
title: Aerodynamics          # page title
eyebrow: Research theme      # small label above the title
lead: One-line introduction  # shown under the title
banner: /assets/images/...   # optional wide picture behind the title
---
```

Below that, write normal text. Blank lines separate paragraphs.

| To get | Write |
|---|---|
| A heading | `## Heading` (or `###` for a smaller one) |
| A link | `[link text](https://example.com)` |
| Bold, italic | `**bold**`, `*italic*` |
| A bullet list | lines starting with `- ` |
| A picture with caption | `{{figure /assets/images/research/name.jpg "Caption"}}` |
| A YouTube video | `{{video VIDEO_ID "Caption"}}` (the ID is the part after `watch?v=`) |
| A menu of the page's sections | `{{toc}}` |

Put components such as `{{figure}}` and `{{video}}` on a line of their own.

## Adding a person

Copy a file in `content/people/`, rename it after the person (for example `jane-smith.md`), and edit the settings:
`title` (name), `group` (one of: Group lead, Research associates, PhD students, Visiting researchers),
`role`, `affiliation` (the person's institution; separate several with `;`), `order` (position in the list), `photo` and `email` (several addresses also separated with `;`). Put the portrait in `assets/images/people/`,
ideally 720 × 900 pixels. When someone leaves, delete their file and add a line to `content/people/alumni.md`.

## Adding a research theme or project

Create a file in `content/research/` with `kind: theme` (or `kind: project` for a flagship project),
an `order`, a `summary` and an `image`. It appears automatically on the home and research pages.

## Publishing

After editing, run `python3 build.py`, check the result with `python3 build.py --serve`, then commit and push
the changes (including the `docs/` folder) to GitHub. The site updates within a minute or two.
