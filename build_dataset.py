#!/usr/bin/env python3
"""Write the FuelRate fuel price CSV from the city records.

This is the same code the FuelRate build runs to publish
https://fuelrate.in/data/history.csv, lifted out of build.py so the dataset can be
reproduced from the files in this repository.

    python3 build_dataset.py            # writes fuel-prices-history.csv
    python3 build_dataset.py --check    # fails if the committed CSV is not what this writes

The rule the file follows: one row per reading we hold. A day with no reading is not a
row, and nothing is filled in, interpolated or carried forward.
"""
import argparse
import csv
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FUELS = ('petrol', 'diesel', 'cng', 'lpg')
UNIT = {'petrol': 'litre', 'diesel': 'litre', 'cng': 'kg', 'lpg': '14.2 kg cylinder'}
SOURCE = 'Goodreturns city pages'  # fallback only: each reading carries its own publisher in cities.json
COLUMNS = ['date', 'city', 'state', 'fuel', 'price_inr', 'unit', 'source']


def rows(cities):
    """Every reading, oldest first within a fuel, cities in alphabetical order."""
    out = []
    for fuel in FUELS:
        dated = {}
        for c in cities:
            for row in (c.get(fuel) or []):
                d, p = row[0], row[1]
                src = row[2] if len(row) > 2 and row[2] else SOURCE
                dated.setdefault(d, []).append((c, p, src))
        for d in sorted(dated):
            for c, p, src in sorted(dated[d], key=lambda x: x[0]['name']):
                out.append([d, c['name'].replace(',', ' '), c['state'].replace(',', ' '),
                            fuel, f'{p:.2f}', UNIT[fuel], src])
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--cities', default=os.path.join(HERE, 'cities.json'))
    ap.add_argument('--out', default=os.path.join(HERE, 'fuel-prices-history.csv'))
    ap.add_argument('--check', action='store_true',
                    help='compare with the committed CSV instead of writing it')
    args = ap.parse_args()

    cities = json.load(open(args.cities, encoding='utf-8'))['cities']
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\n')
    w.writerow(COLUMNS)
    data = rows(cities)
    w.writerows(data)
    text = buf.getvalue()

    if args.check:
        have = open(args.out, encoding='utf-8').read()
        if have != text:
            print(f'FAIL: {args.out} differs from what this script writes', file=sys.stderr)
            return 1
        print(f'ok: {len(data)} rows, matches {os.path.relpath(args.out)}')
        return 0

    with open(args.out, 'w', encoding='utf-8', newline='') as fh:
        fh.write(text)
    print(f'wrote {len(data)} rows to {os.path.relpath(args.out)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
