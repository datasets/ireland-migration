"""Print the figures quoted in README.md and the chart titles, from data/.
    python3 scripts/facts.py
"""
import csv, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
rows = lambda f: list(csv.DictReader(open(DATA / f)))
Y = {int(r["year"]): {k: int(r[k]) for k in ("arrived", "left", "net")} for r in rows("yearly.csv")}
last = max(Y)
print("newest", last, Y[last], "| 1989", Y[1989], "| 2007", Y[2007], "| 2024", Y[2024])
print("more left than arrived:", [y for y in Y if Y[y]["net"] < 0], "| biggest loss", min(Y, key=lambda y: Y[y]["net"]), "| biggest gain", max(Y, key=lambda y: Y[y]["net"]))
print("over 100,000 arrivals:", [y for y in Y if Y[y]["arrived"] > 100000])
for r in rows("by_citizenship.csv"):
    if r["citizenship"] == "Irish" and int(r["year"]) >= 2012:
        print("Irish", r["year"], r["arrived"], r["left"], r["net"])
for r in rows("by_country.csv"):
    if int(r["year"]) in (1989, last - 1, last):
        print(r)
