# Vernon Midwifery Handouts

Read `docs/PLAN.md` before starting any task. It has the scope, content map and content inventory.

## What this is
Mobile-first PWA holding client education handouts for Vernon Midwifery. Static site on GitHub Pages.
No client data, no logins, no analytics. Content is general education only.

## Medical device boundary (do not cross)
- Every reader sees the same content. No symptom checkers, calculators, triage or personalized advice.
- Call it "client education." Never use "assess," "diagnose" or "decide" in names, descriptions, the manifest or page text.
- If a task would add anything interactive beyond navigation and search, stop and ask first.

## Stack
- Vanilla HTML/CSS/JS. No frameworks.
- Handouts in Markdown with front matter, in language folders: `handouts/en/<slug>.md`
- A Python build script (`build.py`) turns the Markdown into ready-made HTML pages plus a search index, in `_site/`. Never commit `_site/`. Keep dependencies to `markdown` and `PyYAML`, pinned in `requirements.txt`.
- GitHub Actions on the GitHub mirror runs the build on every push to main and deploys `_site/` to GitHub Pages.
- Search runs in the browser against the prebuilt index, so it works offline.
- Interface text in `strings/<lang>.json`, never hard-coded in HTML
- Noto Sans font family, loading only the scripts a page needs
- CSS uses logical properties (`margin-inline-start`, `text-align: start`), never `left`/`right`, so right-to-left languages work
- Service worker for offline use. Bump the cache version on every content change.

## Navigation
- Home page has a By visit / By topic toggle. Remember the choice in localStorage (wrapped in try/catch) and accept `?view=visit` or `?view=topic` in the URL.
- Short, stable URLs for every handout and visit page. They get printed on QR codes and NFC tags, so never rename a slug without a redirect.

## Handout front matter
```yaml
title: Early labour coping
slug: early-labour
topics: [labour]
visits: [37wk]
last_reviewed: 2026-12-14
source_version: 1   # bump when English content changes; translations compare against it
```

## Content rules
- Evidence-based only. Flag homeopathy, herbal remedies, tinctures, essential oils, supplements without evidence, and chiropractic or acupuncture claims. Never add them.
- Plain language, short sentences, concrete numbers and steps. Avoid frequent em dashes.
- Gender-neutral language everywhere: "you," "parent," "pregnant person," never "women" or "mother." One exception: keep "breastfeeding" for simplicity. The Client Handbook explains that it is shorthand for breast/chestfeeding.
- Every handout ends with "When to call your midwife" and the disclaimer.
- Other publishers' handouts are link cards only (title, publisher, one-line summary, URL). Never copy their text into the app.
- Prefer BC sources (HealthLinkBC, ImmunizeBC, Perinatal Services BC) over Alberta ones.

## Translations (v2, but build for them now)
- English is the source of truth.
- Translations only publish after human review.
- Missing translation: show English with a note, never a blank page.
- Outdated translation (lower `source_version` than English): show an "older version" flag.

## Workflow
- Feature branch per task. Never commit straight to main.
- Test at 375px wide before calling anything done.
- Teal brand colour, large tap targets, body text 16px minimum.
- The repo lives on Forgejo at git.floppy.men (remote "origin", HTTPS). Forgejo will push-mirror main to GitHub later, and GitHub Pages serves the site. Never push to GitHub directly.
- Forgejo Actions runs a build check only (`.forgejo/workflows/check.yml`), which publishes nothing. Because that folder exists, Forgejo ignores `.github/workflows`, so `pages.yml` only runs on GitHub.
- Live site: https://learn.vernonmidwifery.com. The custom domain is configured in the GitHub repo's Pages settings, not in a file. Deploys come from GitHub Actions, which ignore CNAME files, so don't add one.
