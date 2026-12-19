"""Build US adult obesity rates by state since 2011, overall and by sex, from the CDC's Behavioral Risk Factor
Surveillance System (BRFSS), as published in the dataset "Nutrition, Physical Activity, and Obesity - Behavioral
Risk Factor Surveillance System" (data.cdc.gov hn4x-zwk7), question Q036: percent of adults aged 18 and older
who have obesity.

Reads the Socrata API (the bulk rows.csv download returns 410). Writes data/us-obesity-by-state.csv.
Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://data.cdc.gov/resource/hn4x-zwk7.csv"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
QUERY = {
    "$limit": "50000",
    "$where": "questionid='Q036' AND stratificationcategoryid1 in ('OVR','SEX')",
    "$select": "yearstart,yearend,locationabbr,locationdesc,stratification1,data_value,low_confidence_limit,high_confidence_limit,sample_size",
    "$order": "yearstart,locationabbr,stratification1",
}
SEX = {"Total": "Total", "Male": "Male", "Female": "Female"}


def main():
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(QUERY), headers={"User-Agent": UA})
    reader = csv.DictReader(io.StringIO(urllib.request.urlopen(req, timeout=120).read().decode("utf-8")))
    out, seen = [], set()
    for r in reader:
        assert r["yearstart"] == r["yearend"], r
        key = (int(r["yearstart"]), r["locationabbr"], SEX[r["stratification1"]])
        assert key not in seen, key
        seen.add(key)
        location = "United States" if r["locationabbr"] == "US" else r["locationdesc"]
        out.append([*key[:2], location, key[2], r["data_value"], r["low_confidence_limit"], r["high_confidence_limit"], r["sample_size"]])
    out.sort(key=lambda o: (o[0], o[1] != "US", o[1], ["Total", "Male", "Female"].index(o[3])))
    years = sorted({o[0] for o in out})
    assert years[0] == 2011 and len(out) == len(years) * 55 * 3, (years, len(out))
    with open(ROOT / "data" / "us-obesity-by-state.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "location_code", "location", "sex", "obesity_rate", "obesity_rate_low", "obesity_rate_high", "sample_size"])
        w.writerows(out)
    print(f"{len(out)} rows, {years[0]}..{years[-1]}")


if __name__ == "__main__":
    main()
