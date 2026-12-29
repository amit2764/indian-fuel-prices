#!/usr/bin/env python3
"""Compute the dataset numbers and check that README.md agrees with them.

    python3 dataset_stats.py           # print the figures and the coverage table
    python3 dataset_stats.py --check   # fail if README.md disagrees with the CSV

Every number in README.md's coverage section comes from this script, so a refresh
that changes the row count either updates the README or fails loudly here.
"""
import argparse
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FUELS = ('petrol', 'diesel', 'cng', 'lpg')


def load(path):
    with open(path, encoding='utf-8') as fh:
        return list(csv.DictReader(fh))


def stats(rows):
    out = {'rows': len(rows), 'cities': len({r['city'] for r in rows}),
           'first': min(r['date'] for r in rows), 'last': max(r['date'] for r in rows),
           'fuels': {}}
    for fuel in FUELS:
        rs = [r for r in rows if r['fuel'] == fuel]
        if not rs:
            continue
        out['fuels'][fuel] = {'unit': rs[0]['unit'], 'cities': len({r['city'] for r in rs}),
                              'rows': len(rs), 'first': min(r['date'] for r in rs),
                              'last': max(r['date'] for r in rs)}
    return out


def table(st):
    lines = ['| Fuel | Unit | Cities | Rows | First reading | Last reading |',
             '| --- | --- | --- | --- | --- | --- |']
    for fuel in FUELS:
        f = st['fuels'].get(fuel)
        if f:
            lines.append(f"| {fuel} | {f['unit']} | {f['cities']} | {f['rows']:,} | {f['first']} | {f['last']} |")
    return '\n'.join(lines)


def problems(st, readme):
    bad = []
    m = re.search(r'holds ([\d,]+) rows at this release', readme)
    if not m:
        bad.append('README has no "holds N rows at this release" line')
    elif int(m.group(1).replace(',', '')) != st['rows']:
        bad.append(f"README says {m.group(1)} rows, the file has {st['rows']:,}")
    m = re.search(r'for ([\d,]+) Indian cities', readme)
    if not m:
        bad.append('README has no "for N Indian cities" line')
    elif int(m.group(1).replace(',', '')) != st['cities']:
        bad.append(f"README says {m.group(1)} cities, the file has {st['cities']}")
    for line in table(st).splitlines()[2:]:
        if line not in readme:
            bad.append(f'table row missing or different in README: {line}')
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--csv', default=os.path.join(HERE, 'fuel-prices-history.csv'))
    ap.add_argument('--readme', default=os.path.join(HERE, 'README.md'))
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    st = stats(load(a.csv))
    if not a.check:
        print(f"{st['rows']:,} rows, {st['cities']} cities, {st['first']} to {st['last']}")
        print(table(st))
        return 0
    bad = problems(st, open(a.readme, encoding='utf-8').read())
    if bad:
        print('FAIL: README.md does not match the CSV', file=sys.stderr)
        for b in bad:
            print('  - ' + b, file=sys.stderr)
        print('\nReplace the coverage section with:\n' + table(st), file=sys.stderr)
        return 1
    print(f"ok: {st['rows']:,} rows, {st['cities']} cities, README matches")
    return 0


if __name__ == '__main__':
    sys.exit(main())
