# Options Flow Report (v1.3) — 2026-12-22

**Run stats:** 56/56 tickers fetched · 0 failed · 49,178 contracts

> Changes (12-21): universe widened from 54 to 56 tickers (ANT, SPCX added).  
> Changes (12-22): data checks tightened: coverage printed nightly, DEGRADED/SKIP gate, bad nights (11-23, 11-30, 12-01, 12-15) out of every baseline and record; gamma label from raw SPY GEX (NEAR FLIP band ±$0.5bn); risk headline needs 2 nights.  
> Changes (12-22): live flag records recalculated without the bad nights, counting repeat flags once, so they do not compare with the records printed up to 12-21; backtest records frozen.  
> Changes (12-22): stretched-up names now show vol-scaled z, move vs sector ETF, options turnover, crowding and whether the fade has started; a live flag whose record reverses over 40+ flags is tagged weak. New research detectors are scored weekly (reports/research) and stay out of the email until proven.

## Market Regime

**risk-on · contango (VIX/VIX3M=0.86, DoD +0.01) · positive gamma (moves dampened) · elevated vol · trending — momentum tilted**

`Vol: ELEVATED · Trend: TREND · Risk: RISK_ON (raw NEUTRAL, unconfirmed, 1 night) · Gamma: POSITIVE · SPY GEX: $2,990M`

_Risk inputs (ratio vs its 20-day average): XLY/XLP above, HYG/LQD above, SMH/SPY below, IWM/SPY below, SPY/TLT above (3 of 5 above; 4+ = risk-on, 1 or fewer = risk-off; the headline label changes after 2 nights in a row)._

_Pipeline knobs: mom×0.90 · conviction≥0.80_

## Master Scoreboard (all tickers by composite)

_ΔRank vs 2026-12-21 (last clean session; bad or degraded nights are never a baseline)._

| Rank (of 50)   | Ticker   | Composite   | Trend%   | Mom%   | Flow%   | Rot%   | Conviction   | ΔRank   |
|:---------------|:---------|:------------|:---------|:-------|:--------|:-------|:-------------|:--------|
| 1              | AMZN     | 88.6        | 91       | 73     | 87      | 96     | NEUTRAL      | 0       |
| 2              | NET      | 72.8        | 100      | 89     | 48      | 98     | NEUTRAL      | +7      |
| 3              | AVGO     | 67.7        | 89       | 70     | 48      | 92     | NEUTRAL      | +3      |
| 4              | TLT      | 66.9        | 55       | 44     | 78      | 64     | NEUTRAL      | +3      |
| 5              | GLD      | 65.7        | 48       | 53     | 81      | 45     | NEUTRAL      | +36     |
| 6              | CRWD     | 64.2        | 92       | 80     | 39      | 90     | NEUTRAL      | -4      |
| 7              | UNH      | 62.9        | 75       | 65     | 52      | 71     | NEUTRAL      | -3      |
| 8              | TSM      | 62.2        | 61       | 65     | 63      | 51     | NEUTRAL      | +28     |
| 9              | QCOM     | 61.7        | 52       | 49     | 71      | 54     | NEUTRAL      | +34     |
| 10             | AI       | 61.5        | 19       | 25     | 100     | 16     | CONFLICT     | 0       |
| 11             | RIOT     | 59.1        | 47       | 54     | 70      | 43     | NEUTRAL      | -8      |
| 12             | HIVE     | 59.0        | 16       | 15     | 98      | 19     | CONFLICT     | +2      |
| 13             | INTC     | 58.4        | 39       | 53     | 76      | 35     | NEUTRAL      | +3      |
| 14             | GOOGL    | 58.0        | 45       | 45     | 69      | 51     | NEUTRAL      | -6      |
| 15             | SPY      | 57.5        | 86       | 76     | 32      | 78     | CONFLICT     | -3      |
| 16             | AAPL     | 57.2        | 95       | 84     | 23      | 91     | CONFLICT     | -11     |
| 17             | SNDK     | 56.7        | 59       | 59     | 54      | 53     | NEUTRAL      | -2      |
| 18             | TSLA     | 55.1        | 64       | 56     | 47      | 68     | NEUTRAL      | -5      |
| 19             | SPCX     | 54.2        | 73       | 68     | 37      | N/A    | NEUTRAL      | +8      |
| 20             | RGTI     | 53.9        | 27       | 28     | 78      | 31     | CONFLICT     | 0       |
| 21             | NVDA     | 53.8        | 31       | 40     | 74      | 31     | CONFLICT     | +5      |
| 22             | SLV      | 51.9        | 28       | 29     | 73      | 31     | CONFLICT     | +22     |
| 23             | EOSE     | 51.0        | 3        | 4      | 94      | 4      | CONFLICT     | 0       |
| 24             | OPEN     | 50.7        | 5        | 3      | 92      | 8      | CONFLICT     | +14     |
| 25             | SMR      | 48.2        | 2        | 3      | 90      | 1      | CONFLICT     | +24     |
| 26             | QBTS     | 47.4        | 17       | 15     | 75      | 20     | CONFLICT     | -5      |
| 27             | MRVL     | 47.2        | 72       | 62     | 25      | 72     | CONFLICT     | +4      |
| 28             | QQQ      | 46.6        | 66       | 65     | 29      | 65     | NEUTRAL      | -4      |
| 29             | NFLX     | 46.2        | 42       | 46     | 50      | 44     | NEUTRAL      | +4      |
| 30             | XLU      | 45.1        | 84       | 71     | 10      | 83     | CONFLICT     | -19     |
| 31             | WULF     | 44.9        | 25       | 30     | 63      | 27     | NEUTRAL      | -1      |
| 32             | GOOG     | 44.7        | 44       | 43     | 46      | 50     | NEUTRAL      | -13     |
| 33             | BABA     | 42.1        | 38       | 46     | 46      | 36     | NEUTRAL      | -5      |
| 34             | IONQ     | 41.3        | 33       | 36     | 49      | 38     | NEUTRAL      | -17     |
| 35             | CLSK     | 40.9        | 8        | 11     | 71      | 7      | CONFLICT     | +7      |
| 36             | ARM      | 40.6        | 50       | 56     | 32      | 46     | NEUTRAL      | -1      |
| 37             | XLF      | 40.5        | 80       | 69     | 5       | 81     | CONFLICT     | -5      |
| 38             | COIN     | 39.3        | 22       | 28     | 55      | 21     | NEUTRAL      | +2      |
| 39             | CIFR     | 37.5        | 9        | 13     | 63      | 7      | NEUTRAL      | -17     |
| 40             | MSTR     | 34.3        | 20       | 36     | 47      | 12     | NEUTRAL      | +6      |
| 41             | HIMS     | 33.5        | 14       | 14     | 51      | 16     | NEUTRAL      | +9      |
| 42             | IBIT     | 33.0        | 30       | 37     | 36      | 25     | NEUTRAL      | +5      |
| 43             | ETHA     | 32.5        | 36       | 49     | 29      | 30     | NEUTRAL      | -25     |
| 44             | SMH      | 31.0        | 56       | 60     | 8       | 48     | NEUTRAL      | -5      |
| 45             | SMCI     | 27.8        | 41       | 50     | 16      | 39     | NEUTRAL      | -20     |
| 46             | IREN     | 24.8        | 6        | 11     | 41      | 2      | NEUTRAL      | -1      |
| 47             | RKLB     | 24.5        | 34       | 37     | 16      | 40     | NEUTRAL      | -13     |
| 48             | OKLO     | 21.7        | 11       | 9      | 31      | 15     | NEUTRAL      | -19     |
| 49             | CRWV     | 19.5        | 23       | 30     | 16      | 25     | NEUTRAL      | -12     |
| 50             | MARA     | 13.1        | 12       | 15     | 14      | 9      | NEUTRAL      | -2      |
| —              | XLV      | 72.9†       | 98       | 89     | N/A     | 92     | NEUTRAL      | ·       |
| —              | XLE      | 72.2†       | 97       | 94     | N/A     | 86     | NEUTRAL      | ·       |
| —              | XLP      | 70.7†       | 94       | 85     | N/A     | 88     | NEUTRAL      | ·       |
| —              | XLRE     | 67.8†       | 88       | 71     | N/A     | 87     | NEUTRAL      | ·       |
| —              | XLY      | 65.5†       | 83       | 68     | N/A     | 85     | NEUTRAL      | ·       |
| —              | BIL      | 64.8†       | 81       | 77     | N/A     | 74     | NEUTRAL      | ·       |
| —              | XLB      | 63.3†       | 78       | 79     | N/A     | 71     | NEUTRAL      | ·       |
| —              | XLC      | 62.6†       | 77       | 64     | N/A     | 84     | NEUTRAL      | ·       |
| —              | HYG      | 59.6†       | 70       | 65     | N/A     | 68     | NEUTRAL      | ·       |
| —              | XLI      | 58.9†       | 69       | 63     | N/A     | 69     | NEUTRAL      | ·       |
| —              | XLK      | 58.1†       | 67       | 70     | N/A     | 61     | NEUTRAL      | ·       |
| —              | IWM      | 55.9†       | 62       | 57     | N/A     | 60     | NEUTRAL      | ·       |
| —              | LQD      | 53.7†       | 58       | 43     | N/A     | 67     | NEUTRAL      | ·       |
| —              | CPER     | 51.5†       | 53       | 58     | N/A     | 47     | NEUTRAL      | ·       |
| —              | AAPX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| —              | ANT      | N/A         | N/A      | N/A    | 34      | N/A    | INSUFFICIENT | ·       |
| —              | NVDU     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| —              | NVDX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| —              | TSLL     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| —              | ^GSPC    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| —              | ^SKEW    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| —              | ^VIX     | N/A         | N/A      | N/A    | 4       | N/A    | INSUFFICIENT | ·       |
| —              | ^VIX3M   | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| —              | ^VVIX    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |

