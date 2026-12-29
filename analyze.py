"""Analysis of fictional demonstration data, not employer data."""
import csv
from pathlib import Path
rows=list(csv.DictReader((Path(__file__).parent/'synthetic_operations.csv').open()))
delays=[int(r['departure_delay_minutes']) for r in rows]
freight=sum(int(r['freight_units']) for r in rows)
late=sum(x>15 for x in delays)
print('SYNTHETIC DEMONSTRATION DATA - NOT REAL OPERATIONS')
print(f'Shipments: {len(rows)}')
print(f'Freight units: {freight}')
print(f'On-time rate (<=15 minutes late): {(len(rows)-late)/len(rows):.1%}')
print(f'Average departure delay: {sum(delays)/len(delays):.1f} minutes')
print('Recommendation: review high-delay days and validate causes before proposing changes.')
