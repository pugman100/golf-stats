# Specification: the app as it is today

Checked against the code on 2026-12-29 (app version `2026-12-15.3`, cache `golf-stats-v23`). If this and the code disagree, the code is right.

## Users

| User | What they do | Notes |
| --- | --- | --- |
| Player | Uses the app on their own iPhone | No account. Each phone holds only its own player's data |
| Tester | Same as a player, invited with the site link | Must not need a Claude account or see anything of Claude |
| PDF recipient, such as a coach or friend | Gets a PDF by Mail, Messages or AirDrop | Does not need the app |
| Owner (Matthew) | Decides features and updates the course spreadsheet | Has no access to other people's data |

There are no roles, logins or permissions in the app itself.

## Layout

The bottom bar has five tabs, in the order Matthew chose: **Player, Practice, Swing, Rounds, Schedule**. The app opens on Player. The header shows name, handicap index, handedness in small text below it, and home club if there is one.

Tabs use the address hash: `#player`, `#practice`, `#swing`, `#rounds`, `#schedule`. `#distances`, `#club` and `#backup` open Player and scroll to that part.

Look: deep green `#0f4d32`, red flag accent `#e63b2e`, Barlow Condensed headings and Inter text. It follows the phone's light or dark mode.

Every date is entered with three wheels: day, month, year. This replaced the iPhone calendar, which saved as soon as the month changed. Deleting anything offers Undo.

## Player tab

### Player details
All optional: full name, handicap index, handicap ID, plays (right- or left-handed), date of birth, mobile, email, ball, glove size.

Details are locked. **Edit** unlocks them, and **Save** or **Cancel** locks them again. Nothing saves while typing. A new user with no details starts unlocked.

### Distance chart
- Bars for carry (dark) and total with roll (light) for each club, with a yards/metres toggle.
- Club fields: name (required), loft, carry, total. Wedges can also have half swing and ¾ swing distances.
- An empty chart offers a standard 13-club bag, blank or with typical distances.
- It flags carry gaps over 20 yards and clubs within 4 yards of each other, and warns above 13 clubs.
- Clubs can be moved up or down. A new club with a carry is placed by distance.
- **Share as PDF.**
- **Converter:** type metres to get yards, or the reverse. It also names the club nearest to that distance.

### Club membership
The whole section is optional. Fields: golf club (required if adding one), member number, type, member since, renewal date, home club. Each club shows as a card with a large member number and a Copy button. It warns when renewal is 30 days away or less. Only one club can be the home club.

### Backup
- **Back up** saves a `.zip` with data and swing videos, or a `.json` with data only when videos are left out.
- **Restore** accepts both. It **replaces** all data on the phone, but adds videos to those already there. Undo is offered only when restoring a `.json`.

## Practice tab

### Definitions

| Term | Meaning |
| --- | --- |
| Carry | Distance through the air to landing, without roll |
| Off line (side) | Sideways distance from the target line, entered as a positive number plus Left or Right. 0 means on line |
| To target | `sqrt((target − carry)² + side²)` |
| PEI | Percentage Error Index: `to target ÷ target`. Lower is better |

### PEI test
Replaces an Excel sheet. It measures how well a player repeats the same shot.

