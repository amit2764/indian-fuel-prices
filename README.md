# Indian city fuel prices

Daily retail fuel prices for 120 Indian cities and towns: 107 with petrol and diesel, 13 with CNG only. One row per city, fuel and day, for petrol, diesel, CNG and LPG.

This is the dataset behind [fuelrate.in/data](https://fuelrate.in/data/), where the same figures are also
published as a web table.

The same record is published on three surfaces, refreshed together: this repository, the Zenodo deposit
(concept DOI **10.5281/zenodo.25616873**), and the Hugging Face dataset. As of this commit all three hold
7,225 rows covering 27 May 2026 to 1 January 2027, across 120 places: 107 cities with petrol and diesel, plus 13 smaller towns that carry CNG only. If the row count or the end date here ever disagrees
with the Zenodo description, this file is the stale one; run `python3 dataset_stats.py --check` to see which
numbers no longer match. It is refreshed when there are new readings to carry, not on a fixed calendar. The CSV in this repository is written by `build_dataset.py` from
`cities.json`; `python3 build_dataset.py --check` fails if the file and the script ever disagree.

## The file

`fuel-prices-history.csv` holds 7,225 rows at this release, one row per reading. `dataset_stats.py` computes every number on this page from that file, and `python3 dataset_stats.py --check` fails if the README and the file disagree.

| Column | Meaning |
| --- | --- |
| `date` | The day the reading is for, as `YYYY-MM-DD`. |
| `city` | City name, spelled the way the city's page on FuelRate spells it. |
| `state` | The state or union territory the city is in. |
| `fuel` | One of `petrol`, `diesel`, `cng`, `lpg`. |
| `price_inr` | Retail price in Indian rupees, two decimal places. |
| `unit` | What the price is for: `litre`, `kg`, or `14.2 kg cylinder`. |
| `source` | Where the reading came from, named per row: the city page on Goodreturns for petrol, diesel and LPG, the city gas distributor's own rate notice for CNG, and the PPAC table on the four metro rows read from it. |

CNG is priced per kilogram and LPG per 14.2 kg domestic cylinder, so `price_inr` is not comparable
across fuels. Petrol and diesel are per litre.

## Coverage, and the gaps

| Fuel | Unit | Cities | Rows | First reading | Last reading |
| --- | --- | --- | --- | --- | --- |
| petrol | litre | 107 | 3,045 | 2026-07-22 | 2027-01-01 |
| diesel | litre | 107 | 3,127 | 2026-07-22 | 2027-01-01 |
| cng | kg | 47 | 47 | 2026-05-27 | 2026-12-30 |
| lpg | 14.2 kg cylinder | 106 | 1,006 | 2026-12-11 | 2026-12-28 |

**A missing day means the capture did not run, not that the price stayed the same.** There is no row
for a day we did not read, and nothing in this file is filled in, interpolated or carried forward.
Three days inside the petrol and diesel range have no readings at all: 28 November, 5 December and
6 December 2026. LPG starts on 11 December because that is when collection for it began. CNG starts
earlier, on 27 May 2026, because those rows come from the city gas distributors' own rate notices,
which each distributor dates to the day it revised the rate; that is also why CNG has one row per
city rather than one per day, and why it covers 47 cities rather than all 120 places: not every city in the
list has a retail CNG network we could source.

## Where the numbers come from

Each petrol, diesel and LPG reading is the retail price published on that city's
[Goodreturns](https://www.goodreturns.in/petrol-price.html) city page, which carries the retail selling
price notified by the oil marketing companies. Each CNG reading is the rate the city gas distributor
publishes for its own area, dated to the day the distributor revised it. The `source` column names the
publisher on every row, and `cities.json` carries the same publisher with each reading.

Petrol and diesel are revised at 6 am by the oil marketing companies. CNG is set by each city's gas
distributor on its own cycle, and the 14.2 kg LPG cylinder price is revised on the first of the month.

For Delhi, Mumbai, Chennai and Kolkata the figures are additionally compared every morning with the
Petroleum Planning and Analysis Cell's daily retail selling price table, the Government of India's own
publication. That comparison is shown on [FuelRate's sources page](https://fuelrate.in/about/). It is a
check on our figures, not the source of the rows in this file.

## What these numbers are not

- They are city-level retail prices, not the price at a particular pump. Two pumps in the same city can
  differ by a few paise.
- They are not official figures. For the four metros the government table is linked so you can check
  them against a primary source.
- They are not a complete history. The record starts on the dates in the coverage table above, and
  anything earlier is simply absent.

## Reproducing the file

```bash
python3 build_dataset.py           # writes fuel-prices-history.csv
python3 build_dataset.py --check   # exits non-zero if the committed file differs
```

`build_dataset.py` is the function FuelRate's own build calls to publish
[fuelrate.in/data/history.csv](https://fuelrate.in/data/history.csv), lifted out of the site's build
script so it can run here without the rest of the site. `cities.json` is the same city record the
build uses, trimmed to the fields the CSV needs. Only the Python standard library is required.

## Citing this dataset

If you use it, this is the sentence to use:

```
FuelRate, "Indian city fuel prices, 27 May 2026 to 31 December 2026" (dataset),
https://fuelrate.in/data/, accessed 1 January 2027.
```

For a table or a chart credit:

```
Source: FuelRate, https://fuelrate.in/data/
```

## Cite this dataset

Concept DOI: **10.5281/zenodo.25616873** — https://doi.org/10.5281/zenodo.25616873

Suggested citation:

```
Kaushal, A. (2026). FuelRate India fuel price record: daily petrol, diesel, CNG and LPG readings for Indian cities [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.25616873
```

The four-metro series (daily petrol and diesel for Delhi, Mumbai, Kolkata and Chennai, 16 June 2017 onwards) is deposited separately: https://doi.org/10.5281/zenodo.25574930

Cite the **concept DOI**, never a version DOI. Zenodo mints a new version DOI every time the deposit is refreshed, and the concept DOI always resolves to the latest version, so a citation that uses it stays valid. A `CITATION.cff` in this repository carries the same DOI for tools that read it.

Licence: the price figures remain their publishers' (each row names its source); the compilation and formatting are FuelRate's. Terms: https://fuelrate.in/licence/

## Reuse and attribution

The record is downloadable, and every reading carries its source and date. The price figures are their publishers' and are not relicenced here. FuelRate's compilation and formatting are its own.