_† no flow reading; flow counted as neutral in the composite, so the name is not ranked (—) and never a rank mover._

## Sector Rotation / Relative Strength (top 15)

| Ticker   |   RS Rating |   Rel Str 63d | RS New-High   | Dual-Mom   |
|:---------|------------:|--------------:|:--------------|:-----------|
| CRWD     |          99 |           1.3 | No            | above cash |
| NET      |          97 |          15.1 | No            | above cash |
| AMZN     |          96 |          14.2 | No            | above cash |
| AAPL     |          94 |           6.2 | No            | above cash |
| XLV      |          93 |          11   | No            | above cash |
| XLE      |          91 |           4   | No            | above cash |
| AVGO     |          90 |          14.6 | No            | above cash |
| MRVL     |          88 |         -33.3 | No            | above cash |
| XLP      |          86 |          12.6 | No            | above cash |
| XLRE     |          85 |          11.5 | No            | above cash |
| XLC      |          83 |           8.4 | No            | below cash |
| XLY      |          82 |          11.7 | No            | below cash |
| XLF      |          80 |           6.5 | No            | below cash |
| XLU      |          78 |          14.1 | No            | above cash |
| SPY      |          77 |           0   | Yes           | above cash |

## Option Skew — Extremes (top/bottom 8)

_Board-wide: protection demand in its usual range across the board (typical name z -0.9 vs its own norm; of the 29 names with a fit tonight and 10+ prior sessions; 3 fitted with shorter history left out: 0 at z +1 or more, 9 at −1 or less). Hedging arrows are measured net of this move._

| Ticker   | Group    | Tilt             | Skew25 (vol pts)   | 90-110   | ATM IV %   | Skew/IV   | 1d Skew25   | 1d Skew/IV   | Hedging                                 | z    | Flow        | Positioning   |
|:---------|:---------|:-----------------|:-------------------|:---------|:-----------|:----------|:------------|:-------------|:----------------------------------------|:-----|:------------|:--------------|
| SPY      | top 8    | put-skewed       | 5.0                | 11.0     | 13.7       | 0.36      | +0.2        | 0.00         | steady → ~ (vol-level effect)           | +0.9 | Neutral +3  |               |
| QQQ      | top 8    | put-skewed       | 6.1                | 12.7     | 20.0       | 0.30      | +0.4        | +0.01        | hedging building ↑ ~ (vol-level effect) | +1.5 | Neutral -15 |               |
| AAPL     | top 8    | put-skewed       | 3.6                | 8.6      | 21.3       | 0.17      | +0.3        | +0.01        | steady →                                | -0.3 | Neutral -1  |               |
| AMZN     | top 8    | put-skewed       | 4.0                | 7.0      | 28.3       | 0.14      | +0.5        | +0.02        | steady →                                | +0.7 | Neutral +2  |               |
| IBIT     | top 8    | put-skewed       | 8.0                | 7.2      | 62.3       | 0.13      | -2.6        | -0.04        | steady → ~ (vol-level effect)           | -0.7 | Neutral -10 |               |
| CRWV     | top 8    | put-skewed       | 9.0                | 3.6      | 84.6       | 0.11      | +2.9        | +0.03        | steady →                                | +0.7 | Neutral -10 |               |
| GOOG     | top 8    | put-skewed       | 3.4                | 3.6      | 32.0       | 0.10      | 0.0         | 0.00         | steady →                                | +0.4 | Neutral -6  |               |
| ETHA     | top 8    | put-skewed       | 6.2                | 6.6      | 66.3       | 0.09      | -0.1        | 0.00         | steady → ~ (vol-level effect)           | -0.1 | Neutral -10 |               |
| TLT      | bottom 8 | call-skewed      | -0.5               | N/A      | 10.4       | -0.05     | 0.0         | 0.00         | steady →                                | +0.8 | Bear -26    |               |
| COIN     | bottom 8 | call-skewed      | -0.4               | -1.7     | 79.4       | -0.01     | -4.6        | -0.07        | hedging easing ↓                        | -2.1 | Neutral -1  |               |
| BABA     | bottom 8 | least put-skewed | 0.3                | 0.6      | 42.3       | 0.01      | -0.1        | 0.00         | steady →                                | -0.2 | Bear -22    |               |
| ANT      | bottom 8 | put-skewed       | 1.7                | 2.3      | 70.6       | 0.02      | -0.1        | 0.00         | n/a (short history)                     |      | Bull +27    |               |
| SLV      | bottom 8 | put-skewed       | 1.3                | 2.1      | 45.1       | 0.03      | +0.3        | +0.01        | steady →                                | 0.0  | Neutral -15 |               |
| QCOM     | bottom 8 | put-skewed       | 1.6                | 2.4      | 47.3       | 0.03      | +0.9        | +0.02        | steady →                                | -0.7 | Neutral +13 |               |
| SNDK     | bottom 8 | put-skewed       | 3.4                | 2.8      | 82.9       | 0.04      | +2.2        | +0.03        | steady →                                | 0.0  | Neutral +0  |               |
| WULF     | bottom 8 | put-skewed       | 3.9                | 2.0      | 92.3       | 0.04      | -6.1        | -0.05        | steady →                                | +0.3 | Neutral -15 |               |

