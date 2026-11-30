# Spidey's Christmas Around the World

A free, printable **24-day Advent calendar for families**. Each day has a letter from Spidey the spider, a short story from a different country, a small message and an easy family activity (most take 10–45 minutes, with flexible swaps for busy days). Written in Canadian English, for children roughly 6–12 with a parent or carer reading along.

Day 1 starts on **1 December**. Dates are written as day/month only, so you can reuse the calendar every year.

## What is in this repository
| file | what it is |
|---|---|
| `spideys-christmas-calendar.md` | the whole calendar as editable Markdown (pandoc "fenced divs") |
| `spideys-christmas-calendar.pdf` | a ready-to-print PDF (A4), built from the Markdown |
| `img/` | 24 illustrations (cover + 23 days; see `RIGHTS.md`; day 5 has no picture yet) |
| `build.py`, `style.css` | rebuild the PDF with your own names and year |
| `RIGHTS.md` | where every story comes from, its rights status and the licence of each part |
| `EDITORIAL-CHECKLIST.md` | the checklist we used to check facts, tone and cultural claims |
| `LICENSE` | licence of our own text and assets |

## Adapt it to your own family and calendar
The calendar is a **starting point**, not a fixed schedule. The best way to use it is to fit it to the real December of your family:
1. **Look at your own calendar first** (paper, phone or shared family calendar). Mark the days that are already full: school events, lessons, sports, concerts, visits, trips, late work.
2. **Swap days, don't skip them.** Each day is independent: move a heavy activity (baking, crafts) to a free evening and put a light one (the story only, a song, a question) on a busy day. The "For grown-ups" lines say which days are easy to shorten.
3. **Make it yours.** Replace the template names and year (see below), add your own traditions, outings and family dates, remove what does not fit your faith, culture or budget, and change the treats to what you have.
4. **If you use an AI assistant:** give it this Markdown file plus your calendar for December (only what you are happy to share) and ask: "Reorder and adapt this Advent calendar to my family's December: keep one story and one small activity per day, put the longest activities on my free days, and leave out anything that clashes." Check its result, and keep your family's private details out of anything you share publicly.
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
