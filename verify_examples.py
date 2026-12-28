"""Offline checks for the three saved examples in OneFeedAPI QUICKSTART.md."""
from decimal import Decimal
from pathlib import Path
from runpy import run_path

quotes = [('A', 5800, '30s'), ('B', 4000, 'photo'), ('C', 6500, '30s')]
eligible = [name for name, price, format_ in quotes if format_ == '30s' and price <= 6000]
assert eligible == ['A']
print('Comparable quotes under CNY 6000:', eligible)
print('Cut at 13s overlaps:', [s for s,e in [(10,15),(15,21)] if s < 13 < e])
run_path(str(Path(__file__).parent / 'skills/channels-cut-sheet/check.py'),run_name='__main__')
def cpm(cost, views):
    return Decimal(cost) * 1000 / views
before, after = cpm(300,10000), cpm(450,20000)
assert before == 30 and after == Decimal('22.5')
print('CNY per thousand impressions:', before, '->', after)
