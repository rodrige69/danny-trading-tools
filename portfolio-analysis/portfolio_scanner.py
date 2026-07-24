#!/usr/bin/env python3
"""Parse E*TRADE portfolio CSV dump and generate summary."""
import csv, sys, json
from collections import defaultdict

def parse_portfolio(csv_path):
    positions = []
    in_positions = False
    with open(csv_path) as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) > 0 and row[0].strip() == 'Symbol':
                in_positions = True
                headers = row
                continue
            if in_positions and len(row) > 1 and row[0].strip() == 'TOTAL':
                break
            if in_positions and len(row) == len(headers):
                pos = dict(zip(headers, row))
                positions.append(pos)
    return positions

def analyze(positions):
    total_value = sum(float(p.get('Value $', 0).replace(',','') or 0) for p in positions if p.get('Symbol','') != 'CASH')
    total_gain = sum(float(p.get('Total Gain $', 0).replace(',','') or 0) for p in positions)
    cash = sum(float(p.get('Value $', 0).replace(',','') or 0) for p in positions if p.get('Symbol') == 'CASH')
    
    gainers = sorted([p for p in positions if float(p.get('Total Gain $', 0).replace(',','') or 0) > 0 and p.get('Symbol') != 'CASH'],
                     key=lambda x: float(x['Total Gain $'].replace(',','') or 0), reverse=True)
    losers = sorted([p for p in positions if float(p.get('Total Gain $', 0).replace(',','') or 0) < 0 and p.get('Symbol') != 'CASH'],
                    key=lambda x: float(x['Total Gain $'].replace(',','') or 0))
    
    options = [p for p in positions if 'Call' in p.get('Symbol','') or 'Put' in p.get('Symbol','')]
    equities = [p for p in positions if 'Call' not in p.get('Symbol','') and 'Put' not in p.get('Symbol','') and p.get('Symbol') not in ('CASH','TOTAL')]
    
    return {
        'total_positions': len(equities) + len(options),
        'equities_count': len(equities),
        'options_count': len(options),
        'total_value': total_value,
        'total_gain': total_gain,
        'cash': cash,
        'top5_winners': [{'symbol': p['Symbol'], 'gain': float(p['Total Gain $'].replace(',','') or 0)} for p in gainers[:5]],
        'top5_losers': [{'symbol': p['Symbol'], 'loss': float(p['Total Gain $'].replace(',','') or 0)} for p in losers[:5]],
    }

if __name__ == '__main__':
    path = sys.argv[1] if len(sys.argv) > 1 else 'latest_portfolio.csv'
    positions = parse_portfolio(path)
    result = analyze(positions)
    print(json.dumps(result, indent=2))
