# Backlog: discussed or defined, not built

As of 2026-12-29. Nothing here is approved to build unless it says so. Ask Matthew before starting.

## Asked for, waiting on details

### More practice tests
Matthew said Practice will hold several tests and exercises. Two are built. Each new one should follow the PEI flow: setup, one shot at a time, saved after each shot, result, archive, PDF. Matthew has supplied an Excel sheet for each test so far, and the app's numbers were checked against the sheet's example.

### Course spreadsheet updates
Matthew plans to keep adding course and tee data. On 2026-12-15, 66 of the 170 courses had no tee data.

## Defined ideas

### Native iPhone app on the App Store
Matthew asked what it would take. The proposed plan:
1. An Apple Developer Program membership and a Mac with Xcode. Whether Matthew has a Mac was asked and not answered.
2. Wrap the current code with Capacitor. The app would then store data and videos itself, which is safer than browser storage.
3. Add native touches so Apple does not reject it as a wrapped website: share sheet, Files for videos and backups, haptics, perhaps iCloud backup.
4. Write a privacy policy page, screenshots, description and support contact.
5. Test through TestFlight, then release.

Moving existing users needs a backup from the web app and a restore in the new one.

### Charging for the app
Matthew asked about payment, and whether testing could be free with saving limited. Claude recommended a free app with a one-time unlock through Apple's in-app purchase, with a Restore purchase button. Check Apple's current terms first.

Suggested limits, **not confirmed by Matthew**:

| Feature | Free | Unlocked |
| --- | --- | --- |
| PEI and Distance Control tests | Full test and result, only the latest kept | Archive, history |
| Rounds | 3 or 5 saved (Matthew mentioned 3) | Unlimited |
| Swing videos | One per club | History and compare |
| Player, distances, schedule | Free | Free |
| PDF sharing | No | Yes |

Claude offered to build the limits in the web app behind a switch that starts off. Matthew has not replied. Do not limit anything for existing users without asking.

### Accounts and sync between devices
There is no sign-in by design. A login service such as Supabase or Firebase was mentioned as a later step. It would add a server, accounts and privacy duties.

### Score differential
Offered when course rating was added. Rating and slope are both stored now, so for 18 holes it can be calculated as `(113 ÷ slope) × (score − course rating)`. A real handicap differential also needs the adjusted gross score, which the app does not record.

### Courses outside Norway
No free, open worldwide source was found for ratings and slopes. GolfCourseAPI.com was named as an option with a free tier and patchy cover outside the US. It would need an API key, which cannot be kept secret in a public web app without a server.

## Open questions for Matthew

1. **Remove `preview/`?** It was a trial copy for My courses, which is now live. Asked on 2026-12-15, no answer. It is out of date and shares saved data with the live app, so removing it is recommended.
2. **Distance Control, shot 17:** the boys Excel counts it as wedge for PEI only. The app counts it as full everywhere. Matthew was told and has not objected or confirmed.
3. **Extra player fields:** handicap ID, date of birth, phone, email, ball and glove size were Claude's additions, as were the wedge part-swing distances. Matthew has not confirmed whether to keep them.

## Known gaps

- **Course data credit.** The spreadsheet's notes say Wikipedia (CC BY-SA 4.0) and Kartverket must be credited. The app does not show that credit yet.
- The round log PDF leaves out tee and slope.
- The hidden search description in `index.html` still says the app has three tabs.
- The first PEI test Matthew ran disappeared from the home screen app, and the cause was never found. The second copy in IndexedDB was added as protection. If it happens again, find out exactly what was done just before.
- Location, the share sheet, video handling and large backups were tested in a simulated phone only.
