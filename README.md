# Golf Stats

A web app for iPhone to keep golf stats: player details, a PEI practice test, a club distance (wedge) chart with a metres/yards converter, a round log with summary stats, a schedule of upcoming events, swing videos with history, and club memberships.

- Data is stored on each person's own phone (no sign-in). Use **Back up** on the Player tab to save or move it (as a .zip when swing videos are included).
- Distance chart and round log can be shared as PDF through the iPhone share sheet (Mail, Messages, AirDrop).
- Add it to the home screen from Safari: Share, then Add to Home Screen. It works offline after the first visit.

Working on this project? Start with [CLAUDE.md](CLAUDE.md), then [docs/](docs/).

Hosted with GitHub Pages from the `main` branch. It is a single `index.html`, with `sw.js` for offline use and `manifest.json` for the home screen icon.

## Course list (My courses)

The Rounds tab has **My courses**, a course picker sorted by distance, and tee choice that fills in par, course rating and slope. The course data comes from the spreadsheet `data/norway-golf-courses.xlsx` (sheets **Courses** and **Tees**).

To update it, replace that file with a new version under the same name (on GitHub: open the `data` folder, **Add file > Upload files**). A GitHub Action (`.github/workflows/courses.yml`) then runs `tools/build_courses.py` and commits a fresh `courses.json`, which the app reads. Columns are matched by their header name, so new rows and new columns are fine; rows the script cannot use are skipped and listed as warnings in the Action log.
