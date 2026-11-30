#!/usr/bin/env python3
"""Build the calendar PDF from the Markdown source.
Usage: python3 build.py [--children "Ava, Ben & Cleo"] [--year 2026] [--out spideys-christmas-calendar.pdf]
Needs: pandoc (pypandoc_binary works) and Playwright with Chromium. Nothing is sent anywhere."""
import argparse, datetime, pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("--children", default="")
ap.add_argument("--year", type=int, default=datetime.date.today().year)
ap.add_argument("--out", default="spideys-christmas-calendar.pdf")
a = ap.parse_args()
src = (HERE / "spideys-christmas-calendar.md").read_text(encoding="utf-8")
names = a.children.strip()
if names:
    src = src.replace("{{CHILDREN}}", names)
else:                                   # neutral wording when no names are given
    src = src.replace("Dear {{CHILDREN}},", "Dear children,").replace("Merry Christmas, {{CHILDREN}}.", "Merry Christmas, children.")
    src = src.replace("Each of you ({{CHILDREN}}, and both parents too)", "Each of you (children and parents too)")
    src = src.replace("Then everyone ({{CHILDREN}} and both parents)", "Then everyone (children and parents)")
    src = src.replace("{{CHILDREN}} and both parents", "the children and both parents").replace("{{CHILDREN}}", "the children")
src = src.replace("{{YEAR}}", str(a.year)).replace("{{NEXT_YEAR}}", str(a.year + 1))
tmp = HERE / "_build"; tmp.mkdir(exist_ok=True)
(tmp / "in.md").write_text(src, encoding="utf-8")
import pypandoc
pypandoc.convert_file(str(tmp / "in.md"), "html5", outputfile=str(tmp / "calendar.html"),
    extra_args=["--standalone", "--embed-resources", f"--resource-path={HERE}", f"--css={HERE / 'style.css'}", "-f", "markdown+fenced_divs+pipe_tables+grid_tables"])
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto((tmp / "calendar.html").as_uri()); pg.wait_for_load_state("networkidle")
    pg.pdf(path=str(HERE / a.out), format="A4", print_background=True, margin=dict(top="16mm", bottom="16mm", left="16mm", right="16mm"),
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#999">Page <span class="pageNumber"></span> of <span class="totalPages"></span></div>')
    b.close()
print("built", HERE / a.out)
