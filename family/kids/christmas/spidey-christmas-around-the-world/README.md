# Spidey's Christmas Around the World

![Spidey ready for a Christmas adventure](img/day00.jpg)

**A free, illustrated Advent calendar for curious children and their families.**

Every December day, a little travelling spider sends a letter, shares a Christmas story from another country, and invites the family to enjoy something together. Read aloud, discover a tradition, make something, bake a treat or simply enjoy a quiet moment.

[**Download the printable A4 calendar**](spideys-christmas-calendar.pdf) · [Customize the editable edition](spideys-christmas-calendar.md)

## What is inside

| Experience | What you get |
|---|---|
| Christmas around the world | 24 daily letters and stories inspired by literature, folklore and local traditions |
| Family time | Crafts, games, small acts of kindness and flexible activities |
| Christmas baking | Recipes for cinnamon buns, caramel popcorn, rice pudding, cookies and royal icing |
| Conversations with Spidey | Friendly invitations to share personal stories and voice notes |
| Make it your own | Editable Canadian English text, adaptable names and year |

## A little look inside

| A winter adventure | Christmas in Catalonia | Christmas by the sea |
|---|---|---|
| ![A snowy Canadian prairie](img/day01.jpg) | ![The Catalan Christmas log](img/day08.jpg) | ![A summer Christmas in Australia](img/day21.jpg) |

## Start on December 1

Print the calendar, give the children one letter each day, read the accompanying story together, and choose the activity that suits your time and energy. Keep the closing message until after the story. Dates are written as day and month so the resource can be reused.

## What is in this repository
| file | what it is |
|---|---|
| `spideys-christmas-calendar.md` | the whole calendar as editable Markdown (pandoc "fenced divs") |
| `spideys-christmas-calendar.pdf` | a ready-to-print PDF (A4), built from the Markdown |
| `img/` | 24 illustrations (cover + 23 days; see `RIGHTS.md`; day 5 has no picture yet) |
| `build.py`, `style.css` | rebuild the PDF with your own names and year |
| `RIGHTS.md` | where every story comes from, its rights status and the licence of each part |
| `EDITORIAL-CHECKLIST.md` | the checklist we used to check facts, tone and cultural claims |
| `LICENSE` | the standard CC BY 4.0 legal text |
| `CREDITS.md` | copyright, who made it (Claude Code, ChatGPT, Grok) and who approved it |

## Adapt it to your own family and calendar
The calendar is a **starting point**, not a fixed schedule. The best way to use it is to fit it to the real December of your family:
1. **Look at your own calendar first** (paper, phone or shared family calendar). Mark the days that are already full: school events, lessons, sports, concerts, visits, trips, late work.
2. **Swap days, don't skip them.** Each day is independent: move a heavy activity (baking, crafts) to a free evening and put a light one (the story only, a song, a question) on a busy day. The "For grown-ups" lines say which days are easy to shorten.
3. **Make it yours.** Replace the template names and year (see below), add your own traditions, outings and family dates, remove what does not fit your faith, culture or budget, and change the treats to what you have.
4. **If you use an AI assistant that can see your calendar** (for example Claude, ChatGPT or Gemini with the Google Calendar or Outlook connector turned on), let it do the checking directly. Give it the Markdown file and this prompt:

   > *Read the calendar I have connected, only the events from 1 to 24 December (title, date, time and who is invited; ignore everything else). Mark each day as FREE, BUSY or FULL (for example school events, lessons, sports, appointments, trips, late work). Then adapt the attached Advent calendar to my family: keep one story and one small activity per day, move the longest activities (baking, crafts, games night) to my free evenings, put the lightest ones (story only, a song, a question) on busy days, and drop or replace anything that clashes. Keep Day 24 on 24 December and keep every day that names a real festival date (for example Days 5, 6, 7, 8, 13 and 23) on that date. Show me the new order as a table with the reason for each change. **Do not add, change or delete any calendar event until I say yes.** When I approve, add one short all-day or evening event per day, titled with the story name, and nothing else.*

   Why this works: the assistant sees your real December, so you do not have to type it in. Only share what you are comfortable with, and never publish the adapted version with your family's details in it. If your assistant cannot read your calendar, copy the December events into the chat instead.
5. **Sharing your version?** Please remove names, addresses, schedules and photos of children first.

## Fill in the names and rebuild
The text contains three template fields. Without options the PDF says "children" and uses the current year.
```
pip install pypandoc_binary playwright && python -m playwright install chromium
python3 build.py --children "Ava, Ben & Cleo" --year 2027 --out our-calendar.pdf
```
Edit the Markdown first if you want to add your own days off, outings, treats or traditions. The "For grown-ups" lines are suggestions, not rules.

## Honest notes
* Eleven items are **retellings of public-domain tales or traditional legends** (see `RIGHTS.md`); the rest are **new stories inspired by customs and folklore**. None is a translation of a modern published story.
* The illustrations are **AI-assisted** and are marked as such in `RIGHTS.md`.
* Some traditions vary from family to family; the calendar uses one common version and says so. Religious elements are explained as culture and history.
* Please report mistakes through the repository issues; factual corrections are very welcome.

Made by a family for families. Not affiliated with any publisher, brand or character owner.
