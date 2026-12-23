"""Build data/ from archive/: people moving to and from Ireland, in years to the end of April.
    python3 scripts/build.py        (standard library only)
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FLOWS = {"Immigrants: All origins": "arrived", "Emigrants: All destinations": "left", "Net migration": "net"}
PLACES = {"All countries": "All countries", "United Kingdom (1)": "United Kingdom",
          "EU14 excl Irl (countries in the EU pre 2004 excluding UK & Ireland)": "EU members from before 2004",
          "EU15 to EU27 (accession countries joined post 2004)": "EU members since 2004",
          "United States": "United States", "Canada": "Canada", "Australia": "Australia", "Other countries (23)": "Other countries"}
CITIZENS = {"All Countries": "All", "Ireland": "Irish", "United Kingdom": "British",
            "EU14 excl Irl (countries in the EU pre 2004 excluding UK & Ireland)": "EU members from before 2004",
            "EU15 to EU27 (accession countries joined post 2004)": "EU members since 2004",
            "All countries excluding Ireland,United Kingdom and EU272020": "Other countries"}


def stop(msg):
    raise SystemExit("build: " + msg)


def read(table):
    rows = list(csv.DictReader(open(ROOT / "archive" / f"{table}.csv", encoding="utf-8-sig")))
    if {r["UNIT"] for r in rows} != {"Thousand"}:
        stop(f"{table}: the unit has changed")
    return rows


num = lambda s: round(float(s) * 1000) if s else None  # published in thousands to one decimal
cell = lambda v: "" if v is None else v

flow = {}
for r in read("PEA18"):
    if r["Country"] not in PLACES or r["Origin or Destination"] not in FLOWS:
        stop(f"PEA18: new group {r['Country']} / {r['Origin or Destination']}")
    flow[r["Sex"], PLACES[r["Country"]], int(r["Year"]), FLOWS[r["Origin or Destination"]]] = num(r["VALUE"])
years = sorted({k[2] for k in flow})
if years != list(range(1987, years[-1] + 1)):
    stop("a year is missing")
get = lambda sex, place, y, f: flow["Both sexes" if sex == "all" else sex, place, y, f]
for (sex, place, y, f), v in flow.items():
    a, l = flow[sex, place, y, "arrived"], flow[sex, place, y, "left"]
    # CSO's own net figures by country have slips (1989 US: -5.4 for 3.1 less 8.2), so by_country.csv works them out instead
    if place == "All countries" and f == "net" and ((sex == "Both sexes") if None in (a, l, v) else abs(a - l - v) > 150):
        stop(f"{sex} {place} {y}: {a} less {l} isn't the net figure, {v}")
for y in years:
    for f in ("arrived", "left"):
        parts = [get("all", p, y, f) for p in PLACES.values() if p != "All countries"]
        if None not in parts and abs(sum(parts) - get("all", "All countries", y, f)) > 500:
            stop(f"{y} {f}: the places add to {sum(parts)}")

for name, group in (("PEA23", "left"), ("PEA24", "arrived")):
    for r in read(name):
        if r["Citizenship"] not in CITIZENS:
            stop(f"{name}: new group {r['Citizenship']}")
        if r["Sex"] == "Both sexes":
            flow["citizen", CITIZENS[r["Citizenship"]], int(r["Year"]), group] = num(r["VALUE"])
for y in range(2006, years[-1] + 1):
    for f in ("arrived", "left"):
        if flow["citizen", "All", y, f] != get("all", "All countries", y, f):
            stop(f"{y} {f}: the two tables disagree")


def write(file, head, rows):
    with open(ROOT / "data" / file, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)
    print(file, len(rows))


F = ("arrived", "left", "net")
for y in years:  # before 1992 CSO has only net figures for men and women, and they don't add up to its totals, so they are left out
    for s in ("Male", "Female"):
        for f in F if y < 1992 else ():
            flow[s, "All countries", y, f] = None
    for f in F if y >= 1992 else ():
        if abs(get("Male", "All countries", y, f) + get("Female", "All countries", y, f) - get("all", "All countries", y, f)) > 200:
            stop(f"{y} {f}: men and women don't add up")
write("yearly.csv", ["year", *F, *(f"{f}_{s}" for s in ("men", "women") for f in F)],
      [[y, *(cell(get(s, "All countries", y, f)) for s in ("all", "Male", "Female") for f in F)] for y in years])
write("by_country.csv", ["year", "country", *F],
      [[y, p, a, l, a - l] for y in years for p in PLACES.values() if p != "All countries"
       for a, l in [(get("all", p, y, "arrived"), get("all", p, y, "left"))] if None not in (a, l)])
rows = []
for y in range(1996, years[-1] + 1):
    for c in CITIZENS.values():
        a, l = (flow.get(("citizen", c, y, f)) for f in ("arrived", "left"))
        if c != "All" and (a is not None or l is not None):
            rows.append([y, c, cell(a), cell(l), "" if a is None or l is None else a - l])
write("by_citizenship.csv", ["year", "citizenship", *F], rows)
