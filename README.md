# Indian city fuel prices

Daily retail fuel prices for 100 Indian cities: petrol, diesel, CNG and LPG, one row per city, fuel and day.

This is the dataset behind [fuelrate.in/data](https://fuelrate.in/data/), where the same figures are also
published as a web table. The CSV in this repository is written by `build_dataset.py` from
`cities.json`; `python3 build_dataset.py --check` fails if the file and the script ever disagree.

## The file

`fuel-prices-history.csv` holds 2,777 rows at this release, one row per reading.

| Column | Meaning |
| --- | --- |
| `date` | The day the reading is for, as `YYYY-MM-DD`. |
| `city` | City name, spelled the way the city's page on FuelRate spells it. |
| `state` | The state or union territory the city is in. |
| `fuel` | One of `petrol`, `diesel`, `cng`, `lpg`. |
| `price_inr` | Retail price in Indian rupees, two decimal places. |
| `unit` | What the price is for: `litre`, `kg`, or `14.2 kg cylinder`. |
| `source` | Where the reading came from. Every row currently says `Goodreturns city pages`. |

CNG is priced per kilogram and LPG per 14.2 kg domestic cylinder, so `price_inr` is not comparable
across fuels. Petrol and diesel are per litre.

## Coverage, and the gaps

| Fuel | Unit | Cities | Rows | First reading | Last reading |
| --- | --- | --- | --- | --- | --- |
| petrol | litre | 100 | 1,221 | 2026-11-27 | 2026-12-12 |
| diesel | litre | 100 | 1,216 | 2026-11-27 | 2026-12-12 |
| cng | kg | 70 | 140 | 2026-12-11 | 2026-12-12 |
| lpg | 14.2 kg cylinder | 100 | 200 | 2026-12-11 | 2026-12-12 |

**A missing day means the capture did not run, not that the price stayed the same.** There is no row
for a day we did not read, and nothing in this file is filled in, interpolated or carried forward.
Three days inside the petrol and diesel range have no readings at all: 28 November, 5 December and
6 December 2026. CNG and LPG start on 11 December because that is when collection for those two began;
CNG has fewer cities because not every city in the list has a retail CNG network we could source.

## Where the numbers come from

Each reading is the retail price published on that city's [Goodreturns](https://www.goodreturns.in/petrol-price.html)
city page, which carries the retail selling price notified by the oil marketing companies. FuelRate
reads those pages each morning and records what they say.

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
FuelRate, "Indian city fuel prices, 27 November 2026 to 12 December 2026" (dataset),
https://fuelrate.in/data/, accessed 12 December 2026.
```

For a table or a chart credit:

```
Source: FuelRate, https://fuelrate.in/data/
```

## Licence

The data in this repository is published under the [Creative Commons Attribution 4.0 International
licence (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may copy, redistribute and
adapt it for any purpose, including commercially, as long as you credit FuelRate and link back to
<https://fuelrate.in/data/>. The full licence text is in [LICENSE](LICENSE).

The prices themselves are published by the sources named in the `source` column. FuelRate's
contribution is collecting them into one record, keeping the gaps visible, and publishing the result
under terms that allow reuse.
