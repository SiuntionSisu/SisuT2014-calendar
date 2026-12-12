# Sisu T2014 calendar

Event calendar for the Siuntion Sisu T2014 girls' team (born 2014). Players and parents read it on their phones, in Finnish.

## Status
Empty so far. A sister project, BK46SisuT2014/calendar, already does the same thing for the BK-46/Siuntion Sisu YJ joint team: it builds a static page from a myClub `.ics` feed with Python's standard library and deploys it to GitHub Pages three times a day. Agree with the maintainer whether to reuse that approach before writing code.

## What it needs
- Events from Sisu's myClub: trainings, games, tournaments and other events, with type, time, place and notes.
- The page must make clear that the coaches name the participants for each event: an event on the calendar is not open to everyone.
- Finnish only. Times are Europe/Helsinki. Dates as 4.12.2026.
- Mobile first, readable in light and dark mode, accessible (contrast, focus states, real buttons).
- Siuntion Sisu colours: navy #385080 and light blue #58B0E8.

## Rules
- The page is public. Never commit the `.ics` link, `.ics` files, e-mail addresses, phone numbers, children's names or other personal data. Strip them from every text that reaches the page.
- Keep it small, with few dependencies, so a volunteer can maintain it.

## Workflow
- Work on a branch and open a pull request. The maintainer reviews everything before merge; never push to `main`.
- Commit messages in English.
