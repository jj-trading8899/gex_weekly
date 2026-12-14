# TradeEcho single-stock term structure

Builds the "TradeEcho Single Stocks Term Structure" page (NVDA, TSLA, AAPL, AMZN, GOOGL, AVGO, TSM) from TradeEcho Dealer Edge data.

## Layout

```
capture/capture.js   browser snippet: pulls Dealer Edge data for the 7 tickers (runs in your signed-in TradeEcho tab)
data/raw/DATE.json   one compact snapshot per run (input)
data/built-DATE.json derived levels and text for that run (audit trail)
template.html        page layout and rendering
build.py             snapshot -> index.html
index.html           the finished page (served by GitHub Pages at /term-structure/)
capture/save_from_transcript.py  older Claude helper (one-piece output)
capture/join_halves.py           Claude helper: joins the capture printed in two halves and saves data/raw/DATE.json
data/events.json     known dates (earnings) per ticker, for the expected-move warning
```

## Daily run (after the 4 pm ET close; TradeEcho refreshes about 4:05 pm ET)

1. **Capture**: open https://app.tradeecho.com while signed in, open DevTools Console, paste `capture/capture.js`, press Enter.
   A file `te_capture_YYYY-MM-DD.json` downloads. Move it to `data/raw/YYYY-MM-DD.json`.
   (Claude does this in its built-in browser: it runs the same snippet inside the page with `TE_NO_DOWNLOAD`,
   prints the JSON in two halves (`<<C0>>`…`<<E0>>`, then `<<C1>>`…`<<E1>>`) because output is cut near 50K characters,
   and saves it with `python3 capture/join_halves.py <capturedAt prefix> <date> <LEN>`.)
2. **Build**: `python3 build.py` (uses the newest file in `data/raw/`), or `python3 build.py data/raw/2026-10-09.json`.
3. **Publish**: commit `data/` and `index.html` and push to `main` (GitHub Pages serves it), and republish the artifact.

A daily Claude scheduled task does all three on weekdays at 4:20 pm ET.

Change tickers by setting `window.TE_TICKERS = ['NVDA', ...]` before pasting the snippet.

## What the build works out

- Columns: the next expiries up to and including the next monthly opex (third Friday); the strip adds the first Friday weekly after it.
- Per expiry: net positioning in K contracts (TradeEcho units ÷ 1000) and VEX in $M.
- Matrix: the 9 largest strikes per expiry within ±15% of spot, labelled resist / support / anchor / trigger.
- Levels (from the opex expiry): pin = TradeEcho anchor; cap = largest positive strike above spot; support = largest positive strike below spot ("thin" if under 10% of the biggest strike); flip = TradeEcho flip point.
- Company names: shown next to each ticker (`NAMES` in build.py; add a name there when a ticker is added).
- Thin boards: a net under 2K either way into opex is read as near-flat, not negative or positive, in the card label, the lean and the headlines.
- Regime pill: "on the flip" within 0.4% of it, "below flip" if spot is under it, otherwise "pinning". TradeEcho rating 3 or lower downgrades "pinning" to amber.
- Key levels: positioning summed per strike across the matrix expiries (opex weighted 1.5). Resistance comes in two tiers: first (nearest level at least 25% of the biggest) and major cap (the biggest). Negative levels above spot are air pockets; negative levels below are "no support". A support is only called a buy zone when the board is positive, price is above the flip zone, and the measured hold rate is at least 50% and 5 points better than a plain strike; otherwise it is "weak support".
- Odds are measured, not modelled: `calibrate()` replays every saved snapshot up to the build date and counts how often a later close went through a strike within 5 sessions, by side, distance (in the stock's typical daily move) and size of positioning. Small samples are pulled toward the rate for all strikes at that distance. Each level shows its rate next to the plain-strike rate.
- Flip: the middle of the last 3 sessions' TradeEcho flip, shown as a zone (low to high of those sessions) and flagged when it moved more than 3% of price in a day.
- Next two opex: the capture also keeps per-strike rows for the following monthly opex (e.g. 12/18 after 11/20). It appears as a ★ column in the matrix, a ★ cell in the strip, "then" on the at-a-glance board, a "next two opex" table per ticker (board, first resistance, cap, support, no-support level, air pocket for each date on its own), and one Key Headline line. It is never mixed into the key levels or the odds, which stay on the expiries through this month's opex. Snapshots before 2026-11-11 have only the total for that date, so its table row says the strike detail wasn't captured.
- Expected move: for the next session and the next 5, a "likely" and a "stretch" range for the close. Half-width = k x recent typical move x sqrt(sessions), where the recent typical move is a recency-weighted average of absolute daily moves and k is the 70th / 90th percentile of past moves in those units (`range_model()`). The page prints the walk-forward track record. This replaced the old Range line (support-to-cap), which held the close 5 sessions on only 48% of the time and missed mostly to the downside. Splitting by positioning, flip side or capping at resistance did not improve it out of sample, so the range is symmetric.
- Events: `data/events.json` lists known dates per ticker ({"NVDA": [{"date": "2026-11-17", "what": "earnings after the close"}]}); one inside the next 7 days adds a warning that the range understates the move.
- Lean: net positioning into opex leads (negative = bigger swings), the flip zone refines it. The pin is shown for reference only.
- The read paragraph is generated from these numbers. No hand-written text, so every run is reproducible.

## Notes

- The snippet uses the TradeEcho session already in the browser tab. No password or token is stored in these files.
- Positions are TradeEcho's prior-session open interest; spot is the price at capture time.
- Informational only, not investment advice.