_32 of 56 tickers had a fittable smile. Skew25 = how much more an out-of-the-money put costs than the matching out-of-the-money call, in vol points, at a constant 30-day tenor, re-derived from bid/ask mids (Yahoo's own IV field is not used). Positive = puts richer, the normal state — so read the *ranking*, not the level. Tilt is by sign: call-skewed = Skew/IV below 0; least put-skewed = 0 to 0.02; put-skewed above. Hedging = tonight's Skew/IV against the name's own previous 20 sessions (z = standard deviations from that average), net of the typical name's move tonight (the Board-wide line above): building when z is at least +1, easing at −1 or below, else steady; n/a until 10 prior sessions exist. It describes protection demand, not a price forecast. 1d = change since the name's previous session. A Hedging arrow marked ~ (vol-level effect) means Skew/IV and Skew25 moved in opposite directions: the ratio moved because ATM IV moved, not because put premium did._

## Mega-Cap Tech Skew

| Ticker   | Skew25 (vol pts)   | 90-110   | ATM IV %   | Skew/IV   | Rank     | Read           | Hedging                       | z    | Flow        | Positioning   |
|:---------|:-------------------|:---------|:-----------|:----------|:---------|:---------------|:------------------------------|:-----|:------------|:--------------|
| NVDA     | 3.3                | 3.8      | 49.1       | 0.07      | 16 of 32 | put-skewed     | steady →                      | +0.1 | Neutral -3  |               |
| AAPL     | 3.6                | 8.6      | 21.3       | 0.17      | 3 of 32  | steep put skew | steady →                      | -0.3 | Neutral -1  |               |
| AMZN     | 4.0                | 7.0      | 28.3       | 0.14      | 4 of 32  | steep put skew | steady →                      | +0.7 | Neutral +2  |               |
| GOOGL    | 2.8                | 3.8      | 31.7       | 0.09      | 9 of 32  | put-skewed     | steady →                      | +0.3 | Neutral -8  |               |
| TSLA     | 3.3                | 5.0      | 39.7       | 0.08      | 12 of 32 | put-skewed     | steady →                      | -0.3 | Neutral -5  |               |
| AVGO     | 3.6                | 4.4      | 40.9       | 0.09      | 10 of 32 | put-skewed     | steady → ~ (vol-level effect) | 0.0  | Neutral -16 |               |

_Mega-cap tech: 6 of 6 fitted · median Skew/IV 0.09 vs 0.06 for the other names · richer downside protection than the rest of the board · steepest: AAPL, AMZN._ _Steep put skew = put-skewed and in the top quarter of the board (rank 8 or better of 32)._

_Flow = premium-weighted flow score: 100 × (bought calls + sold puts − sold calls − bought puts) ÷ total out-of-the-money premium, sides estimated from the last trade against bid/ask (a last trade outside the closing quote is left unsigned); Bull at +20 or more, Bear at −20 or less. Positioning: defensive = hedging building with Bear flow; speculative = hedging easing with Bull flow; blank otherwise. Positioning describes what is being hedged and flowed tonight. It is not a price forecast._

## Stretch & Reversal Watch (experimental)

| Watch             | Tonight                                                                                                                                                                                                                                                                                                                                                               | Flagged   | Backtest (before live)                                       | Live since 2026-11-06                                                             |
|:------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:----------|:-------------------------------------------------------------|:----------------------------------------------------------------------------------|
| hedging unwinding | COIN (z -2.1)                                                                                                                                                                                                                                                                                                                                                         | 1 of 29   | 205 flags · +1.7% vs avg name · 60% beat it                  | 24 flags, 10 distinct · +2.7% vs avg name · 70% beat it                           |
| stretched up      | CRWV (+32%, z 1.6, turnover 1.2×, not crowded, fade active), NET (+24%, z 1.8, not crowded, fade not yet active), ARM (+22%, z 1.5, sector-rel +15%, turnover 1.6×, not crowded, fade not yet active), SMCI (+22%, z 1.9, sector-rel +15%, turnover 0.7×, not crowded, fade active), RGTI (+14%, z 0.7, turnover 1.9×, not crowded, news-driven, fade not yet active) | 27 of 41  | 660 flags · -1.5% vs avg name · 41% beat it                  | 167 flags, 58 distinct · -0.9% vs avg name · 45% beat it                          |
| washed out        | none                                                                                                                                                                                                                                                                                                                                                                  | 0 of 29   | 118 flags · -0.1% vs avg name · 57% beat it (no edge so far) | 61 flags, 34 distinct · +3.1% vs avg name · 53% beat it                           |
| puts closing      | MRVL (100% puts), IBIT (100% puts), WULF (100% puts), RKLB (100% puts), NFLX (100% puts)                                                                                                                                                                                                                                                                              | 9 of 46   | 858 flags · +0.7% vs avg name · 56% beat it (to 2026-11-16)  | 110 flags, 38 distinct · +1.2% vs avg name · 61% beat it (counts from 2026-11-16) |

_Records as of 2026-12-14 (the latest flag night whose 5-session outcome is known; a flag resolves 5 clean sessions later, bad snapshots skipped). Backtest records are frozen (records/prelive_frozen.json). Live: a name flagged again within 5 sessions counts once (distinct); the stats are over the distinct flags._

_Stretched up by regime (every flag since the history began, distinct, vs avg name over 5 sessions): risk-off -2.4% (n 79) · neutral -2.7% (n 113) · risk-on -0.3% (n 52); elevated+ vol -2.6% (n 199) · normal vol +0.2% (n 45)._

_Experimental, not proven. Hedging unwinding = tonight's Skew/IV at z -1.5 or lower against the name's own norm, net of the board (as the Hedging column): protection being sold off. Stretched up = price up 5% or more over the last 5 sessions; z = that move over its 20-session realised vol, sector-rel = against its sector ETF, turnover = 5-session options premium over its 60-session average, crowded = at least 2 of: least put-skewed, hedging easing (z −1 or lower), Bull flow; fade active = the first down night with a 10+ rank drop while z is 1.5 or more. Washed out = down 5% or more with hedging at z +2 or more on its own norm. Puts closing = the fifth of names where puts made up most of the out-of-the-money positions closed in the previous session (volume matched against the drop in open interest): protection taken off. The record columns score each past flag 5 sessions later against the average name that night (prices from the option chains' implied forwards). The backtest is in-sample: the thresholds were picked on that same history, so it flatters the flags; the live column counts only flags raised since this block was added and is the one that matters. If the live record does not hold up, the block goes. Not a price forecast._

_Left out of the records: 8 five-session outcome(s) beyond ±60% or across a broken price, latest IONQ 11-20 +67%, QBTS 11-20 +63%, RGTI 11-20 +68%._

## Research detectors (not promoted)

- BOUNCE SETUP: unwind after stress (fired 12-17; stress peak 12-10)
- Call-skewed breadth 3% of 29 names (60-session pct 38%), speculative 0% · COIN call-skewed 1 night (INVERTED); CIFR (INFORMED-LIKE); HIMS (INFORMED-LIKE); IBIT (INFORMED-LIKE) · entering inverted: COIN
- TOP SETUP: complacent 3 nights (deep_contango, board_easy, gex_pinned) — watching for first turn

_Research only: these detectors are scored in reports/research/summary.md and reach the email only once their record passes the promotion rule (n ≥ 30 distinct events, CI clear of 0, same sign as before live). Setup readings are early by design; the trigger is the timing signal. Describes positioning, not a price forecast._

---

# Flow Detail

## T4 — OTM Flow Summary (ranked by OTM Call/Put premium ratio)

|   Rank | Ticker   |   Premium Ratio |   Premium Ratio All |   Total Call Premium |   Total Put Premium |   Net Signed Premium |   Close Price | 1-Day Return   | 1-Week Return   | % Close to MA20   | % Close to MA50   | % Close to High   | % Close to Low   |   52 Week High |   52 Week Low |   MA20 | MA50   |
|-------:|:---------|----------------:|--------------------:|---------------------:|--------------------:|---------------------:|--------------:|:---------------|:----------------|:------------------|:------------------|:------------------|:-----------------|---------------:|--------------:|-------:|:-------|
|      1 | TLT      |            9.04 |                0.06 |            2,669,811 |             295,252 |             -762,211 |         79.88 | -0.13%         | -2.32%          | -1.33%            | -1.16%            | -12.08%           | 4.51%            |          90.86 |         76.43 |  80.95 | 80.82  |
|      2 | GLD      |            4.8  |                0.19 |           16,060,049 |           3,347,495 |             -114,193 |        329.68 | -0.49%         | -3.26%          | -2.19%            | -6.75%            | -35.32%           | 5.01%            |         509.7  |        313.96 | 337.08 | 353.55 |
|      3 | AMZN     |            4.12 |               10.83 |           56,827,405 |          13,800,085 |            1,251,625 |        272.83 | 1.19%          | 8.10%           | 6.10%             | 6.16%             | -5.00%            | 39.20%           |         287.2  |        196    | 257.15 | 257.00 |
|      4 | INTC     |            3.94 |                0.15 |           15,185,219 |           3,852,397 |               62,443 |         56.87 | -3.94%         | 4.06%           | 0.01%             | -14.62%           | -60.05%           | 62.72%           |         142.35 |         34.95 |  56.86 | 66.60  |
|      5 | QCOM     |            3.45 |                0.59 |            4,140,625 |           1,199,563 |              695,037 |        161.79 | -2.03%         | 3.94%           | -0.39%            | -3.54%            | -37.75%           | 32.63%           |         259.92 |        121.99 | 162.42 | 167.73 |
|      6 | SLV      |            3.43 |                3.24 |            3,404,502 |             991,639 |             -674,571 |         37.42 | -1.27%         | -4.83%          | -4.67%            | -14.49%           | -65.93%           | 8.53%            |         109.83 |         34.48 |  39.25 | 43.76  |
|      7 | WULF     |            3.22 |                0.81 |            1,138,766 |             353,622 |             -226,890 |          9.92 | -4.43%         | 7.36%           | -7.32%            | -13.53%           | -66.76%           | 20.10%           |          29.84 |          8.26 |  10.7  | 11.47  |
|      8 | NVDA     |            3.12 |                0.09 |          107,841,018 |          34,606,248 |           -4,127,633 |        134.93 | -4.60%         | 5.80%           | -2.70%            | -20.89%           | -44.56%           | 14.11%           |         243.37 |        118.25 | 138.68 | 170.55 |
|      9 | GOOGL    |            3.06 |                0.36 |           18,817,151 |           6,147,025 |           -1,972,467 |        289.92 | -0.08%         | 7.84%           | 3.10%             | -1.72%            | -29.05%           | 11.94%           |         408.61 |        259    | 281.22 | 295.01 |
|     10 | TSM      |            3.03 |                0.22 |           22,946,503 |           7,566,168 |             -815,056 |        347.09 | -3.06%         | 4.87%           | -0.26%            | -8.55%            | -28.80%           | 18.79%           |         487.47 |        292.2  | 348    | 379.55 |
|     11 | RIOT     |            2.83 |                2.41 |            6,513,118 |           2,302,459 |              384,119 |         17.24 | -1.77%         | 4.68%           | -3.38%            | 5.42%             | -43.14%           | 49.91%           |          30.32 |         11.5  |  17.84 | 16.35  |
|     12 | UNH      |            2.71 |                2.72 |           10,014,100 |           3,691,150 |            1,054,948 |        344.11 | -1.32%         | 0.71%           | -1.72%            | -8.95%            | -25.46%           | 34.43%           |         461.62 |        255.97 | 350.15 | 377.94 |
|     13 | SNDK     |            2.64 |                0.64 |           28,220,932 |          10,689,376 |              -56,173 |         86.34 | -6.00%         | 0.88%           | -3.35%            | -26.26%           | -70.66%           | 195.18%          |         294.3  |         29.25 |  89.33 | 117.08 |
|     14 | NET      |            2.54 |                1.91 |            4,388,970 |           1,730,534 |             -645,721 |        388.59 | -2.36%         | 25.58%          | 12.99%            | 22.47%            | -2.36%            | 144.66%          |         398    |        158.83 | 343.93 | 317.30 |
|     15 | COIN     |            2.45 |                0.04 |            5,262,843 |           2,147,417 |              -57,074 |         97.08 | 0.26%          | -0.46%          | -1.85%            | -23.69%           | -63.10%           | 14.62%           |         263.07 |         84.7  |  98.91 | 127.22 |
|     16 | BABA     |            2.33 |                0.04 |            2,465,136 |           1,059,103 |             -787,439 |         84.65 | -0.08%         | -2.95%          | -1.54%            | -10.31%           | -53.26%           | 4.56%            |         181.1  |         80.96 |  85.97 | 94.38  |
|     17 | NFLX     |            2.02 |                1.42 |            6,519,000 |           3,223,658 |            1,459,039 |         63.2  | 0.21%          | 2.12%           | 4.82%             | 0.95%             | -41.99%           | 11.74%           |         108.95 |         56.56 |  60.29 | 62.61  |
|     18 | GOOG     |            1.98 |                0.08 |            9,525,576 |           4,809,898 |             -911,026 |        286.02 | 0.05%          | 8.01%           | 3.04%             | -2.03%            | -29.29%           | 11.80%           |         404.47 |        255.82 | 277.59 | 291.94 |
|     19 | CRWD     |            1.94 |                3    |            6,902,142 |           3,551,073 |             -593,489 |        253.46 | -1.04%         | 9.53%           | 5.63%             | 6.11%             | -11.68%           | 195.82%          |         286.99 |         85.68 | 239.94 | 238.86 |
|     19 | AVGO     |            1.94 |                0.63 |           23,707,984 |          12,189,407 |           -5,633,814 |        388.94 | -2.71%         | 10.87%          | 14.03%            | 15.68%            | -21.43%           | 39.91%           |         495    |        278    | 341.09 | 336.22 |
|     21 | MSTR     |            1.92 |                9.02 |           14,274,619 |           7,425,007 |             -193,405 |         61.51 | 6.09%          | 2.24%           | -9.17%            | -40.41%           | -68.78%           | 19.09%           |         197    |         51.65 |  67.72 | 103.22 |
|     22 | IREN     |            1.86 |                0.83 |            3,613,166 |           1,942,281 |           -1,005,665 |         12.34 | -8.59%         | 2.32%           | -9.50%            | -35.44%           | -82.55%           | 11.47%           |          70.71 |         11.07 |  13.64 | 19.12  |
|     23 | TSLA     |            1.76 |                2.24 |           58,773,942 |          33,400,504 |           -4,239,553 |        392.16 | 0.16%          | 12.31%          | 2.03%             | 2.64%             | -20.29%           | 31.87%           |         491.97 |        297.38 | 384.36 | 382.07 |
|     24 | ARM      |            1.65 |                0.04 |            3,128,323 |           1,897,909 |             -279,850 |        187.13 | -5.11%         | 19.23%          | 10.43%            | -1.64%            | -58.66%           | 87.09%           |         452.7  |        100.02 | 169.45 | 190.26 |
|     25 | SPCX     |            1.4  |                2.29 |           26,207,220 |          18,670,995 |            1,449,182 |        150.35 | -0.94%         | 3.86%           | 7.01%             | 6.21%             | -33.37%           | 43.42%           |         225.64 |        104.83 | 140.51 | 141.55 |
|     26 | ANT      |            1.22 |                1.93 |           91,062,081 |          74,408,002 |           45,140,737 |        137.85 | -7.17%         | 13.33%          | 15.64%            | N/A               | -11.63%           | 86.66%           |         155.99 |         73.85 | 119.21 | N/A    |
|     27 | IBIT     |            1.21 |                0.98 |            9,616,698 |           7,952,310 |           -1,811,561 |         26.59 | 5.22%          | 1.18%           | -7.58%            | -28.36%           | -52.18%           | 10.70%           |          55.6  |         24.02 |  28.77 | 37.11  |
|     28 | MRVL     |            1.19 |                2.42 |            8,514,769 |           7,172,304 |           -1,704,015 |        161.53 | -7.64%         | 8.51%           | 5.77%             | -7.99%            | -51.03%           | 128.50%          |         329.88 |         70.69 | 152.72 | 175.55 |
|     29 | SMCI     |            1.03 |                0.54 |            1,624,163 |           1,574,067 |               57,059 |         25.98 | -1.78%         | 20.39%          | 8.78%             | -6.45%            | -49.46%           | 33.37%           |          51.4  |         19.48 |  23.88 | 27.77  |
|     30 | SPY      |            0.91 |                4.21 |          150,442,931 |         164,948,933 |           10,405,150 |        728.7  | -0.38%         | 3.32%           | 1.14%             | -1.54%            | -6.77%            | 15.80%           |         781.62 |        629.28 | 720.49 | 740.07 |
|     31 | QQQ      |            0.69 |                1.21 |          136,609,014 |         197,749,926 |          -51,424,663 |        669.19 | -1.30%         | 4.47%           | 2.52%             | -0.88%            | -12.28%           | 20.44%           |         762.86 |        555.6  | 652.72 | 675.13 |
|     32 | AAPL     |            0.52 |                0.41 |           16,572,151 |          31,634,323 |             -629,422 |        341.54 | -0.14%         | 0.85%           | -0.86%            | -1.18%            | -5.35%            | 40.31%           |         360.83 |        243.42 | 344.49 | 345.61 |
|     33 | CRWV     |            0.47 |                0.28 |            4,137,321 |           8,836,648 |           -1,351,185 |         52.27 | -4.72%         | 28.27%          | 10.40%            | 0.45%             | -62.19%           | 39.76%           |         138.25 |         37.4  |  47.35 | 52.03  |
|     33 | XLF      |            0.47 |                0.41 |              466,821 |             993,433 |                2,766 |         55.25 | 0.55%          | 1.73%           | -0.50%            | -1.67%            | -7.98%            | 15.90%           |          60.04 |         47.67 |  55.53 | 56.19  |
|     35 | SMH      |            0.39 |                0.67 |            8,999,583 |          23,343,853 |           -6,083,654 |        443.85 | -4.74%         | 3.94%           | 0.89%             | -7.92%            | -33.93%           | 23.96%           |         671.83 |        358.06 | 439.95 | 482.05 |
|     36 | ^VIX     |            0.12 |                0.5  |           12,842,210 |           1,536,743 |                    0 |         17.35 | 2.06%          | -25.38%         | -21.11%           | -19.00%           | -56.66%           | 29.67%           |          40.03 |         13.38 |  21.99 | 21.42  |

## T2 — Premium Ratio Leaderboard (all strikes, call subtotal ≥ $1,000,000)

|   Rank | Ticker   |   Premium Ratio |   Call Volume |   Call Premium |   Put Volume |   Put Premium |
|-------:|:---------|----------------:|--------------:|---------------:|-------------:|--------------:|
|      1 | AMZN     |           10.83 |       103,781 |     90,282,313 |       27,431 |     8,337,460 |
|      2 | MSTR     |            9.02 |        50,011 |     23,048,955 |       16,508 |     2,556,104 |
|      3 | SPY      |            4.21 |     2,203,555 |    370,745,149 |      145,647 |    87,960,441 |
|      4 | SLV      |            3.24 |        19,473 |      2,822,843 |          975 |       870,109 |
|      5 | CRWD     |            3    |         1,383 |      3,230,554 |          741 |     1,077,991 |
|      6 | UNH      |            2.72 |         5,782 |      7,903,225 |        1,878 |     2,902,880 |
|      7 | RKLB     |            2.46 |         1,018 |      1,057,074 |        1,427 |       429,221 |
|      8 | MRVL     |            2.42 |        10,013 |      6,737,966 |        2,867 |     2,788,469 |
|      9 | RIOT     |            2.41 |        89,908 |      5,452,554 |       18,488 |     2,259,487 |
|     10 | SPCX     |            2.29 |       128,816 |     20,860,773 |       26,851 |     9,107,750 |
|     11 | TSLA     |            2.24 |       146,415 |     56,479,557 |      136,710 |    25,238,839 |
|     12 | ANT      |            1.93 |        21,795 |     78,464,962 |       63,116 |    40,622,770 |
|     13 | NET      |            1.91 |           840 |      1,910,564 |          441 |     1,000,644 |
|     14 | NFLX     |            1.42 |        12,195 |      2,955,379 |       13,069 |     2,081,109 |
|     15 | QQQ      |            1.21 |     1,427,339 |    403,972,040 |       70,434 |   333,835,256 |
|     16 | IBIT     |            0.98 |       101,768 |      6,291,608 |       56,069 |     6,403,810 |
|     17 | IREN     |            0.83 |        20,120 |      1,624,622 |       17,767 |     1,966,851 |
|     18 | SMH      |            0.67 |         6,851 |      7,470,358 |        6,522 |    11,169,470 |
|     19 | SNDK     |            0.64 |        31,041 |     30,035,512 |        4,489 |    46,870,118 |
|     20 | AVGO     |            0.63 |         9,401 |      9,546,218 |        3,019 |    15,240,760 |
|     21 | QCOM     |            0.59 |        11,594 |      2,742,823 |        1,004 |     4,629,640 |
|     22 | ^VIX     |            0.5  |        43,161 |      5,087,613 |       64,488 |    10,103,010 |
|     23 | AAPL     |            0.41 |        80,017 |     12,129,887 |       38,567 |    29,374,298 |
|     24 | GOOGL    |            0.36 |        15,388 |     11,855,089 |       11,030 |    32,656,714 |
|     25 | CRWV     |            0.28 |         8,355 |      1,768,831 |       38,528 |     6,278,080 |
|     26 | TSM      |            0.22 |        24,320 |     15,043,116 |        5,662 |    68,943,119 |
|     27 | GLD      |            0.19 |        24,482 |      7,675,161 |        4,450 |    39,662,625 |
|     28 | INTC     |            0.15 |        26,154 |      6,404,477 |        9,613 |    44,138,685 |
|     29 | NVDA     |            0.09 |       196,238 |     38,119,168 |       54,336 |   406,482,238 |
|     30 | GOOG     |            0.08 |         6,242 |      4,279,861 |        3,800 |    51,103,095 |
|     31 | TLT      |            0.06 |        16,232 |      1,456,798 |       22,924 |    22,805,991 |
|     32 | BABA     |            0.04 |        10,084 |      1,447,448 |       12,209 |    35,923,260 |
|     32 | COIN     |            0.04 |         8,054 |      2,124,880 |        4,435 |    52,076,011 |
|     32 | ARM      |            0.04 |           882 |      2,199,230 |        3,697 |    59,322,951 |

## T1 — Top 4 Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL270219C00340000  |         2,927 |      4,829,550 | AAPL270219P00330000  |       17,917 |    16,304,470 |
| AAPL     | AAPL261223C00342500  |        29,878 |      3,674,994 | AAPL261224P00405000  |          710 |     4,483,650 |
| AAPL     | AAPL261223C00345000  |        43,163 |      1,985,498 | AAPL261223P00342500  |       19,222 |     4,421,060 |
| AAPL     | AAPL270115C00350000  |         4,049 |      1,639,845 | AAPL261224P00400000  |          718 |     4,165,118 |
| AMZN     | AMZN270219C00270000  |        24,239 |     44,527,043 | AMZN270115P00300000  |          988 |     2,755,532 |
| AMZN     | AMZN270219C00285000  |        24,680 |     27,641,600 | AMZN270115P00270000  |        4,174 |     2,637,968 |
| AMZN     | AMZN270115C00270000  |        10,171 |     10,069,290 | AMZN270219P00270000  |        1,197 |     1,637,496 |
| AMZN     | AMZN261223C00272500  |        44,691 |      8,044,380 | AMZN261223P00270000  |       21,072 |     1,306,464 |
| ANT      | ANT270115C00090000   |         4,820 |     23,791,520 | ANT261224P00140000   |       44,827 |    20,172,150 |
| ANT      | ANT270115C00100000   |         5,269 |     20,812,550 | ANT270219P00145000   |        4,471 |     8,445,719 |
| ANT      | ANT270115C00115000   |         7,557 |     19,920,252 | ANT270219P00125000   |        6,485 |     6,050,505 |
| ANT      | ANT270219C00110000   |         4,149 |     13,940,640 | ANT261224P00145000   |        7,333 |     5,954,396 |
| ARM      | ARM261224C00121000   |            95 |        624,150 | ARM270115P00360000   |        1,600 |    27,880,000 |
| ARM      | ARM261224C00120000   |            93 |        620,961 | ARM270115P00420000   |        1,050 |    24,596,250 |
| ARM      | ARM261224C00125000   |            79 |        486,719 | ARM270115P00280000   |          550 |     5,090,800 |
| ARM      | ARM270115C00200000   |           615 |        467,400 | ARM270219P00210000   |          497 |     1,755,901 |
| AVGO     | AVGO270115C00400000  |         2,429 |      2,975,525 | AVGO270115P00500000  |          600 |     6,723,000 |
| AVGO     | AVGO261223C00385000  |         4,151 |      2,494,751 | AVGO270219P00400000  |        1,133 |     3,648,260 |
| AVGO     | AVGO270219C00360000  |           465 |      2,115,750 | AVGO270115P00460000  |          400 |     2,876,000 |
| AVGO     | AVGO261223C00382500  |         2,356 |      1,960,192 | AVGO270115P00400000  |          886 |     1,993,500 |
| BABA     | BABA270115C00090000  |         3,741 |        576,114 | BABA270115P00120000  |        4,830 |    17,228,610 |
| BABA     | BABA270115C00085000  |         1,394 |        425,170 | BABA270115P00130000  |        2,431 |    10,915,190 |
| BABA     | BABA261224C00085000  |         3,888 |        272,160 | BABA270115P00115000  |        2,354 |     7,403,330 |
| BABA     | BABA261231C00085000  |         1,061 |        174,004 | BABA270115P00080000  |        2,594 |       376,130 |
| COIN     | COIN270219C00110000  |           830 |        593,450 | COIN270115P00250000  |        2,014 |    31,275,406 |
| COIN     | COIN261224C00100000  |         4,090 |        519,430 | COIN270115P00160000  |        1,225 |     8,091,125 |
| COIN     | COIN270115C00110000  |         1,698 |        509,400 | COIN270115P00210000  |          666 |     7,579,080 |
| COIN     | COIN261224C00095000  |         1,436 |        502,600 | COIN270115P00190000  |          530 |     5,130,400 |
| CRWD     | CRWD270115C00150000  |           120 |      1,248,120 | CRWD270115P00247500  |          324 |       387,180 |
| CRWD     | CRWD261231C00255000  |           999 |        765,234 | CRWD270115P00255000  |          188 |       293,656 |
| CRWD     | CRWD270219C00090000  |            40 |        646,000 | CRWD270115P00250000  |          154 |       203,280 |
| CRWD     | CRWD270219C00250000  |           224 |        571,200 | CRWD270219P00260000  |           75 |       193,875 |
| CRWV     | CRWV270115C00060000  |         3,653 |        712,335 | CRWV270115P00050000  |        5,305 |     1,872,665 |
| CRWV     | CRWV261224C00052000  |         2,850 |        427,500 | CRWV261224P00050000  |       30,281 |     1,604,893 |
| CRWV     | CRWV261224C00050000  |         1,136 |        314,672 | CRWV270115P00060000  |        1,512 |     1,566,432 |
| CRWV     | CRWV270219C00060000  |           716 |        314,324 | CRWV270219P00055000  |        1,430 |     1,234,090 |
| GLD      | GLD270115C00350000   |        10,975 |      2,579,125 | GLD270115P00425000   |        2,425 |    23,280,000 |
| GLD      | GLD270219C00330000   |         1,774 |      2,536,820 | GLD261231P00400000   |        1,500 |    10,642,500 |
| GLD      | GLD270115C00355000   |        10,332 |      1,673,784 | GLD270115P00475000   |          250 |     3,648,750 |
| GLD      | GLD270219C00350000   |         1,401 |        885,432 | GLD270115P00405000   |          275 |     2,091,375 |
| GOOG     | GOOG270115C00100000  |            80 |      1,472,000 | GOOG270115P00480000  |        1,900 |    36,698,500 |
| GOOG     | GOOG261224C00287500  |         4,817 |        987,485 | GOOG270115P00360000  |        1,125 |     8,229,375 |
| GOOG     | GOOG270115C00250000  |           251 |        946,270 | GOOG270115P00365000  |          536 |     4,191,520 |
| GOOG     | GOOG270115C00290000  |         1,094 |        874,106 | GOOG270115P00370000  |          239 |     1,983,700 |
| GOOGL    | GOOGL261223C00235000 |           620 |      3,271,740 | GOOGL270115P00360000 |        1,908 |    13,252,968 |
| GOOGL    | GOOGL261223C00237500 |           596 |      2,999,072 | GOOGL270115P00355000 |        1,908 |    12,268,440 |
| GOOGL    | GOOGL261223C00230000 |           481 |      2,846,077 | GOOGL270115P00370000 |          782 |     6,408,490 |
| GOOGL    | GOOGL261223C00290000 |        13,691 |      2,738,200 | GOOGL261223P00287500 |        6,432 |       726,816 |
| IBIT     | IBIT261224C00027000  |        46,420 |      2,413,840 | IBIT261231P00026000  |       49,387 |     4,049,734 |
| IBIT     | IBIT261222C00026000  |        23,228 |      1,858,240 | IBIT270115P00031000  |        2,028 |     1,095,120 |
| IBIT     | IBIT261223C00027000  |        24,752 |      1,039,584 | IBIT270115P00026000  |        4,474 |       644,256 |
| IBIT     | IBIT261222C00025500  |         7,368 |        979,944 | IBIT270115P00060000  |          180 |       614,700 |
| INTC     | INTC270115C00060000  |         8,671 |      2,089,711 | INTC270115P00105000  |        4,580 |    21,892,400 |
| INTC     | INTC270219C00060000  |         3,621 |      1,821,363 | INTC270115P00100000  |        4,580 |    19,602,400 |
| INTC     | INTC261224C00056000  |         8,253 |      1,287,468 | INTC270115P00115000  |          303 |     1,755,885 |
| INTC     | INTC261231C00057000  |         5,609 |      1,205,935 | INTC270219P00115000  |          150 |       888,000 |
| IREN     | IREN270219C00015000  |         3,952 |        525,616 | IREN270115P00012000  |        5,361 |       616,515 |
| IREN     | IREN261231C00013000  |         9,825 |        461,775 | IREN261224P00013500  |        4,212 |       513,864 |
| IREN     | IREN270115C00013000  |         3,153 |        337,371 | IREN270115P00025000  |          360 |       460,440 |
| IREN     | IREN270219C00017000  |         3,190 |        299,860 | IREN261224P00012500  |        7,834 |       376,032 |
| MRVL     | MRVL261224C00160000  |         7,600 |      3,055,200 | MRVL270115P00170000  |          720 |     1,130,400 |
| MRVL     | MRVL270219C00170000  |         1,069 |      1,392,907 | MRVL270115P00160000  |          612 |       615,060 |
| MRVL     | MRVL261231C00135000  |           503 |      1,326,914 | MRVL270115P00145000  |        1,298 |       565,928 |
| MRVL     | MRVL270115C00160000  |           841 |        962,945 | MRVL261231P00177500  |          237 |       477,081 |
| MSTR     | MSTR261224C00054000  |        10,975 |      9,603,125 | MSTR270115P00045000  |        7,442 |       729,316 |
| MSTR     | MSTR261224C00060000  |        17,781 |      4,960,899 | MSTR270115P00065000  |          855 |       684,000 |
| MSTR     | MSTR261224C00058000  |        10,777 |      4,450,901 | MSTR261231P00054000  |        6,178 |       654,868 |
| MSTR     | MSTR261231C00061000  |        10,478 |      4,034,030 | MSTR270108P00055000  |        2,033 |       487,920 |
| NET      | NET270115C00390000   |           336 |        748,608 | NET270108P00390000   |          221 |       458,354 |
| NET      | NET270115C00400000   |           318 |        567,630 | NET270115P00410000   |           63 |       226,800 |
| NET      | NET270115C00380000   |           113 |        305,100 | NET270122P00405000   |           49 |       168,070 |
| NET      | NET270115C00360000   |            73 |        289,226 | NET270108P00375000   |          108 |       147,420 |
| NFLX     | NFLX270219C00065000  |         3,090 |      1,174,200 | NFLX270122P00063000  |        2,052 |       687,420 |
| NFLX     | NFLX270122C00065000  |         2,192 |        613,760 | NFLX270115P00070000  |          890 |       613,210 |
| NFLX     | NFLX270115C00065000  |         4,203 |        601,029 | NFLX261224P00063000  |        8,858 |       434,042 |
| NFLX     | NFLX270219C00070000  |         2,710 |        566,390 | NFLX270219P00060000  |        1,269 |       346,437 |
| NVDA     | NVDA261223C00135000  |        79,217 |     11,011,163 | NVDA270115P00200000  |       22,510 |   146,585,120 |
| NVDA     | NVDA270219C00150000  |        18,223 |      9,767,528 | NVDA270115P00220000  |       11,244 |    95,798,880 |
| NVDA     | NVDA261223C00136000  |        89,355 |      8,756,790 | NVDA270115P00205000  |       12,241 |    85,234,083 |
| NVDA     | NVDA261224C00126000  |         9,443 |      8,583,687 | NVDA270115P00230000  |        8,341 |    78,864,155 |
| QCOM     | QCOM261224C00162500  |         4,730 |      1,050,060 | QCOM270115P00210000  |          404 |     1,983,640 |
| QCOM     | QCOM261231C00165000  |         2,655 |        841,635 | QCOM270115P00200000  |          500 |     1,955,000 |
| QCOM     | QCOM261231C00170000  |         3,182 |        477,300 | QCOM270115P00240000  |           50 |       395,500 |
| QCOM     | QCOM261231C00162500  |         1,027 |        373,828 | QCOM270115P00220000  |           50 |       295,500 |
| QQQ      | QQQ261222C00667000   |       427,905 |    115,534,350 | QQQ261231P00715000   |       39,503 |   189,179,867 |
| QQQ      | QQQ261222C00666000   |       290,023 |    105,278,349 | QQQ270115P00730000   |       10,154 |    63,929,584 |
| QQQ      | QQQ261222C00665000   |       209,229 |     98,128,401 | QQQ270115P00725000   |       10,039 |    58,176,005 |
| QQQ      | QQQ261222C00668000   |       500,182 |     85,030,940 | QQQ270219P00670000   |       10,738 |    22,549,800 |
| RIOT     | RIOT270219C00022000  |        51,118 |      4,242,794 | RIOT270115P00017000  |       15,339 |     2,070,765 |
| RIOT     | RIOT261224C00018000  |        31,912 |        670,152 | RIOT261224P00017000  |        1,676 |        68,716 |
| RIOT     | RIOT270115C00018000  |         2,307 |        269,919 | RIOT261224P00018000  |          704 |        66,176 |
| RIOT     | RIOT261231C00018000  |         4,571 |        269,689 | RIOT261224P00017500  |          769 |        53,830 |
| RKLB     | RKLB261224C00035000  |           330 |        714,450 | RKLB270115P00060000  |          435 |       267,525 |
| RKLB     | RKLB270115C00055000  |           688 |        342,624 | RKLB270115P00050000  |          992 |       161,696 |
| SLV      | SLV270115C00037000   |         9,022 |      1,804,400 | SLV270115P00057500   |          165 |       335,775 |
| SLV      | SLV270219C00044000   |         4,153 |        344,699 | SLV261231P00045000   |          309 |       240,093 |
| SLV      | SLV261231C00031000   |           530 |        339,200 | SLV270115P00070000   |           50 |       163,000 |
| SLV      | SLV270122C00042000   |         5,768 |        334,544 | SLV261231P00040000   |          451 |       131,241 |
| SMCI     | SMCI270115C00030000  |         5,076 |        269,028 | SMCI270115P00024000  |        5,160 |       500,520 |
| SMH      | SMH261223C00440000   |         6,027 |      4,375,602 | SMH270219P00460000   |        1,106 |     4,130,910 |
| SMH      | SMH270219C00270000   |            62 |      1,081,652 | SMH261231P00440000   |        2,802 |     2,998,140 |
| SMH      | SMH261224C00390000   |           196 |      1,039,584 | SMH270219P00430000   |        1,084 |     2,525,720 |
| SMH      | SMH270115C00450000   |           566 |        973,520 | SMH270115P00420000   |        1,530 |     1,514,700 |
| SNDK     | SNDK270219C00080000  |        10,383 |     16,197,480 | SNDK270115P00206250  |        1,650 |    19,998,000 |
| SNDK     | SNDK270115C00090000  |        11,429 |      6,743,110 | SNDK270115P00175000  |        2,239 |    19,618,118 |
| SNDK     | SNDK270219C00092500  |         5,121 |      5,110,758 | SNDK270115P00212500  |          300 |     3,804,000 |
| SNDK     | SNDK261231C00085000  |         4,108 |      1,984,164 | SNDK270115P00200000  |          300 |     3,450,000 |
| SPCX     | SPCX261223C00150000  |        44,496 |      7,475,328 | SPCX270219P00150000  |        3,050 |     3,370,250 |
| SPCX     | SPCX270115C00150000  |         7,008 |      4,891,584 | SPCX270122P00165000  |        1,466 |     2,440,890 |
| SPCX     | SPCX261223C00152500  |        64,191 |      4,557,561 | SPCX261223P00150000  |       14,593 |     1,926,276 |
| SPCX     | SPCX270115C00160000  |        13,121 |      3,936,300 | SPCX261224P00150000  |        7,742 |     1,370,334 |
| SPY      | SPY261222C00727000   |       770,482 |    123,277,120 | SPY270115P00785000   |        6,061 |    34,808,323 |
| SPY      | SPY261222C00726000   |       414,904 |    108,289,944 | SPY270219P00670000   |       42,766 |    19,971,722 |
| SPY      | SPY261222C00728000   |     1,017,153 |     70,183,557 | SPY270115P00790000   |        3,009 |    18,827,313 |
| SPY      | SPY270115C00050000   |         1,016 |     68,994,528 | SPY261223P00727000   |       93,811 |    14,353,083 |
| TLT      | TLT270115C00080000   |         7,580 |        712,520 | TLT270115P00090000   |        7,501 |     7,538,505 |
| TLT      | TLT270219C00080000   |         1,886 |        286,672 | TLT270115P00091000   |        4,893 |     5,382,300 |
| TLT      | TLT270115C00081000   |         4,709 |        235,450 | TLT270115P00087000   |        7,506 |     5,291,730 |
| TLT      | TLT270219C00081000   |         2,057 |        222,156 | TLT270115P00095000   |        3,024 |     4,593,456 |
| TSLA     | TSLA261223C00390000  |        47,809 |     22,709,275 | TSLA261223P00390000  |       39,771 |     9,783,666 |
| TSLA     | TSLA261223C00387500  |        18,751 |     11,813,130 | TSLA261223P00387500  |       50,979 |     8,003,703 |
| TSLA     | TSLA261223C00392500  |        33,673 |     11,381,474 | TSLA261223P00392500  |       11,425 |     4,101,575 |
| TSLA     | TSLA261223C00395000  |        46,182 |     10,575,678 | TSLA261223P00385000  |       34,535 |     3,349,895 |
| TSM      | TSM270219C00380000   |        11,226 |     11,338,260 | TSM270115P00460000   |        2,332 |    26,274,644 |
| TSM      | TSM261231C00347500   |         1,870 |      1,335,180 | TSM270115P00500000   |        1,165 |    17,783,725 |
| TSM      | TSM270219C00450000   |        10,598 |      1,292,956 | TSM270115P00450000   |        1,350 |    14,069,700 |
| TSM      | TSM270219C00360000   |           626 |      1,076,720 | TSM270115P00480000   |          815 |    10,815,050 |
| UNH      | UNH270115C00350000   |         4,095 |      4,385,745 | UNH270115P00350000   |          605 |       885,115 |
| UNH      | UNH270219C00350000   |         1,430 |      2,675,530 | UNH270219P00340000   |          444 |       723,720 |
| UNH      | UNH270122C00335000   |           221 |        457,470 | UNH270115P00340000   |          700 |       700,000 |
| UNH      | UNH261224C00240000   |            36 |        384,480 | UNH270115P00390000   |          129 |       594,045 |
| WULF     | WULF270115C00010000  |         4,634 |        421,694 | WULF270219P00014000  |        1,001 |       434,434 |
| WULF     | WULF261231C00010000  |         2,992 |        137,632 | WULF270115P00009000  |        5,085 |       254,250 |
| XLF      | XLF270108C00056000   |         5,000 |        195,000 | XLF270115P00054000   |       16,877 |       675,080 |
| XLF      | XLF270115C00055000   |         1,704 |        192,552 | XLF270115P00056000   |        2,183 |       264,143 |
| ^VIX     | VIX270217C00030000   |        15,900 |      1,590,000 | VIX270120P00021000   |       16,875 |     4,708,125 |
| ^VIX     | VIX270217C00018000   |         4,274 |      1,367,680 | VIX270120P00018000   |       27,530 |     2,257,460 |
| ^VIX     | VIX270217C00035000   |        16,307 |      1,288,253 | VIX270120P00019500   |        9,608 |     1,681,400 |
| ^VIX     | VIX270120C00021000   |         6,680 |        841,680 | VIX270120P00019000   |       10,475 |     1,456,025 |

## T3 — Top 3 OTM Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL261223C00342500  |        29,878 |      3,674,994 | AAPL270219P00330000  |       17,917 |    16,304,470 |
| AAPL     | AAPL261223C00345000  |        43,163 |      1,985,498 | AAPL261223P00340000  |       39,722 |     3,972,200 |
| AAPL     | AAPL270115C00350000  |         4,049 |      1,639,845 | AAPL270115P00340000  |        3,904 |     2,479,040 |
| AMZN     | AMZN270219C00285000  |        24,680 |     27,641,600 | AMZN270115P00270000  |        4,174 |     2,637,968 |
| AMZN     | AMZN270115C00275000  |         9,266 |      6,625,190 | AMZN270219P00270000  |        1,197 |     1,637,496 |
| AMZN     | AMZN270115C00280000  |         6,160 |      3,049,200 | AMZN261223P00270000  |       21,072 |     1,306,464 |
| ANT      | ANT261224C00140000   |        40,228 |      9,252,440 | ANT270219P00125000   |        6,485 |     6,050,505 |
| ANT      | ANT270219C00145000   |         5,671 |      7,389,313 | ANT261224P00135000   |       28,218 |     5,643,600 |
| ANT      | ANT270115C00140000   |         6,422 |      5,908,240 | ANT261231P00130000   |       14,120 |     4,236,000 |
| ARM      | ARM270115C00200000   |           615 |        467,400 | ARM270219P00185000   |           98 |       194,530 |
| ARM      | ARM270219C00200000   |           253 |        423,016 | ARM270115P00175000   |          244 |       181,780 |
| ARM      | ARM270219C00195000   |           205 |        388,475 | ARM270115P00140000   |        1,318 |       133,118 |
| AVGO     | AVGO270115C00400000  |         2,429 |      2,975,525 | AVGO270219P00320000  |        2,312 |     1,271,600 |
| AVGO     | AVGO270219C00400000  |           826 |      1,884,932 | AVGO270115P00350000  |        2,027 |       861,475 |
| AVGO     | AVGO261224C00395000  |         5,906 |      1,488,312 | AVGO261231P00380000  |        1,296 |       732,240 |
| BABA     | BABA270115C00090000  |         3,741 |        576,114 | BABA270115P00080000  |        2,594 |       376,130 |
| BABA     | BABA270115C00085000  |         1,394 |        425,170 | BABA270115P00075000  |        2,196 |       105,408 |
| BABA     | BABA261224C00085000  |         3,888 |        272,160 | BABA270219P00080000  |          276 |        93,012 |
| COIN     | COIN270219C00110000  |           830 |        593,450 | COIN270115P00095000  |          247 |       152,152 |
| COIN     | COIN261224C00100000  |         4,090 |        519,430 | COIN261224P00095000  |        1,108 |       151,796 |
| COIN     | COIN270115C00110000  |         1,698 |        509,400 | COIN261231P00092000  |          533 |       136,981 |
| CRWD     | CRWD261231C00255000  |           999 |        765,234 | CRWD270115P00247500  |          324 |       387,180 |
| CRWD     | CRWD270115C00280000  |           960 |        528,000 | CRWD270115P00250000  |          154 |       203,280 |
| CRWD     | CRWD270219C00260000  |           247 |        498,693 | CRWD270219P00220000  |          188 |       172,960 |
| CRWV     | CRWV270115C00060000  |         3,653 |        712,335 | CRWV270115P00050000  |        5,305 |     1,872,665 |
| CRWV     | CRWV270219C00060000  |           716 |        314,324 | CRWV261224P00050000  |       30,281 |     1,604,893 |
| CRWV     | CRWV270115C00062500  |         1,672 |        239,096 | CRWV270219P00050000  |        1,936 |     1,151,920 |
| GLD      | GLD270115C00350000   |        10,975 |      2,579,125 | GLD270115P00320000   |          363 |       164,439 |
| GLD      | GLD270219C00330000   |         1,774 |      2,536,820 | GLD270115P00315000   |          414 |       133,722 |
| GLD      | GLD270115C00355000   |        10,332 |      1,673,784 | GLD270115P00300000   |          912 |       106,704 |
| GOOG     | GOOG261224C00287500  |         4,817 |        987,485 | GOOG270219P00280000  |        1,081 |     1,520,967 |
| GOOG     | GOOG270115C00290000  |         1,094 |        874,106 | GOOG270115P00260000  |        1,886 |       339,480 |
| GOOG     | GOOG270219C00300000  |           583 |        749,155 | GOOG261224P00285000  |        1,229 |       264,235 |
| GOOGL    | GOOGL261223C00290000 |        13,691 |      2,738,200 | GOOGL261223P00287500 |        6,432 |       726,816 |
| GOOGL    | GOOGL270115C00300000 |         4,728 |      2,690,232 | GOOGL270115P00285000 |          951 |       676,161 |
| GOOGL    | GOOGL270115C00290000 |         1,260 |      1,278,900 | GOOGL261224P00285000 |        4,595 |       436,525 |
| IBIT     | IBIT261224C00027000  |        46,420 |      2,413,840 | IBIT261231P00026000  |       49,387 |     4,049,734 |
| IBIT     | IBIT261223C00027000  |        24,752 |      1,039,584 | IBIT270115P00026000  |        4,474 |       644,256 |
| IBIT     | IBIT261231C00028000  |        12,135 |        800,910 | IBIT270115P00024000  |        3,951 |       272,619 |
| INTC     | INTC270115C00060000  |         8,671 |      2,089,711 | INTC261224P00056000  |        5,670 |       379,890 |
| INTC     | INTC270219C00060000  |         3,621 |      1,821,363 | INTC270115P00050000  |        2,941 |       326,451 |
| INTC     | INTC261231C00057000  |         5,609 |      1,205,935 | INTC270219P00055000  |          618 |       304,674 |
| IREN     | IREN270219C00015000  |         3,952 |        525,616 | IREN270115P00012000  |        5,361 |       616,515 |
| IREN     | IREN261231C00013000  |         9,825 |        461,775 | IREN261224P00012000  |        7,660 |       183,840 |
| IREN     | IREN270115C00013000  |         3,153 |        337,371 | IREN270219P00012000  |          871 |       174,200 |
| MRVL     | MRVL270219C00170000  |         1,069 |      1,392,907 | MRVL270115P00160000  |          612 |       615,060 |
| MRVL     | MRVL270129C00165000  |           477 |        547,119 | MRVL270115P00145000  |        1,298 |       565,928 |
| MRVL     | MRVL261224C00162500  |         1,959 |        528,930 | MRVL270219P00140000  |          609 |       468,930 |
| MSTR     | MSTR270115C00070000  |         7,887 |      2,389,761 | MSTR270115P00045000  |        7,442 |       729,316 |
| MSTR     | MSTR261231C00065000  |         7,775 |      1,726,050 | MSTR261231P00054000  |        6,178 |       654,868 |
| MSTR     | MSTR261231C00064000  |         5,261 |      1,336,294 | MSTR270108P00055000  |        2,033 |       487,920 |
| NET      | NET270115C00390000   |           336 |        748,608 | NET270108P00375000   |          108 |       147,420 |
| NET      | NET270115C00400000   |           318 |        567,630 | NET270115P00360000   |          135 |       145,125 |
| NFLX     | NFLX270219C00065000  |         3,090 |      1,174,200 | NFLX270122P00063000  |        2,052 |       687,420 |
| NFLX     | NFLX270122C00065000  |         2,192 |        613,760 | NFLX261224P00063000  |        8,858 |       434,042 |
| NFLX     | NFLX270115C00065000  |         4,203 |        601,029 | NFLX270219P00060000  |        1,269 |       346,437 |
| NVDA     | NVDA261223C00135000  |        79,217 |     11,011,163 | NVDA261223P00134000  |       67,069 |     6,975,176 |
| NVDA     | NVDA270219C00150000  |        18,223 |      9,767,528 | NVDA270115P00130000  |        7,432 |     3,433,584 |
| NVDA     | NVDA261223C00136000  |        89,355 |      8,756,790 | NVDA261223P00133000  |       41,104 |     2,795,072 |
| QCOM     | QCOM261224C00162500  |         4,730 |      1,050,060 | QCOM270219P00150000  |          190 |       159,220 |
| QCOM     | QCOM261231C00165000  |         2,655 |        841,635 | QCOM270219P00155000  |          149 |       146,318 |
| QCOM     | QCOM261231C00170000  |         3,182 |        477,300 | QCOM270129P00160000  |          101 |        86,860 |
| QQQ      | QQQ261223C00670000   |        63,147 |     18,565,218 | QQQ270219P00650000   |       12,443 |    18,228,995 |
| QQQ      | QQQ270115C00670000   |         7,857 |     11,816,928 | QQQ270115P00665000   |       14,159 |    15,900,557 |
| QQQ      | QQQ270115C00680000   |         9,882 |      9,486,720 | QQQ270115P00630000   |       31,805 |    12,626,585 |
| RIOT     | RIOT270219C00022000  |        51,118 |      4,242,794 | RIOT270115P00017000  |       15,339 |     2,070,765 |
| RIOT     | RIOT261224C00018000  |        31,912 |        670,152 | RIOT261224P00017000  |        1,676 |        68,716 |
| RIOT     | RIOT270115C00018000  |         2,307 |        269,919 | RIOT270122P00017000  |          154 |        23,254 |
| SLV      | SLV270219C00044000   |         4,153 |        344,699 | SLV270115P00035000   |        1,485 |       118,800 |
| SLV      | SLV270122C00042000   |         5,768 |        334,544 | SLV270219P00034000   |          984 |       118,080 |
| SLV      | SLV270219C00043000   |         2,840 |        286,840 | SLV270219P00033000   |        1,072 |       101,840 |
| SMCI     | SMCI270115C00030000  |         5,076 |        269,028 | SMCI270115P00024000  |        5,160 |       500,520 |
| SMH      | SMH270115C00450000   |           566 |        973,520 | SMH261231P00440000   |        2,802 |     2,998,140 |
| SMH      | SMH270115C00475000   |           868 |        643,188 | SMH270219P00430000   |        1,084 |     2,525,720 |
| SMH      | SMH270115C00480000   |           821 |        513,125 | SMH270115P00420000   |        1,530 |     1,514,700 |
| SNDK     | SNDK270115C00090000  |        11,429 |      6,743,110 | SNDK270115P00080000  |        2,584 |     1,136,960 |
| SNDK     | SNDK270219C00092500  |         5,121 |      5,110,758 | SNDK261224P00085000  |        7,420 |     1,127,840 |
| SNDK     | SNDK270115C00100000  |         5,613 |      1,655,835 | SNDK270219P00070000  |        1,509 |       724,320 |
| SPCX     | SPCX261223C00152500  |        64,191 |      4,557,561 | SPCX270219P00150000  |        3,050 |     3,370,250 |
| SPCX     | SPCX270115C00160000  |        13,121 |      3,936,300 | SPCX261223P00150000  |       14,593 |     1,926,276 |
| SPCX     | SPCX261224C00152500  |        23,781 |      2,639,691 | SPCX261224P00150000  |        7,742 |     1,370,334 |
| SPY      | SPY270115C00735000   |        29,965 |     24,241,685 | SPY270219P00670000   |       42,766 |    19,971,722 |
| SPY      | SPY261223C00730000   |        79,251 |     12,600,909 | SPY261223P00727000   |       93,811 |    14,353,083 |
| SPY      | SPY261223C00729000   |        53,543 |     11,136,944 | SPY270219P00650000   |       38,307 |    12,449,775 |
| TLT      | TLT270115C00080000   |         7,580 |        712,520 | TLT270219P00079000   |        1,144 |       104,104 |
| TLT      | TLT270219C00080000   |         1,886 |        286,672 | TLT270129P00077500   |        1,588 |        36,524 |
| TSLA     | TSLA261223C00392500  |        33,673 |     11,381,474 | TSLA261223P00390000  |       39,771 |     9,783,666 |
| TSLA     | TSLA261223C00395000  |        46,182 |     10,575,678 | TSLA261223P00387500  |       50,979 |     8,003,703 |
| TSLA     | TSLA261231C00395000  |         9,765 |      7,665,525 | TSLA261223P00385000  |       34,535 |     3,349,895 |
| TSM      | TSM270219C00380000   |        11,226 |     11,338,260 | TSM270219P00340000   |        1,100 |     2,006,400 |
| TSM      | TSM261231C00347500   |         1,870 |      1,335,180 | TSM270115P00320000   |        1,132 |       566,000 |
| TSM      | TSM270219C00450000   |        10,598 |      1,292,956 | TSM270219P00330000   |          383 |       541,945 |
| UNH      | UNH270115C00350000   |         4,095 |      4,385,745 | UNH270219P00340000   |          444 |       723,720 |
| UNH      | UNH270219C00350000   |         1,430 |      2,675,530 | UNH270115P00340000   |          700 |       700,000 |
| UNH      | UNH270129C00365000   |           328 |        311,600 | UNH270219P00320000   |          536 |       499,016 |
| WULF     | WULF270115C00010000  |         4,634 |        421,694 | WULF270115P00009000  |        5,085 |       254,250 |
| XLF      | XLF270108C00056000   |         5,000 |        195,000 | XLF270115P00054000   |       16,877 |       675,080 |
| ^VIX     | VIX270217C00030000   |        15,900 |      1,590,000 | VIX270120P00017000   |       20,195 |       827,995 |
| ^VIX     | VIX270217C00018000   |         4,274 |      1,367,680 | VIX270217P00017000   |        7,953 |       397,650 |
| ^VIX     | VIX270217C00035000   |        16,307 |      1,288,253 | VIX270120P00016500   |        4,902 |       112,746 |

*premium = volume × lastPrice × 100 · OTM = calls strike>spot, puts strike<spot · T4 uses the cleaned chain: ≥2 DTE, OTM only, leveraged ETFs folded into their underlying, ^VIX ratio inverted · Net Signed Premium = bought calls/sold puts minus sold calls/bought puts, side from lastPrice vs bid/ask (prints outside the closing quote are not signed) · generated by options-flow-pipeline*

---

**Data quality:** requested: 56 · fetched: 56 · failed: 0 · gated: 10 · coverage: 71% quoted · 90% OI · stale volume: 19,368 contracts (35% of premium) dropped · run: scheduled 17:23 ET 12-22 · started 17:54 ET 12-22 (+31m)

_Signal check (next-day rank correlation, last 20 sessions): composite IC +0.071 (t +1.2, n=20) · flow_pct IC +0.003 (t +0.1, n=20) · trend_pct IC +0.065 (t +0.8, n=20)_

_Signal check, next 5 sessions (rank correlation, last 20 resolved sessions; windows overlap, so t is overstated): composite IC +0.069 (t +1.6, n=20) · flow_pct IC -0.164 (t -4.2, n=20) · trend_pct IC +0.159 (t +3.0, n=20)_