"""Build data/*.csv from the Arms Control Association's "The Nuclear Testing Tally" page in archive/.
    python3 scripts/build.py        (standard library only)

archive/aca-tally.html is https://www.armscontrol.org/factsheets/nuclear-testing-tally as downloaded
(not committed: the page text is the ACA's; its sha256 is in archive/SHA256SUMS). Only the numbers in
its two tables are read (facts):
  data/nuclear-tests-by-year.csv          tests per year by country, 1945-2017 (long format)
  data/nuclear-tests-by-type.csv          atmospheric and underground totals by country
Rows the page groups because no country tested (1999-2005, 2007-2008) are expanded to one zero row per
year; the last row, "2018-", has zero tests for every country and is not given a year. A blank cell
(a country that had not yet tested) gets no row.
The build stops if a table's header changes, a year is missing, or the per-year counts do not add up
to the table's totals.
"""
import csv, html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
COUNTRIES = ["United States", "USSR/ Russia", "United Kingdom", "France", "China", "India", "Pakistan", "North Korea"]
NAMES = {"USSR/ Russia": "USSR/Russia"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


def num(s):
    s = re.sub(r"\(.*?\)", "", s).replace(",", "").strip()
    return int(s) if s.isdigit() else None


page = (ROOT / "archive" / "aca-tally.html").read_text(encoding="utf-8", errors="replace")
tables = []
for tb in re.findall(r"<table.*?</table>", page, re.S):
    # Footnote marks are <sup>n</sup>; drop them so "0<sup>3</sup>" reads 0, not 3 or 03.
    rows = [[html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<sup>.*?</sup>", "", c, flags=re.S))).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S)]
            for r in re.findall(r"<tr.*?</tr>", tb, re.S)]
    tables.append(rows)
by_type = next((t for t in tables if t[0][0] == "Type of Test"), None)
by_year = next((t for t in tables if t[0][0] == "Year"), None)
if not by_type or not by_year or by_type[0][1:] != COUNTRIES + ["Total"] or by_year[0][1:] != COUNTRIES + ["Total"]:
    fail("table headers changed")

years, totals = [], None
for r in by_year[1:]:
    if r[0] == "Total":
        totals = [num(v) for v in r[1:]]
        continue
    if r[0] == "2018-":
        if any(num(v) for v in r[1:]):
            fail("tests after 2017")
        continue
    if re.fullmatch(r"\d{4}-\d{4}", r[0]):  # grouped years with no tests, e.g. 1999-2005
        if any(num(v) for v in r[1:]):
            fail(f"grouped row {r[0]} has tests")
        span = range(int(r[0][:4]), int(r[0][5:]) + 1)
    else:
        span = [int(r[0])]
    for y in span:
        for c, v in zip(COUNTRIES, r[1:9]):
            if v != "":
                years.append({"year": y, "country": NAMES.get(c, c), "tests": num(v)})
ys = sorted({x["year"] for x in years})
if ys != list(range(1945, 2018)):
    fail(f"years {ys[0]}-{ys[-1]}")
for c, t in zip(COUNTRIES, totals):
    s = sum(x["tests"] for x in years if x["country"] == NAMES.get(c, c))
    if s != t:
        fail(f"{c}: years add to {s}, table total {t}")

types = []
for r in by_type[1:]:
    if r[0] in ("Atmospheric", "Underground"):
        for c, v in zip(COUNTRIES, r[1:9]):
            types.append({"country": NAMES.get(c, c), "test_type": r[0].lower(), "tests": num(v)})


def write(name, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows")


write("nuclear-tests-by-year.csv", years)
write("nuclear-tests-by-type.csv", types)
