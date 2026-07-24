#!/usr/bin/env python3
"""Check Danny's trading rules against portfolio."""
import csv, sys, json

RULES = {
    'max_positions': {'name': 'Position count <= 30', 'limit': 30},
    'cash_minimum': {'name': 'Cash reserve', 'min': 34000},
}

def check_position_count(positions):
    count = len([p for p in positions if p.get('Symbol') not in ('CASH','TOTAL')])
    return {
        'rule': 'Position count target: 20-30',
        'current': count,
        'status': '✅' if count <= 30 else '⚠️' if count <= 50 else '🔴',
        'message': f'{count} positions (target 20-30)'
    }

def check_options_rules(positions):
    options = [p for p in positions if ('Call' in p.get('Symbol','') or 'Put' in p.get('Symbol',''))]
    flagged = []
    for opt in options:
        name = opt.get('Symbol','')
        gain_pct = float(opt.get('Total Gain %', '0').replace('%','').strip() or 0)
        if gain_pct < -50:
            flagged.append(f'{name}: -{abs(gain_pct):.1f}% loss — rule says hard date stop')
    return {
        'rule': 'Options: max-loss tied to catalyst date, NOT trailing stop',
        'current': len(options),
        'status': '⚠️' if flagged else '✅',
        'flagged': flagged if flagged else ['No violations'],
    }

if __name__ == '__main__':
    path = sys.argv[1] if len(sys.argv) > 1 else 'latest_portfolio.csv'
    positions = []
    with open(path) as f:
        reader = csv.reader(f)
        in_pos = False
        for row in reader:
            if len(row) > 0 and row[0] == 'Symbol':
                in_pos = True
                headers = row
                continue
            if in_pos and len(row) > 1 and row[0] == 'TOTAL':
                break
            if in_pos and len(row) == len(headers):
                positions.append(dict(zip(headers, row)))
    
    results = {
        'position_count': check_position_count(positions),
        'options_rules': check_options_rules(positions),
    }
    print(json.dumps(results, indent=2))