1. **Setup:** club (required), date, metres or yards.
2. **Part A, 5 shots:** carry, with off line optional. The target is the average carry of the five. Off line in part A is not used in any calculation.
3. **Target screen:** shows the target carry large, with a **Start part B** button.
4. **Part B, 10 shots:** carry and off line are both required. Feedback appears after each shot. **Finish now** is available after 3 shots.
5. **Result:** **average PEI is the yellow headline** (Matthew's choice, instead of the median). Median PEI, average and median distance to target, and a shot map with 5% and 10% rings are also shown.

Check values: part A carries 110, 120, 113, 117, 120 give a target of 116. With part B of (112,2) (113,3) (114,4) (109,5) (120,4) (119,3) (120,2) (117,8) (113,5) (112,4), written as (carry, side), the average PEI is 4.8% and the median 4.4%. Average and median to target are 5.6 and 5.1.

### Distance Control Test
Also replaces an Excel sheet. It was called "NTG golf slagtest" and then "NTG golf test"; the code still uses `ntg` and `NTG_*`. The player chooses club and swing to match 18 set distances. It is in metres only.

| Shot | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Boys | 109 | 201 | 149 | 66 | 90 | 170 | 143 | 50 | 194 | 129 | 83 | 210 | 117 | 102 | 181 | 157 | 205 | 61 |
| Girls | 86 | 140 | 118 | 52 | 71 | 135 | 114 | 40 | 153 | 102 | 66 | 170 | 94 | 81 | 143 | 125 | 162 | 50 |

- **Wedge shots:** 1, 4, 5, 8, 10, 11, 13, 14, 18. **Full shots:** all others.
- **Setup:** boys or girls, date, place (optional), wind (optional).
- **Each shot:** carry and off line, with club and swing optional. **Finish now** is available after 3 shots.
- **Results** for total, wedge and full:
  - PEI: average of the shots' PEI. Total PEI is the yellow headline.
  - Distance: average of `carry ÷ target`, shown as "2.6% long" or "4% short", never as "102.6%".
  - Direction: average side, left negative and right positive, shown as metres left or right.

The original boys sheet counted shot 17 (205 m) in the wedge PEI, though it counted as full everywhere else. The app always counts it as full, so its wedge and full PEI differ from that sheet (see BACKLOG).

### Both tests
Each shot is saved at once, so a test can be closed and continued. Any shot can be corrected, and any test deleted, finished or not. The latest result shows at the top, with an archive below it, newest first. The archive can be filtered by club (PEI) or by boys/girls. Results can be shared as a PDF with the shot map.

## Swing tab
- Four portrait video slots in a 2×2 grid: Driver, Mid-iron, Wedge, Putter. The club name is above and the date below.
- Each slot keeps the latest video plus 5 earlier ones. Adding a seventh removes the oldest.
- The date is read from the MOV/MP4 file, then from the file's modified date. It can be changed.
- History is a row of dates, oldest on the left. **Compare** puts an older swing beside the latest. **Play** starts both together, at 1×, ½× or ¼×.
- Videos stay on the phone and are never uploaded.

## Rounds tab

### Log a round
- **Required:** course, date (starts on today), score, and 18 holes, front 9 or back 9 (starts on 18).
- **Optional:** tee, course par, course rating, slope, greens in regulation, eagles or better, birdies, pars, bogeys, double bogey or worse.
- Score to par is worked out from score and par. Without par, a round is left out of the averages and best round.
- Par, rating, slope and tee fill in from the last round at the same course with the same holes.

### Summary
- **Average to par** uses 18-hole rounds, with the 9-hole average shown separately. If there are only 9-hole rounds, those are used.
- **Best round** is the lowest score to par over **all** rounds, 9 and 18 holes together. Matthew asked for this: −4 beats E, and E beats +1.
- Also rounds played, GIR %, and totals with averages per round for eagles, birdies, pars, bogeys and doubles or worse. Each counts only rounds where the field was filled in.
- **Share as PDF.** The table does not include tee or slope.

### My courses
- Players add the courses they play most, from the Norway list or as their own entry. The whole list can be searched.
- Tapping a course shows its address, last round and tee table, and can start a new round.
- With location allowed, courses sort nearest first and a new round offers saved courses plus the 6 nearest others. Within 2 km of a course, it is chosen automatically. The app asks for location only when the player taps for it.
- Choosing a tee fills par, course rating and slope for 18 holes. For 9 holes it fills only slope, because the list's ratings are for 18. Missing data leaves fields blank.

### Course list
Built from the sheets **Courses** and **Tees** in `data/norway-golf-courses.xlsx`. On 2026-12-15 it had 170 courses, 104 of them with tee data, and 733 tee rows.

To update it, replace the file with a new version **under the same name** on `main`. The GitHub Action rebuilds `courses.json`. Columns are matched by header name, so rows and columns can be added freely. Other sheets are ignored, and unusable rows are skipped with a warning in the Action log. The accepted header names are in `ALIASES` in `tools/build_courses.py`.

Avoid changing a `course_id`, because saved courses and rounds refer to it. The sheet's **Notes** tab records the sources: Wikipedia (CC BY-SA 4.0), Kartverket, and the clubs' own slope tables.

## Schedule tab
Events have a description and date (required), and a course and note (optional). Upcoming events are soonest first, grouped by month, with a countdown that turns red within 14 days. Past events are folded away below.

## Data storage

The state is one object, `S`, saved in `localStorage` under `golfstats.v1`, with the save time in `golfstats.v1.t`. A second copy goes to IndexedDB: database `golfstats-videos` (version 2), store `state`, id `S`. On opening, the IndexedDB copy is used if it is newer. This was added after a finished test disappeared.

Other keys: `golfstats.loc` (last location) and `golfstats.locOk`. Neither is in backups.

| Part of `S` | Fields |
| --- | --- |
| `profile` | `name, hcp, hcpId, hand, dob, phone, email, ball, glove` |
| `settings` | `units`: `yd` or `m` |
| `clubs[id]` | `id, name, loft, carry, total, order, wedge, half, tq` (`tq` is ¾ swing). **Distances are always stored in yards** |
| `mems[id]` | `id, club, no, type, since, renew, home` |
| `rounds[id]` | `id, ts, date, course, cid, score, par, holes, cr, slope, tee, teeKey, gir, eag, bird, pars, bog, dbl` |
| `events[id]` | `id, desc, date, course, note` |
| `courses[id]` | `id, cid, name, added` (`cid` is `null` for a player's own course) |
| `practice[id]`, PEI | `id, test:'pei', club, date, unit, a[], b[], status, bStarted, fin, ts` |
| `practice[id]`, Distance Control | `id, test:'ntg', set, date, place, wind, unit:'m', shots[], status, fin, ts` |

- `holes` is `18`, `front` or `back`. Rounds without it are 18 holes.
- `teeKey` is `layout|tee|gender`. `cid` is the `course_id` from the spreadsheet.
- A shot is `{c, s, d}`: carry, side, and direction `L`, `R` or `0`. Distance Control shots may also have `club`.
- PEI `status` is `a`, `b` or `done`. Distance Control `status` is `go` or `done`. `fin` marks a test finished early.
- PEI distances are stored in the test's own `unit`.
- Dates are `YYYY-MM-DD`.
- Videos are in the same IndexedDB database, store `v`: `{id, club, date, added, type, name, blob}`, where `club` is `driver`, `mid`, `wedge` or `putter`.

A backup is `{app:'golf-stats', v:1, saved, data:S}`. The zip holds it as `golf-stats-data.json`, plus `golf-stats-videos.json` and a `videos/` folder.

## Technical notes
- Libraries load from jsDelivr: jsPDF 2.5.1, jspdf-autotable 3.8.2, and JSZip 3.10.1 when needed. Fonts come from Google Fonts.
- PDFs and backups use the iPhone share sheet, or a normal download where that is missing.
- The service worker fetches the page and `courses.json` from the network first and falls back to the cached copy offline. Other files come from the cache first.
- The app checks for a new version on opening and when it returns to the front, at most once a minute.
- `STANDALONE` in the code is true on the app's own site. The other branch, using `window.claude`, supported an early version hosted inside Claude. That version is no longer updated.
- Safari and the home screen app keep separate data on the same phone. Deleting the home screen icon deletes its data.
