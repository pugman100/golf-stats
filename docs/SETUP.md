# Setup: Claude, publishing and testing

## Connect a new Claude account

1. In the new Claude account, open https://claude.ai/connect-github and connect the GitHub account `pugman100`.
2. On the same page, make sure the Claude GitHub App is installed and allowed to use `golf-stats`.
3. Create a project and add the repository `pugman100/golf-stats` to it.
4. Send this first message:

   > Read CLAUDE.md and the documents in docs/ in pugman100/golf-stats. You are taking over this project. Summarise what the app does, how I like to work, and the open questions, before changing anything.

The live app does not depend on any Claude account. It runs from GitHub Pages, and players' data is on their phones.

## Publishing

GitHub Pages publishes the root of `main` a minute or two after each push. The setting is under Settings > Pages in the repository. The workflow "Build course list" also needs permission to push to `main`, which it has.

## Run it locally

```
python3 -m http.server 8000
```

Open http://localhost:8000 at iPhone size (390 × 844). A plain server is enough, but opening the file directly is not, because the course list and offline support need a server. PDF and zip features need access to `cdn.jsdelivr.net`.

There is no automated test suite. Check changes in a browser (Playwright with an iPhone profile works well), and look for errors in the console. Useful checks:

- Data saved before the change still loads.
- Back up, clear the site's data, then restore.
- The PEI check values in SPEC.
- Light and dark mode, and a 375-point-wide screen.

The app's variables are inside a block, so they cannot be reached from the console. Read `localStorage['golfstats.v1']` instead.

## Rebuild the course list by hand

```
pip install openpyxl
python tools/build_courses.py data/norway-golf-courses.xlsx courses.json
```

This normally happens by itself when the spreadsheet changes on `main`.
