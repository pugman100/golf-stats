# Golf Stats: start here

Golf Stats is a web app, built for iPhone, for tracking golf: player details, club distances, practice tests, swing videos, rounds and a schedule. The owner is Matthew (GitHub `pugman100`). Matthew describes what is wanted in plain language, and Claude does all the coding, testing and publishing.

- **Live app:** https://pugman100.github.io/golf-stats/ (GitHub Pages, branch `main`, folder `/`)
- **This repository is public.** So is everything in it, including these documents.

## Read next

| Document | What it holds |
| --- | --- |
| [docs/SPEC.md](docs/SPEC.md) | What the app does today: every tab, field, formula, and how data is stored |
| [docs/BACKLOG.md](docs/BACKLOG.md) | Discussed but not built, open questions, and known gaps |
| [docs/HISTORY.md](docs/HISTORY.md) | Log of what Matthew asked for, what was done, and why |
| [docs/SETUP.md](docs/SETUP.md) | Connecting a new Claude account, publishing, and testing |

Read SPEC before changing the app. Update the matching document in the same change that alters a feature, settles a question or adds an idea.

## How Matthew wants to work

- **Always say when a change is live.** Matthew has asked for this more than once.
- **Small changes** can be merged straight to live. For bigger features, Matthew has wanted to try them on the phone first, then say "merge".
- Matthew tests on an iPhone, using the home screen app. Give steps for iPhone, and say what was not tested on a real one.
- In input fields, write hints as "For example ...". Where the field is too narrow, use "Example ...". Never "e.g.".
- Make reasonable choices, then list them so Matthew can correct them.
- Practice tests should feel like step-by-step data entry, one shot at a time, not like a spreadsheet. New tests follow the PEI test's flow.
- People who receive a shared PDF must not need the app.

## Rules that protect people's data

- All user data lives on each person's phone. There is no server and no sign-in, so a bad change cannot be repaired from here.
- Never rename or remove a stored field, key or id without code that reads the old form too. The stored formats are in SPEC.
- Changing the site address (renaming the repository, or a custom domain) cuts people off from their saved data. They must back up first and restore after.
- Never commit personal data: names, contact details, member numbers, backups, real test results or original spreadsheets with people's names in them.

## Making a change

1. Edit `index.html`. It holds all the HTML, CSS and JavaScript. There is no build step.
2. **Bump two versions**, or phones will not get the update:
   - `<meta name="app-version" content="YYYY-MM-DD.N">` in `index.html`. This triggers the "A new version is ready" bar.
   - `const C='golf-stats-vN'` in `sw.js`. This replaces the offline cache.
3. Test at iPhone size (see SETUP).
4. Open a pull request, and merge it when Matthew approves or it falls under the small changes rule.
5. Wait for the "pages build and deployment" run to succeed, then tell Matthew it is live.

Changes to documents only do not need the version bumps.

## Files

| Path | Purpose |
| --- | --- |
| `index.html` | The whole app |
| `sw.js` | Offline support and caching |
| `manifest.json`, `icon-*.png` | Home screen name and icon |
| `data/norway-golf-courses.xlsx` | The course spreadsheet, which Matthew keeps updating |
| `tools/build_courses.py` | Turns the spreadsheet into `courses.json` |
| `courses.json` | Generated course list. Do not edit by hand |
| `.github/workflows/courses.yml` | Runs the build script when the spreadsheet or script changes on `main` |
| `preview/` | Old trial copy of the app (see BACKLOG) |
