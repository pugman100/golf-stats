# History and decisions

A summary of the project's conversations and commits. Dates are UTC. Requests are Matthew's unless marked otherwise.

## 2026-12-13: first version
- Asked for a web app for iPhone with player info, a wedge chart with distances for all clubs, club membership and member number.
- Asked for a metres/yards toggle and a converter in both directions.
- Asked for a round log with date, course, score and score to par, summarised as number of rounds, average to par and best round.
- The app was first hosted inside Claude.

## 2026-12-14, morning: rounds, schedule and own website
- Membership made optional, and 9-hole rounds (front or back) added.
- Optional round stats added: greens in regulation, birdies, bogeys, double bogeys or worse, pars, then eagles.
- Handedness moved to small text under the handicap index.
- PDF sharing added for distances and rounds. **Decision:** recipients must not need the app, so it shares files, not links.
- Log a round: course name made larger than date, and overlapping fields fixed.
- Schedule tab added, later grouped by month.
- **Problem:** the home screen version lost everything when closed, because storage inside Claude's page is not kept. **Decision:** move to GitHub Pages with no sign-in, data on the phone, plus backup and restore. Matthew created this repository.
- Course rating added.
- **Bug fixed:** best round ignored 9-hole rounds. It is now the lowest score to par across all rounds.
- Update bar added, so home screen users get new versions.
- Date entry changed to day, month and year wheels.

## 2026-12-14, evening: swing videos and practice
- Swing tab added: four clubs, dated videos, 5 earlier versions each. Matthew asked for a suggested history tool, which became the date row, compare and slow motion. The 2×2 layout was approved.
- Membership, then distances, moved into Player to make room. Tab order set to Player, Practice, Swing, Rounds, Schedule.
- PEI test added, replacing an Excel sheet. Part A confirmed as 5 shots.
- PEI changes: archive with the latest result on top, PDF sharing, no "Straight" button (a straight shot is 0 off line), a larger Save shot button, deleting unfinished tests, and **average instead of median PEI as the yellow headline**.
- **Problem:** a finished test was missing after an update. The cause was not found. A second copy of all data is now kept in IndexedDB.
- Player details locked behind an Edit button, because they were too easy to change by mistake.
- A screen with the target carry added between parts A and B.
- App renamed from "Golf stats" to **"Golf Stats"**.
- Swing videos included in backups as a zip.
- NTG golf slagtest added from a second Excel sheet, then renamed "NTG golf test". Distance is shown as % long or short, with larger long/short and left/right labels.
- Discussed the App Store, payment and a free version with limits (see BACKLOG).

## 2026-12-15: courses
- Asked whether open course data exists. Only names and locations were found to be openly available, not ratings and slopes.
- Supplied a spreadsheet of Norwegian courses and asked for My courses, a choice of tee, nearest courses, and a sheet that can be updated without breaking the app. **Decision:** keep the sheet in this repository and rebuild the list automatically.
- Wanted to try it before it went live, so `preview/` was added.
- "e.g." replaced by "For example", or "Example" in narrow fields, across the app.
- [Pull request 1](https://github.com/pugman100/golf-stats/pull/1) merged: My courses.
- [Pull request 2](https://github.com/pugman100/golf-stats/pull/2) merged: "NTG golf test" renamed **"Distance Control Test"**, and "Percentage Error Index" added under the PEI test title.
- Asked to always be told when a change is done.

## 2026-12-29: handover
- Asked for the specification, log, unbuilt features and definitions to be put in this repository, so another Claude can take over. These documents were written, with no change to the app.
