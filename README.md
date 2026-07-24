# Danny's Trading Tools 🏦📊

Portfolio analysis, pre-market briefs, and trading automation tools.

## Contents
- **portfolio-analysis/** — E*TRADE portfolio CSV parser, P&L calculator, trim analyzer
- **pre-market-brief/** — Cron job config + Yahoo Finance data fetcher
- **rule-engine/** — Trading rules (beta-tiered stops, options rules, position limits)

## Workflow
1. Export portfolio from E*TRADE → saved as `latest_portfolio.csv`
2. Pre-Market Brief at 8 AM ET → Yahoo Finance data
3. Mid-Morning Check-in at 10 AM ET → portfolio + market + rules cross-ref

## Rules
- Position target: 20-30 (currently ~100)
- Stops: tiered by beta (0.3→8%, 0.8→15%, 1.3→20%, 2.0→28%+)
- Options: hard date / max-loss-in-$, NO trailing stops
- Cash: $83.5K available
