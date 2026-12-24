# TradeEcho single-stock term structure

Builds the "TradeEcho Single Stocks Term Structure" page (NVDA, TSLA, AAPL, AMZN, GOOGL, AVGO, TSM) from TradeEcho Dealer Edge data.
Model v2, live from the 2026-12-22 close. `LIVE_SINCE` in model.py starts the live track record.

```
capture/settle.py     revalues a half-day capture to the official closing prices
capture/capture.js    browser snippet, run in your signed-in TradeEcho tab; downloads ts_capture_DATE.json
data/raw/DATE.json    one snapshot per close (input)
data/built-DATE.json  what the page showed that night (audit trail; files before 2026-12-22 use the old layout)
model.py              analytics: units, vol smile, ranges, signal, odds, change split, track record
build.py              picks levels, writes the headlines, fills template.html -> index.html
template.html         page layout
check.py              nightly checks and a summary against the previous night
data/events.json      known dates per ticker, e.g. {"NVDA": [{"date": "2027-02-24", "what": "earnings after the close"}]}
```

## Daily run (after the 4 pm ET close; TradeEcho updates about 4:05 pm ET)

1. Capture: run `capture/capture.js` in the TradeEcho tab, copy `~/Downloads/ts_capture_DATE.json` to `data/raw/DATE.json`.
   TradeEcho is live during the session, so a close can only be captured until the next open.
   On a half day (1 pm close) TradeEcho shows after-hours prices by the time you capture: look up the official closes and run
   `python3 capture/settle.py CAPTURE.json data/raw/DATE.json NVDA=... TSLA=...` instead of copying the file.
2. `python3 build.py && python3 check.py` (standard library only). Do not publish if check.py reports FAIL.
3. Publish the artifact, commit and push, copy index.html and the two data files to the Mac folder.

## How it works

- **Units** (verified against TradeEcho's dollar feed): row gamma is shares per $1 move, so x spot^2 x 0.01 gives dollars per 1% move.
  VEX is $M per 100 vol points, so / 100 gives $M per vol point.
- **Vol**: VEX / gamma at a strike gives that strike's implied vol, so old snapshots carry a vol smile too. TradeEcho's own
  at-the-money vol is used when captured (from 2026-12-22).
- **Board** = net positioning into the monthly opex. **Vol effect** = VEX x the stock's own link between price and vol (walk-forward,
  shrunk to the pooled figure). Board plus vol effect is the signal: negative adds to moves, positive damps them, under 5% of gross is balanced.
- **Ranges** = k x sqrt(implied move x recent move); k is the walk-forward 70th / 90th percentile.
- **Odds** = chance of a close past a strike within 5 sessions, from distance and vol only, the same up and down.
- **Change split** = yesterday's positions revalued at today's price, time and vol; the rest is new positions (capped per strike by the change in open interest, from 2026-12-23), or strikes entering or
  leaving the +/-25% range TradeEcho sends. Within 4 days of opex it uses the following opex.
- **Flip** = TradeEcho's flip over 3 sessions, shown as a zone. Secondary.

## Tested and left out (51 closes to 2026-12-22)

- Positioning size does not improve the level odds; heavy strikes held no better than ordinary strikes at the same distance.
- A recomputed flip was steadier than TradeEcho's but predicted no better.
- Summing every expiry through opex gave a weaker signal than the opex board; when the two disagreed, the opex board won.
- Splitting the ranges by board sign, and up/down terms in the odds, did not help out of sample.
- Leans do not predict direction.

Positions are the prior session's open interest. HOLIDAYS in model.py runs to the end of 2027. Informational only, not investment advice.
