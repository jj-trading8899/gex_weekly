# Options Flow Report (v1.3) — 2026-12-23

**Run stats:** 56/56 tickers fetched · 0 failed · 48,330 contracts

> Changes (12-21): universe widened from 54 to 56 tickers (ANT, SPCX added).  
> Changes (12-22): data checks tightened: coverage printed nightly, DEGRADED/SKIP gate, bad nights (11-23, 11-30, 12-01, 12-15) out of every baseline and record; gamma label from raw SPY GEX (NEAR FLIP band ±$0.5bn); risk headline needs 2 nights.  
> Changes (12-22): live flag records recalculated without the bad nights, counting repeat flags once, so they do not compare with the records printed up to 12-21; backtest records frozen.  
> Changes (12-22): stretched-up names now show vol-scaled z, move vs sector ETF, options turnover, crowding and whether the fade has started; a live flag whose record reverses over 40+ flags is tagged weak. New research detectors are scored weekly (reports/research) and stay out of the email until proven.  
> Changes (12-23): backtest records redone without 08-27 (a bad snapshot: 4% of contracts quoted); stretched up now 660 flags at -1.5%, hedging unwinding 205 at +1.7%.  
> Changes (12-23): the scoreboard is now the strength rank: it describes current trend and flow and has not predicted returns so far. It shows each name's expected 5-day move (size, not direction); the report adds a shadow rank v2 and a signal check. The rank itself and the rank movers are unchanged.

## Market Regime

**risk-on · contango (VIX/VIX3M=0.82, DoD -0.04) · positive gamma (moves dampened) · elevated vol · trending — momentum tilted**

`Vol: ELEVATED · Trend: TREND · Risk: RISK_ON · Gamma: POSITIVE · SPY GEX: $8,434M`

_Risk inputs (ratio vs its 20-day average): XLY/XLP above, HYG/LQD above, SMH/SPY above, IWM/SPY below, SPY/TLT above (4 of 5 above; 4+ = risk-on, 1 or fewer = risk-off; the headline label changes after 2 nights in a row)._

_Pipeline knobs: mom×0.90 · conviction≥0.80_

## Strength rank (all tickers by composite)

_Describes current trend and flow. It has not predicted returns so far._

_ΔRank vs 2026-12-22 (last clean session; bad or degraded nights are never a baseline)._

| Rank (of 50)   | Ticker   | Composite   | Trend%   | Mom%   | Flow%   | Rot%   | Conviction   | ΔRank   | Exp. 5d move   |
|:---------------|:---------|:------------|:---------|:-------|:--------|:-------|:-------------|:--------|:---------------|
| 1              | AVGO     | 84.3        | 89       | 71     | 80      | 94     | NEUTRAL      | +2      | ±4%            |
| 2              | AMZN     | 75.3        | 91       | 73     | 61      | 96     | NEUTRAL      | -1      | ±3%            |
| 3              | SPCX     | 74.4        | 75       | 71     | 74      | N/A    | NEUTRAL      | +16     | ±4%            |
| 4              | MRVL     | 68.9        | 70       | 61     | 68      | 71     | NEUTRAL      | +23     | ±7%            |
| 5              | TSM      | 68.7        | 61       | 65     | 76      | 49     | NEUTRAL      | +3      | ±4%            |
| 6              | SNDK     | 67.7        | 59       | 59     | 75      | 53     | NEUTRAL      | +11     | ±9%            |
| 7              | AAPL     | 66.6        | 94       | 83     | 42      | 91     | NEUTRAL      | +9      | ±2%            |
| 8              | TSLA     | 65.4        | 64       | 55     | 67      | 69     | NEUTRAL      | +10     | ±4%            |
| 9              | XLU      | 65.2        | 84       | 70     | 48      | 84     | NEUTRAL      | +21     | —              |
| 10             | CRWD     | 63.6        | 92       | 79     | 38      | 90     | NEUTRAL      | -4      | ±6%            |
| 11             | RIOT     | 63.3        | 50       | 55     | 75      | 47     | NEUTRAL      | 0       | ±8%            |
| 12             | AI       | 61.5        | 19       | 24     | 100     | 14     | CONFLICT     | -2      | —              |
| 13             | UNH      | 59.6        | 73       | 66     | 47      | 71     | NEUTRAL      | -6      | ±4%            |
| 14             | QCOM     | 59.5        | 52       | 48     | 67      | 54     | NEUTRAL      | -5      | ±5%            |
| 15             | HIVE     | 58.7        | 17       | 16     | 96      | 20     | CONFLICT     | -3      | —              |
| 16             | NET      | 58.6        | 100      | 89     | 21      | 98     | CONFLICT     | -14     | ±6%            |
| 17             | WULF     | 57.2        | 25       | 30     | 86      | 28     | CONFLICT     | +14     | —              |
| 18             | GOOGL    | 56.2        | 45       | 44     | 66      | 50     | NEUTRAL      | -4      | ±3%            |
| 19             | GLD      | 55.8        | 47       | 53     | 64      | 43     | NEUTRAL      | -14     | ±3%            |
| 20             | SPY      | 54.5        | 86       | 76     | 26      | 79     | CONFLICT     | -5      | ±1%            |
| 21             | INTC     | 54.5        | 39       | 53     | 68      | 35     | NEUTRAL      | -8      | ±7%            |
| 22             | QBTS     | 53.8        | 16       | 13     | 88      | 20     | CONFLICT     | +4      | —              |
| 23             | MARA     | 53.5        | 12       | 16     | 90      | 10     | CONFLICT     | +27     | —              |
| 24             | EOSE     | 53.1        | 3        | 5      | 98      | 6      | CONFLICT     | -1      | —              |
| 25             | SMCI     | 52.9        | 44       | 51     | 61      | 41     | NEUTRAL      | +20     | ±8%            |
| 26             | ETHA     | 51.1        | 36       | 49     | 65      | 30     | NEUTRAL      | +17     | ±7%            |
| 27             | SLV      | 50.2        | 27       | 30     | 71      | 31     | CONFLICT     | -5      | ±5%            |
| 28             | ARM      | 50.0        | 48       | 56     | 51      | 46     | NEUTRAL      | +8      | ±7%            |
| 29             | SMR      | 48.2        | 2        | 3      | 90      | 1      | CONFLICT     | -4      | —              |
| 30             | QQQ      | 47.1        | 66       | 65     | 30      | 65     | NEUTRAL      | -2      | ±2%            |
| 31             | NFLX     | 45.9        | 42       | 47     | 49      | 44     | NEUTRAL      | -2      | ±5%            |
| 32             | TLT      | 44.1        | 55       | 44     | 35      | 64     | NEUTRAL      | -28     | ±1%            |
| 33             | RGTI     | 44.0        | 23       | 25     | 62      | 27     | NEUTRAL      | -13     | —              |
| 34             | NVDA     | 41.8        | 33       | 43     | 50      | 31     | NEUTRAL      | -13     | ±5%            |
| 35             | XLF      | 39.5        | 81       | 69     | 2       | 83     | CONFLICT     | +2      | —              |
| 36             | RKLB     | 38.9        | 34       | 37     | 43      | 40     | NEUTRAL      | +11     | ±7%            |
| 37             | SMH      | 34.7        | 58       | 60     | 14      | 50     | NEUTRAL      | +7      | ±4%            |
| 38             | MSTR     | 34.0        | 20       | 34     | 46      | 12     | NEUTRAL      | +2      | ±10%           |
| 39             | GOOG     | 31.9        | 41       | 42     | 24      | 47     | NEUTRAL      | -7      | ±3%            |
| 40             | BABA     | 31.5        | 38       | 46     | 26      | 37     | NEUTRAL      | -7      | ±5%            |
| 41             | COIN     | 30.6        | 22       | 28     | 38      | 20     | NEUTRAL      | -3      | ±8%            |
| 42             | IBIT     | 28.7        | 30       | 37     | 28      | 24     | NEUTRAL      | 0       | ±7%            |
| 43             | CIFR     | 26.9        | 9        | 13     | 43      | 7      | NEUTRAL      | -4      | —              |
| 44             | IREN     | 25.2        | 6        | 11     | 42      | 1      | NEUTRAL      | +2      | ±11%           |
| 45             | CRWV     | 24.3        | 28       | 33     | 21      | 29     | NEUTRAL      | +4      | ±9%            |
| 46             | IONQ     | 22.2        | 31       | 32     | 14      | 37     | NEUTRAL      | -12     | —              |
| 47             | OKLO     | 17.8        | 11       | 9      | 24      | 13     | NEUTRAL      | +1      | —              |
| 48             | HIMS     | 15.2        | 14       | 13     | 16      | 16     | NEUTRAL      | -7      | —              |
| 49             | CLSK     | 15.1        | 8        | 10     | 22      | 7      | NEUTRAL      | -14     | —              |
| 50             | OPEN     | 10.5        | 5        | 4      | 16      | 8      | NEUTRAL      | -26     | —              |
| —              | XLV      | 72.9†       | 98       | 90     | N/A     | 93     | NEUTRAL      | ·       | —              |
| —              | XLE      | 72.2†       | 97       | 94     | N/A     | 84     | NEUTRAL      | ·       | —              |
| —              | XLP      | 71.5†       | 95       | 85     | N/A     | 89     | NEUTRAL      | ·       | —              |
| —              | XLRE     | 67.8†       | 88       | 71     | N/A     | 88     | NEUTRAL      | ·       | —              |
| —              | XLY      | 65.5†       | 83       | 69     | N/A     | 84     | NEUTRAL      | ·       | —              |
| —              | XLB      | 64.1†       | 80       | 79     | N/A     | 72     | NEUTRAL      | ·       | —              |
| —              | BIL      | 63.3†       | 78       | 77     | N/A     | 74     | NEUTRAL      | ·       | —              |
| —              | XLC      | 62.6†       | 77       | 64     | N/A     | 83     | NEUTRAL      | ·       | —              |
| —              | XLI      | 60.4†       | 72       | 63     | N/A     | 70     | NEUTRAL      | ·       | —              |
| —              | HYG      | 58.9†       | 69       | 65     | N/A     | 67     | NEUTRAL      | ·       | —              |
| —              | XLK      | 58.1†       | 67       | 70     | N/A     | 62     | NEUTRAL      | ·       | —              |
| —              | IWM      | 55.9†       | 62       | 57     | N/A     | 61     | NEUTRAL      | ·       | —              |
| —              | LQD      | 53.0†       | 56       | 43     | N/A     | 65     | NEUTRAL      | ·       | —              |
| —              | CPER     | 51.5†       | 53       | 58     | N/A     | 46     | NEUTRAL      | ·       | —              |
| —              | AAPX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ANT      | N/A         | N/A      | N/A    | 22      | N/A    | INSUFFICIENT | ·       | ±8%            |
| —              | NVDU     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | NVDX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | TSLL     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^GSPC    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^SKEW    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VIX     | N/A         | N/A      | N/A    | 3       | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VIX3M   | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VVIX    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |

_† no flow reading; flow counted as neutral in the composite, so the name is not ranked (—) and never a rank mover._

_Exp. 5d move: the typical size of a 5-session move priced by the options (0.8 × ATM IV × √(5/252)); size, not direction._

_Expected-move check (2026-12-18): actual 5-session moves averaged 0.89 of the one-sd implied move over the last 60 resolved sessions (fair 0.80; warn outside 0.65–0.95)._

## Sector Rotation / Relative Strength (top 15)

| Ticker   |   RS Rating |   Rel Str 63d | RS New-High   | Dual-Mom   |
|:---------|------------:|--------------:|:--------------|:-----------|
| CRWD     |          99 |           2   | No            | above cash |
| NET      |          97 |          16.3 | No            | above cash |
| AMZN     |          96 |          13.7 | No            | above cash |
| AAPL     |          94 |           5.7 | No            | above cash |
| XLV      |          93 |          11   | No            | above cash |
| AVGO     |          91 |          16.8 | No            | above cash |
| XLE      |          90 |           3.4 | No            | above cash |
| MRVL     |          88 |         -32.9 | No            | above cash |
| XLP      |          86 |          12.3 | No            | above cash |
| XLRE     |          85 |          11.8 | No            | above cash |
| XLF      |          83 |           6.2 | No            | below cash |
| XLC      |          82 |           8   | No            | below cash |
| XLY      |          80 |          11.3 | No            | below cash |
| XLU      |          78 |          14   | No            | above cash |
| SPY      |          77 |           0   | Yes           | above cash |

## Option Skew — Extremes (top/bottom 8)

_Board-wide: protection demand falling across the board (typical name z -1.0 vs its own norm; of the 31 names with a fit tonight and 10+ prior sessions; 3 fitted with shorter history left out: 0 at z +1 or more, 16 at −1 or less). Hedging arrows are measured net of this move._

| Ticker   | Group    | Tilt             | Skew25 (vol pts)   | 90-110   | ATM IV %   | Skew/IV   | 1d Skew25   | 1d Skew/IV   | Hedging                       | z    | Flow        | Positioning   |
|:---------|:---------|:-----------------|:-------------------|:---------|:-----------|:----------|:------------|:-------------|:------------------------------|:-----|:------------|:--------------|
| SPY      | top 8    | put-skewed       | 4.2                | 9.8      | 12.2       | 0.35      | -0.7        | -0.02        | steady → ~ (vol-level effect) | +0.5 | Neutral +4  |               |
| QQQ      | top 8    | put-skewed       | 5.1                | 11.1     | 17.7       | 0.29      | -0.9        | -0.01        | steady → ~ (vol-level effect) | +1.0 | Neutral -2  |               |
| AAPL     | top 8    | put-skewed       | 3.0                | 8.3      | 20.1       | 0.15      | -0.6        | -0.02        | steady →                      | -0.4 | Neutral +18 |               |
| IBIT     | top 8    | put-skewed       | 7.4                | 7.1      | 59.2       | 0.13      | -0.5        | 0.00         | steady → ~ (vol-level effect) | -0.5 | Neutral +15 |               |
| AMZN     | top 8    | put-skewed       | 3.3                | 6.8      | 27.0       | 0.12      | -0.7        | -0.02        | steady →                      | +0.4 | Bull +22    |               |
| UNH      | top 8    | put-skewed       | 4.1                | N/A      | 34.1       | 0.12      | +2.2        | +0.07        | hedging building ↑            | +1.5 | Bear -30    | defensive     |
| AVGO     | top 8    | put-skewed       | 4.0                | 5.0      | 38.7       | 0.10      | +0.4        | +0.02        | steady →                      | +0.6 | Neutral -3  |               |
| TSLA     | top 8    | put-skewed       | 3.6                | 4.8      | 36.6       | 0.10      | +0.3        | +0.02        | steady →                      | +0.3 | Neutral -2  |               |
| TLT      | bottom 8 | call-skewed      | -0.2               | N/A      | 10.4       | -0.02     | +0.2        | +0.02        | hedging building ↑            | +1.9 | Bear -38    | defensive     |
| BABA     | bottom 8 | call-skewed      | -0.4               | 0.1      | 41.6       | -0.01     | -0.7        | -0.02        | steady →                      | -0.4 | Neutral -1  |               |
| RKLB     | bottom 8 | least put-skewed | 0.1                | N/A      | 61.2       | 0.00      | -5.2        | -0.08        | hedging easing ↓              | -1.1 | Neutral -8  |               |
| SLV      | bottom 8 | least put-skewed | 0.1                | 1.0      | 44.1       | 0.00      | -1.2        | -0.03        | steady →                      | -0.4 | Neutral -3  |               |
| IREN     | bottom 8 | least put-skewed | 0.5                | -3.6     | 101.7      | 0.00      | -4.1        | -0.04        | steady →                      | -0.6 | Neutral +14 |               |
| RIOT     | bottom 8 | least put-skewed | 0.8                | 2.0      | 68.9       | 0.01      | -4.0        | -0.05        | steady →                      | +0.8 | Neutral -9  |               |
| SNDK     | bottom 8 | put-skewed       | 1.7                | 2.6      | 77.8       | 0.02      | -1.8        | -0.02        | steady →                      | -0.3 | Neutral +4  |               |
| ARM      | bottom 8 | put-skewed       | 1.7                | 2.3      | 61.8       | 0.03      | -1.8        | -0.02        | steady →                      | -0.6 | Bear -27    |               |

_34 of 56 tickers had a fittable smile. Skew25 = how much more an out-of-the-money put costs than the matching out-of-the-money call, in vol points, at a constant 30-day tenor, re-derived from bid/ask mids (Yahoo's own IV field is not used). Positive = puts richer, the normal state — so read the *ranking*, not the level. Tilt is by sign: call-skewed = Skew/IV below 0; least put-skewed = 0 to 0.02; put-skewed above. Hedging = tonight's Skew/IV against the name's own previous 20 sessions (z = standard deviations from that average), net of the typical name's move tonight (the Board-wide line above): building when z is at least +1, easing at −1 or below, else steady; n/a until 10 prior sessions exist. It describes protection demand, not a price forecast. 1d = change since the name's previous session. A Hedging arrow marked ~ (vol-level effect) means Skew/IV and Skew25 moved in opposite directions: the ratio moved because ATM IV moved, not because put premium did._

## Mega-Cap Tech Skew

| Ticker   | Skew25 (vol pts)   | 90-110   | ATM IV %   | Skew/IV   | Rank     | Read           | Hedging   | z    | Flow        | Positioning   |
|:---------|:-------------------|:---------|:-----------|:----------|:---------|:---------------|:----------|:-----|:------------|:--------------|
| NVDA     | 3.8                | 4.5      | 46.6       | 0.08      | 10 of 34 | put-skewed     | steady →  | +0.6 | Neutral +5  |               |
| AAPL     | 3.0                | 8.3      | 20.1       | 0.15      | 3 of 34  | steep put skew | steady →  | -0.4 | Neutral +18 |               |
| AMZN     | 3.3                | 6.8      | 27.0       | 0.12      | 5 of 34  | steep put skew | steady →  | +0.4 | Bull +22    |               |
| GOOGL    | 1.5                | 2.9      | 29.9       | 0.05      | 21 of 34 | put-skewed     | steady →  | -0.2 | Neutral -5  |               |
| TSLA     | 3.6                | 4.8      | 36.6       | 0.10      | 8 of 34  | steep put skew | steady →  | +0.3 | Neutral -2  |               |
| AVGO     | 4.0                | 5.0      | 38.7       | 0.10      | 7 of 34  | steep put skew | steady →  | +0.6 | Neutral -3  |               |

_Mega-cap tech: 6 of 6 fitted · median Skew/IV 0.10 vs 0.05 for the other names · richer downside protection than the rest of the board · steepest: AAPL, AMZN, TSLA, AVGO._ _Steep put skew = put-skewed and in the top quarter of the board (rank 9 or better of 34)._

_Flow = premium-weighted flow score: 100 × (bought calls + sold puts − sold calls − bought puts) ÷ total out-of-the-money premium, sides estimated from the last trade against bid/ask (a last trade outside the closing quote is left unsigned); Bull at +20 or more, Bear at −20 or less. Positioning: defensive = hedging building with Bear flow; speculative = hedging easing with Bull flow; blank otherwise. Positioning describes what is being hedged and flowed tonight. It is not a price forecast._

## Stretch & Reversal Watch (experimental)

| Watch                                     | Tonight                                                                                                                                                                                                                                                                                                                                                                                                                                | Flagged   | Backtest (before live)                                       | Live since 2026-11-06                                                             | Vs similar-vol names           |
|:------------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:----------|:-------------------------------------------------------------|:----------------------------------------------------------------------------------|:-------------------------------|
| hedging unwinding                         | none                                                                                                                                                                                                                                                                                                                                                                                                                                   | 0 of 31   | 205 flags · +1.7% vs avg name · 60% beat it                  | 26 flags, 11 distinct · +2.4% vs avg name · 64% beat it                           | +1.3% before live · -1.3% live |
| stretched up (weak, live record reversed) | SMCI (+19%, z 1.5, sector-rel +14%, turnover 0.8×, not crowded, fade not yet active), CRWV (+18%, z 0.9, turnover 1.4×, not crowded, fade not yet active), NVDA (+14%, z 0.8, sector-rel +10%, turnover 2.1×, not crowded, news-driven, fade not yet active), MSTR (+14%, z 1.0, sector-rel +7%, turnover 1.2×, not crowded, fade not yet active), COIN (+14%, z 1.2, sector-rel +7%, turnover 2.2×, not crowded, fade not yet active) | 24 of 41  | 660 flags · -1.5% vs avg name · 41% beat it                  | 171 flags, 61 distinct · -0.6% vs avg name · 46% beat it                          | -0.7% before live · +0.0% live |
| washed out                                | none                                                                                                                                                                                                                                                                                                                                                                                                                                   | 0 of 31   | 118 flags · -0.1% vs avg name · 57% beat it (no edge so far) | 61 flags, 34 distinct · +3.1% vs avg name · 53% beat it                           | +0.2% before live · +2.4% live |
| puts closing                              | CIFR (100% puts), ARM (100% puts), QBTS (100% puts), IBIT (99% puts), MRVL (99% puts)                                                                                                                                                                                                                                                                                                                                                  | 9 of 45   | 858 flags · +0.7% vs avg name · 56% beat it (to 2026-11-16)  | 110 flags, 38 distinct · +1.2% vs avg name · 61% beat it (counts from 2026-11-16) | +0.4% before live · -0.7% live |

_Records as of 2026-12-16 (the latest flag night whose 5-session outcome is known; a flag resolves 5 clean sessions later, bad snapshots skipped). Backtest records are frozen (records/prelive_frozen.json). Live: a name flagged again within 5 sessions counts once (distinct); the stats are over the distinct flags. Vs similar-vol names: the same distinct flags against the average of names within 20 percentile points of the same 20-session volatility; the weak tag is judged on these._

_Stretched up by regime (every flag since the history began, distinct, vs avg name over 5 sessions): risk-off -2.4% (n 79) · neutral -2.5% (n 116) · risk-on -0.3% (n 52); elevated+ vol -2.5% (n 202) · normal vol +0.2% (n 45)._

_Experimental, not proven. Hedging unwinding = tonight's Skew/IV at z -1.5 or lower against the name's own norm, net of the board (as the Hedging column): protection being sold off. Stretched up = price up 5% or more over the last 5 sessions; z = that move over its 20-session realised vol, sector-rel = against its sector ETF, turnover = 5-session options premium over its 60-session average, crowded = at least 2 of: least put-skewed, hedging easing (z −1 or lower), Bull flow; fade active = the first down night with a 10+ rank drop while z is 1.5 or more. Washed out = down 5% or more with hedging at z +2 or more on its own norm. Puts closing = the fifth of names where puts made up most of the out-of-the-money positions closed in the previous session (volume matched against the drop in open interest): protection taken off. The record columns score each past flag 5 sessions later against the average name that night (prices from the option chains' implied forwards). The backtest is in-sample: the thresholds were picked on that same history, so it flatters the flags; the live column counts only flags raised since this block was added and is the one that matters. If the live record does not hold up, the block goes. Not a price forecast._

## Research detectors (not promoted)

- BOUNCE SETUP: unwind after stress (fired 12-17; stress peak 12-10)
- Call-skewed breadth 3% of 31 names (60-session pct 31%), speculative 0% · BABA call-skewed 1 night (INVERTED); GLD (INFORMED-LIKE); INTC (INFORMED-LIKE); QQQ (INFORMED-LIKE); SPY (INFORMED-LIKE); TLT (INFORMED-LIKE) · entering inverted: BABA · leaving inverted: COIN
- TOP SETUP: complacent 4 nights (deep_contango, board_easy, gex_pinned) — watching for first turn

_Research only: these detectors are scored in reports/research/summary.md and reach the email only once their record passes the promotion rule (n ≥ 30 distinct events, CI clear of 0, same sign as before live). Setup readings are early by design; the trigger is the timing signal. Describes positioning, not a price forecast._

## Rank v2 (shadow, unproven)

_Shadow rank under test (docs/ranking-v2.md): trend with the volatility tilt removed, smoothed over ~3 sessions; flow has no weight (Flow% shown only). Stocks and ETFs are ranked separately. It replaces nothing until it passes the promotion rule fixed in advance. Describes positioning; not a price forecast._

**Single stocks**

| v2 (of 36)   | Ticker   | Strength rank   | Trend%   | Vol 20d   | Flow% (not used)   |
|:-------------|:---------|:----------------|:---------|:----------|:-------------------|
| 1            | NET      | 16              | 100      | 5.8%      | 21                 |
| 2            | SNDK     | 6               | 59       | 6.8%      | 75                 |
| 3            | MRVL     | 4               | 70       | 6.1%      | 68                 |
| 4            | RIOT     | 11              | 50       | 6.6%      | 75                 |
| 5            | AVGO     | 1               | 89       | 5.0%      | 80                 |
| 6            | CRWD     | 10              | 92       | 4.2%      | 38                 |
| 7            | TSLA     | 8               | 64       | 5.5%      | 67                 |
| 8            | ARM      | 28              | 48       | 6.5%      | 51                 |
| 9            | AMZN     | 2               | 91       | 2.5%      | 61                 |
| 10           | AAPL     | 7               | 94       | 1.6%      | 42                 |
| 11           | UNH      | 13              | 73       | 2.0%      | 47                 |
| 12           | TSM      | 5               | 61       | 4.4%      | 76                 |
| 13           | IONQ     | 46              | 31       | 8.4%      | 14                 |
| 14           | QCOM     | 14              | 52       | 4.6%      | 67                 |
| 15           | RKLB     | 36              | 34       | 6.0%      | 43                 |
| 16           | RGTI     | 33              | 23       | 9.4%      | 62                 |
| 17           | NVDA     | 34              | 33       | 7.7%      | 50                 |
| 18           | WULF     | 17              | 25       | 9.0%      | 86                 |
| 19           | SMCI     | 25              | 44       | 5.4%      | 61                 |
| 20           | INTC     | 21              | 39       | 5.0%      | 68                 |
| 21           | CRWV     | 45              | 28       | 8.8%      | 21                 |
| 22           | QBTS     | 22              | 16       | 9.0%      | 88                 |
| 23           | GOOGL    | 18              | 45       | 2.8%      | 66                 |
| 24           | MARA     | 23              | 12       | 9.1%      | 90                 |
| 25           | CIFR     | 43              | 9        | 9.1%      | 43                 |
| 26           | GOOG     | 39              | 41       | 2.7%      | 24                 |
| 27           | MSTR     | 38              | 20       | 6.5%      | 46                 |
| 28           | EOSE     | 24              | 3        | 9.7%      | 98                 |
| 29           | IREN     | 44              | 6        | 9.0%      | 42                 |
| 30           | NFLX     | 31              | 42       | 2.2%      | 49                 |
| 31           | CLSK     | 49              | 8        | 8.7%      | 22                 |
| 32           | BABA     | 40              | 38       | 2.1%      | 26                 |
| 33           | COIN     | 41              | 22       | 5.3%      | 38                 |
| 34           | OKLO     | 47              | 11       | 6.0%      | 24                 |
| 35           | HIMS     | 48              | 14       | 3.8%      | 16                 |
| 36           | SMR      | 29              | 2        | 6.2%      | 90                 |

**ETFs (ranked among ETFs only)**

| v2 (of 9)   | Ticker   | Strength rank   | Trend%   | Vol 20d   | Flow% (not used)   |
|:------------|:---------|:----------------|:---------|:----------|:-------------------|
| 1           | SPY      | 20              | 86       | 1.8%      | 26                 |
| 2           | SMH      | 37              | 58       | 4.3%      | 14                 |
| 3           | QQQ      | 30              | 66       | 2.4%      | 30                 |
| 4           | XLF      | 35              | 81       | 1.0%      | 2                  |
| 5           | ETHA     | 26              | 36       | 4.3%      | 65                 |
| 6           | IBIT     | 42              | 30       | 4.5%      | 28                 |
| 7           | TLT      | 32              | 55       | 0.8%      | 35                 |
| 8           | GLD      | 19              | 47       | 1.7%      | 64                 |
| 9           | SLV      | 27              | 27       | 3.4%      | 71                 |


---

# Flow Detail

## T4 — OTM Flow Summary (ranked by OTM Call/Put premium ratio)

|   Rank | Ticker   |   Premium Ratio |   Premium Ratio All |   Total Call Premium |   Total Put Premium |   Net Signed Premium |   Close Price | 1-Day Return   | 1-Week Return   | % Close to MA20   | % Close to MA50   | % Close to High   | % Close to Low   |   52 Week High |   52 Week Low |   MA20 | MA50   |
|-------:|:---------|----------------:|--------------------:|---------------------:|--------------------:|---------------------:|--------------:|:---------------|:----------------|:------------------|:------------------|:------------------|:-----------------|---------------:|--------------:|-------:|:-------|
|      1 | MARA     |           20.14 |               35.64 |            1,011,262 |              50,213 |              773,400 |          4.77 | 4.38%          | 2.80%           | -6.93%            | -23.78%           | -70.97%           | 18.07%           |          16.43 |          4.04 |   5.12 | 6.26   |
|      2 | RIOT     |           19.08 |                4.79 |            2,814,825 |             147,491 |             -278,357 |         17.81 | 1.48%          | 8.14%           | -0.34%            | 8.83%             | -41.26%           | 54.87%           |          30.32 |         11.5  |  17.87 | 16.37  |
|      3 | SNDK     |            6    |                0.04 |           23,958,564 |           3,991,667 |            1,180,170 |         87.32 | -4.94%         | 2.02%           | -2.31%            | -25.44%           | -70.33%           | 196.94%          |         294.3  |         29.41 |  89.38 | 117.10 |
|      4 | TSM      |            5.41 |                0.14 |           34,685,457 |           6,414,472 |          -16,900,316 |        349.85 | -2.29%         | 5.70%           | 0.49%             | -7.84%            | -28.23%           | 18.10%           |         487.47 |        296.23 | 348.14 | 379.60 |
|      5 | AVGO     |            4.85 |                0.46 |           27,775,216 |           5,731,829 |             -991,241 |        399.65 | -0.04%         | 13.93%          | 16.99%            | 18.79%            | -19.26%           | 43.76%           |         495    |        278    | 341.62 | 336.44 |
|      6 | QCOM     |            4.8  |                0.15 |            2,028,873 |             422,732 |             -506,174 |        164.19 | -0.58%         | 5.49%           | 1.01%             | -2.14%            | -36.83%           | 34.59%           |         259.92 |        121.99 | 162.54 | 167.78 |
|      7 | SLV      |            4.77 |                0.01 |            3,525,454 |             739,614 |             -139,157 |         37.86 | -0.11%         | -3.71%          | -3.60%            | -13.50%           | -65.53%           | 9.80%            |         109.83 |         34.48 |  39.28 | 43.77  |
|      8 | INTC     |            4.57 |                0.04 |           15,090,869 |           3,303,811 |            1,805,305 |         58    | -2.03%         | 6.13%           | 1.90%             | -12.95%           | -59.26%           | 65.95%           |         142.35 |         34.95 |  56.92 | 66.63  |
|      9 | MRVL     |            4.02 |                0.04 |           13,577,449 |           3,373,942 |              865,855 |        164.58 | -5.90%         | 10.56%          | 7.66%             | -6.28%            | -50.11%           | 132.82%          |         329.88 |         70.69 | 152.88 | 175.61 |
|     10 | SPCX     |            3.91 |                0.64 |           47,165,532 |          12,073,662 |           -2,967,683 |        154.91 | 2.07%          | 7.01%           | 10.07%            | 9.37%             | -31.35%           | 47.77%           |         225.64 |        104.83 | 140.73 | 141.64 |
|     11 | GOOGL    |            3.89 |                0.03 |           14,456,038 |           3,713,643 |             -851,320 |        289.42 | -0.26%         | 7.65%           | 2.93%             | -1.89%            | -29.17%           | 11.75%           |         408.61 |        259    | 281.19 | 295.00 |
|     12 | GLD      |            3.02 |                0.01 |           12,327,422 |           4,079,249 |           -1,043,617 |        331.31 | 0.01%          | -2.78%          | -1.74%            | -6.30%            | -35.00%           | 5.53%            |         509.7  |        313.96 | 337.16 | 353.58 |
|     13 | TSLA     |            2.89 |                5.51 |           65,191,399 |          22,534,770 |           -1,615,656 |        394.02 | 0.63%          | 12.84%          | 2.49%             | 3.12%             | -19.74%           | 32.50%           |         490.9  |        297.38 | 384.46 | 382.10 |
|     14 | SMCI     |            2.88 |                1.62 |            3,400,080 |           1,180,110 |            1,043,829 |         27.4  | 3.59%          | 26.97%          | 14.39%            | -1.43%            | -46.69%           | 40.66%           |          51.4  |         19.48 |  23.95 | 27.80  |
|     15 | AMZN     |            2.61 |                1.92 |           24,057,695 |           9,206,985 |            7,300,693 |        273.24 | 1.34%          | 8.26%           | 6.25%             | 6.31%             | -4.86%            | 39.41%           |         287.2  |        196    | 257.17 | 257.01 |
|     16 | UNH      |            2.59 |                2.35 |            6,785,314 |           2,615,232 |           -2,804,286 |        346.31 | -0.69%         | 1.35%           | -1.13%            | -8.38%            | -24.98%           | 35.29%           |         461.62 |        255.97 | 350.26 | 377.99 |
|     17 | ARM      |            2.3  |                0.01 |            2,957,178 |           1,284,302 |           -1,153,335 |        187.6  | -4.87%         | 19.53%          | 10.69%            | -1.40%            | -58.56%           | 87.56%           |         452.7  |        100.02 | 169.48 | 190.27 |
|     18 | NFLX     |            2.22 |                0.05 |            7,028,442 |           3,167,049 |              -54,092 |         64.75 | 2.66%          | 4.62%           | 7.25%             | 3.37%             | -40.57%           | 14.48%           |         108.95 |         56.56 |  60.37 | 62.64  |
|     19 | CRWD     |            2.21 |                4.19 |            7,144,105 |           3,225,427 |              172,972 |        257.07 | 0.37%          | 11.09%          | 7.06%             | 7.59%             | -10.43%           | 200.04%          |         286.99 |         85.68 | 240.12 | 238.93 |
|     20 | NVDA     |            2.14 |                0.2  |           80,565,911 |          37,694,399 |            5,949,437 |        140.81 | -0.45%         | 10.41%          | 1.32%             | -17.50%           | -42.14%           | 19.08%           |         243.37 |        118.25 | 138.98 | 170.67 |
|     20 | IREN     |            2.14 |                0.13 |            2,562,597 |           1,198,110 |              518,073 |         12.65 | -6.30%         | 4.89%           | -7.33%            | -33.84%           | -82.11%           | 14.27%           |          70.71 |         11.07 |  13.65 | 19.12  |
|     22 | MSTR     |            2.13 |                0.11 |           16,312,290 |           7,675,406 |             -426,638 |         61.41 | 5.92%          | 2.08%           | -9.31%            | -40.50%           | -68.83%           | 18.90%           |         197    |         51.65 |  67.71 | 103.21 |
|     23 | TLT      |            1.92 |                0.01 |            2,003,985 |           1,043,163 |           -1,160,333 |         79.89 | -0.11%         | -2.31%          | -1.31%            | -1.15%            | -12.07%           | 4.53%            |          90.86 |         76.43 |  80.95 | 80.82  |
|     24 | COIN     |            1.77 |                0.05 |            5,842,432 |           3,291,908 |              107,136 |         98.23 | 1.45%          | 0.72%           | -0.74%            | -22.80%           | -62.66%           | 15.97%           |         263.07 |         84.7  |  98.97 | 127.24 |
|     25 | AAPL     |            1.75 |                1.03 |           13,641,885 |           7,793,070 |            3,922,153 |        342.43 | 0.12%          | 1.12%           | -0.61%            | -0.93%            | -5.10%            | 40.67%           |         360.83 |        243.42 | 344.54 | 345.63 |
|     26 | IBIT     |            1.58 |                0.03 |            5,996,332 |           3,784,781 |            1,491,432 |         26.67 | 5.54%          | 1.48%           | -7.31%            | -28.14%           | -52.03%           | 11.03%           |          55.6  |         24.02 |  28.77 | 37.12  |
|     27 | NET      |            1.54 |                2.92 |            3,566,244 |           2,317,206 |               75,399 |        395.37 | -0.66%         | 27.77%          | 14.84%            | 24.55%            | -0.66%            | 148.93%          |         398    |        158.83 | 344.27 | 317.43 |
|     28 | BABA     |            1.5  |                0.01 |            1,430,499 |             951,173 |              -18,148 |         85.12 | 0.47%          | -2.41%          | -1.02%            | -9.82%            | -53.00%           | 5.14%            |         181.1  |         80.96 |  86    | 94.39  |
|     29 | GOOG     |            1.43 |                0.02 |            5,563,654 |           3,877,231 |             -201,823 |        285.5  | -0.13%         | 7.82%           | 2.86%             | -2.20%            | -29.41%           | 11.60%           |         404.47 |        255.82 | 277.57 | 291.93 |
|     30 | QQQ      |            1.06 |                1.71 |           94,288,679 |          89,345,285 |           -3,339,062 |        677.26 | -0.11%         | 5.73%           | 3.69%             | 0.29%             | -11.22%           | 21.90%           |         762.86 |        555.6  | 653.13 | 675.29 |
|     31 | ANT      |            0.91 |                3.24 |           75,809,753 |          83,521,155 |          -11,327,345 |        152.91 | 2.97%          | 25.71%          | 27.47%            | N/A               | -1.97%            | 107.05%          |         155.99 |         73.85 | 119.96 | N/A    |
|     32 | SPY      |            0.87 |                5.54 |           95,121,508 |         109,696,399 |            8,260,981 |        734.44 | 0.40%          | 4.13%           | 1.90%             | -0.78%            | -6.04%            | 16.71%           |         781.62 |        629.28 | 720.78 | 740.18 |
|     33 | CRWV     |            0.66 |                0.03 |            5,124,092 |           7,752,436 |              881,817 |         55.74 | 1.60%          | 36.79%          | 17.30%            | 6.98%             | -59.68%           | 49.04%           |         138.25 |         37.4  |  47.52 | 52.10  |
|     34 | SMH      |            0.43 |                0.01 |            7,640,653 |          17,725,354 |           -4,629,519 |        451.68 | -3.06%         | 5.77%           | 2.58%             | -6.33%            | -32.77%           | 25.52%           |         671.83 |        359.86 | 440.34 | 482.21 |
|     35 | ^VIX     |            0    |                2.93 |           40,742,514 |              31,237 |                    0 |         15.68 | -7.76%         | -32.56%         | -28.43%           | -26.68%           | -60.83%           | 17.19%           |          40.03 |         13.38 |  21.91 | 21.39  |

## T2 — Premium Ratio Leaderboard (all strikes, call subtotal ≥ $1,000,000)

|   Rank | Ticker   |   Premium Ratio |   Call Volume |   Call Premium |   Put Volume |   Put Premium |
|-------:|:---------|----------------:|--------------:|---------------:|-------------:|--------------:|
|      1 | MARA     |           35.64 |        88,024 |      2,421,698 |        2,191 |        67,956 |
|      2 | SPY      |            5.54 |     2,512,056 |    988,132,986 |       38,061 |   178,378,013 |
|      3 | TSLA     |            5.51 |       316,964 |    116,584,964 |       40,165 |    21,162,092 |
|      4 | RIOT     |            4.79 |        10,639 |      1,474,876 |        1,159 |       308,055 |
|      5 | CRWD     |            4.19 |         6,740 |      3,962,979 |          899 |       946,801 |
|      6 | ANT      |            3.24 |       126,960 |     92,435,573 |       96,590 |    28,541,833 |
|      7 | ^VIX     |            2.93 |       227,290 |     25,351,996 |       32,553 |     8,651,908 |
|      8 | NET      |            2.92 |         1,537 |      2,813,198 |        1,123 |       962,387 |
|      9 | UNH      |            2.35 |         4,596 |      5,118,847 |        2,162 |     2,177,664 |
|     10 | AMZN     |            1.92 |        87,480 |     24,957,527 |        6,077 |    12,992,365 |
|     11 | QQQ      |            1.71 |     1,561,482 |    651,144,556 |       71,915 |   379,841,314 |
|     12 | SMCI     |            1.62 |        45,431 |      4,092,703 |        1,286 |     2,531,492 |
|     13 | AAPL     |            1.03 |        32,421 |     11,110,166 |        1,930 |    10,750,090 |
|     14 | SPCX     |            0.64 |        25,528 |     22,739,392 |      141,074 |    35,752,383 |
|     15 | AVGO     |            0.46 |        21,348 |     20,351,766 |        4,289 |    44,721,675 |
|     16 | NVDA     |            0.2  |       632,358 |    251,981,835 |      197,924 | 1,286,978,060 |
|     17 | QCOM     |            0.15 |         9,775 |      1,459,264 |        1,675 |     9,578,380 |
|     18 | TSM      |            0.14 |        33,735 |     28,409,509 |       18,187 |   196,732,163 |
|     19 | IREN     |            0.13 |        25,375 |      1,460,488 |        4,705 |    10,918,260 |
|     20 | MSTR     |            0.11 |        58,066 |     15,073,879 |       15,195 |   134,332,997 |
|     21 | RKLB     |            0.06 |         2,950 |      3,473,326 |        9,209 |    60,433,860 |
|     22 | NFLX     |            0.05 |        63,338 |      4,369,659 |       25,076 |    89,298,022 |
|     22 | COIN     |            0.05 |        29,805 |     10,587,921 |       19,211 |   205,796,398 |
|     24 | SNDK     |            0.04 |        30,949 |     16,587,980 |       49,598 |   472,228,560 |
|     24 | INTC     |            0.04 |        49,175 |     11,944,546 |       81,227 |   331,614,770 |
|     24 | MRVL     |            0.04 |        17,155 |      8,347,974 |       20,356 |   193,454,434 |
|     27 | GOOGL    |            0.03 |        17,744 |     10,244,968 |       55,442 |   389,911,190 |
|     27 | CRWV     |            0.03 |        18,253 |      3,822,692 |       28,114 |   140,345,226 |
|     27 | IBIT     |            0.03 |        72,928 |      2,731,727 |       50,286 |    82,894,140 |
|     30 | GOOG     |            0.02 |         7,504 |      4,146,330 |       21,053 |   256,547,477 |
|     31 | ARM      |            0.01 |         4,407 |      2,795,355 |       32,434 |   526,021,980 |
|     31 | GLD      |            0.01 |        23,305 |      5,880,332 |       64,018 |   480,331,492 |
|     31 | BABA     |            0.01 |        10,278 |      1,255,322 |       58,351 |   203,742,480 |
|     31 | SLV      |            0.01 |        30,304 |      2,663,973 |       59,763 |   180,770,605 |
|     31 | SMH      |            0.01 |        10,825 |     10,779,740 |       62,646 |   839,050,174 |
|     31 | TLT      |            0.01 |        11,966 |      1,171,518 |      113,096 |    95,850,412 |

## T1 — Top 4 Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL270219C00330000  |         1,528 |      3,463,976 | AAPL261224P00405000  |          530 |     3,331,050 |
| AAPL     | AAPL270115C00325000  |         1,558 |      3,133,138 | AAPL261224P00400000  |          488 |     2,825,032 |
| AAPL     | AAPL261224C00342500  |        20,921 |      2,510,520 | AAPL261224P00395000  |          478 |     2,514,280 |
| AAPL     | AAPL261223C00340000  |         8,414 |      2,002,532 | AAPL261224P00390000  |          434 |     2,079,728 |
| AMZN     | AMZN270115C00240000  |         2,457 |      8,501,220 | AMZN270115P00325000  |        1,113 |     5,848,815 |
| AMZN     | AMZN270115C00275000  |        11,110 |      7,665,900 | AMZN270115P00310000  |          989 |     3,713,695 |
| AMZN     | AMZN261223C00270000  |        14,887 |      4,540,535 | AMZN270115P00270000  |        3,246 |     1,791,792 |
| AMZN     | AMZN261223C00272500  |        59,026 |      4,249,872 | AMZN270115P00295000  |          729 |     1,638,063 |
| ANT      | ANT261224C00150000   |        68,607 |     28,814,940 | ANT270115P00150000   |        9,738 |     9,260,838 |
| ANT      | ANT270115C00150000   |        19,336 |     24,363,360 | ANT261224P00150000   |       66,392 |     8,630,960 |
| ANT      | ANT261224C00145000   |        24,486 |     20,323,380 | ANT261231P00150000   |       12,823 |     6,411,500 |
| ANT      | ANT261224C00140000   |        14,531 |     18,933,893 | ANT270115P00140000   |        7,637 |     4,238,535 |
| ARM      | ARM261231C00187500   |         2,020 |      1,121,100 | ARM270115P00360000   |       16,440 |   281,978,880 |
| ARM      | ARM261231C00192500   |         1,975 |        760,375 | ARM270115P00420000   |        6,640 |   155,276,400 |
| ARM      | ARM270219C00200000   |           372 |        569,160 | ARM270115P00280000   |        8,895 |    83,568,525 |
| ARM      | ARM261224C00100000   |            40 |        344,720 | ARM270115P00300000   |          459 |     5,198,175 |
| AVGO     | AVGO270115C00370000  |         1,600 |      5,736,000 | AVGO270115P00500000  |        2,194 |    22,104,550 |
| AVGO     | AVGO261223C00395000  |        11,955 |      5,379,750 | AVGO270115P00540000  |          694 |     9,768,050 |
| AVGO     | AVGO261223C00390000  |         4,934 |      4,633,026 | AVGO270115P00510000  |          701 |     7,763,575 |
| AVGO     | AVGO270115C00400000  |         2,859 |      4,602,990 | AVGO270115P00470000  |          700 |     5,085,500 |
| BABA     | BABA261231C00086000  |         2,936 |        369,936 | BABA270115P00120000  |       22,701 |    80,021,025 |
| BABA     | BABA261231C00085000  |         1,847 |        313,990 | BABA270115P00130000  |       13,425 |    61,687,875 |
| BABA     | BABA270115C00090000  |         1,871 |        306,844 | BABA270115P00115000  |       12,880 |    38,446,800 |
| BABA     | BABA261224C00085000  |         3,624 |        264,552 | BABA270115P00110000  |        9,345 |    23,586,780 |
| CIFR     | CIFR270115C00006000  |         1,812 |        212,004 | CIFR270115P00022000  |          544 |       824,704 |
| CIFR     | CIFR270115C00007000  |         1,307 |         88,876 | CIFR270115P00023000  |          426 |       689,694 |
| COIN     | COIN261231C00098000  |         8,786 |      3,171,746 | COIN270115P00250000  |        7,574 |   116,866,820 |
| COIN     | COIN261231C00096500  |         6,073 |      2,672,120 | COIN270115P00160000  |        7,661 |    48,111,080 |
| COIN     | COIN261224C00095000  |         7,453 |      2,608,550 | COIN270115P00210000  |        2,230 |    24,819,900 |
| COIN     | COIN261231C00100000  |         7,493 |      2,135,505 | COIN270115P00190000  |        1,746 |    15,998,598 |
| CRWD     | CRWD270219C00260000  |           764 |      1,612,040 | CRWD270219P00250000  |          162 |       292,572 |
| CRWD     | CRWD261231C00260000  |         1,707 |        959,334 | CRWD261231P00257500  |          317 |       239,335 |
| CRWD     | CRWD270115C00250000  |           511 |        857,969 | CRWD270115P00245000  |          253 |       209,484 |
| CRWD     | CRWD261224C00260000  |         3,758 |        533,636 | CRWD270115P00255000  |          167 |       205,410 |
| CRWV     | CRWV261224C00055000  |         7,699 |      1,085,559 | CRWV270115P00100000  |       14,911 |    64,654,096 |
| CRWV     | CRWV270115C00060000  |         3,769 |      1,081,703 | CRWV270115P00120000  |        5,815 |    36,832,210 |
| CRWV     | CRWV261224C00054000  |         4,040 |        848,400 | CRWV270115P00110000  |        6,202 |    33,118,680 |
| CRWV     | CRWV261224C00053000  |         2,745 |        807,030 | CRWV270115P00105000  |        1,186 |     5,740,240 |
| GLD      | GLD261223C00329000   |         8,549 |      2,120,152 | GLD270115P00425000   |       22,291 |   212,433,230 |
| GLD      | GLD261223C00330000   |         9,505 |      1,473,275 | GLD270115P00400000   |       17,983 |   125,053,782 |
| GLD      | GLD261231C00330000   |         2,186 |      1,180,440 | GLD261231P00400000   |       13,012 |    90,043,040 |
| GLD      | GLD261223C00328000   |         3,065 |      1,106,465 | GLD270115P00380000   |       10,732 |    52,801,440 |
| GOOG     | GOOG261224C00285000  |         6,275 |      1,223,625 | GOOG270115P00480000  |        9,640 |   186,784,640 |
| GOOG     | GOOG270219C00270000  |           417 |      1,119,645 | GOOG270115P00335000  |        5,483 |    27,628,837 |
| GOOG     | GOOG270115C00130000  |            60 |        934,500 | GOOG270115P00360000  |        2,890 |    21,386,000 |
| GOOG     | GOOG270219C00300000  |           752 |        868,560 | GOOG270115P00355000  |        3,040 |    20,748,000 |
| GOOGL    | GOOGL270219C00200000 |           500 |      4,525,000 | GOOGL270115P00360000 |       20,785 |   149,901,420 |
| GOOGL    | GOOGL261224C00280000 |         2,686 |      2,632,280 | GOOGL270115P00370000 |       14,876 |   117,817,920 |
| GOOGL    | GOOGL270115C00300000 |         3,335 |      1,617,475 | GOOGL270115P00350000 |       14,230 |    84,611,580 |
| GOOGL    | GOOGL261224C00290000 |        11,223 |      1,470,213 | GOOGL270115P00355000 |        5,551 |    37,580,270 |
| HIMS     | HIMS261231C00013000  |           691 |         43,533 | HIMS270115P00080000  |       10,028 |    67,087,320 |
| HIMS     | HIMS261224C00013000  |         1,048 |         41,920 | HIMS270115P00105000  |        4,981 |    45,999,535 |
| HIMS     | HIMS270219C00014000  |           312 |         39,624 | HIMS270115P00040000  |       12,593 |    34,441,855 |
| HIMS     | HIMS261224C00003000  |            27 |         27,783 | HIMS270115P00075000  |        2,018 |    12,390,520 |
| IBIT     | IBIT261231C00027000  |        13,461 |        942,270 | IBIT270115P00041000  |       23,146 |    33,214,510 |
| IBIT     | IBIT270219C00033000  |        11,482 |        746,330 | IBIT270115P00045000  |       12,637 |    23,125,710 |
| IBIT     | IBIT261224C00026000  |         8,222 |        526,208 | IBIT270115P00046000  |        9,230 |    17,906,200 |
| IBIT     | IBIT261224C00027000  |        39,763 |        516,919 | IBIT270115P00043000  |        5,273 |     8,647,720 |
| INTC     | INTC270219C00065000  |        13,966 |      5,027,760 | INTC270115P00100000  |       23,635 |   102,930,425 |
| INTC     | INTC270115C00060000  |        11,278 |      2,977,392 | INTC270115P00105000  |       19,550 |    92,784,300 |
| INTC     | INTC261224C00056000  |         9,640 |      2,024,400 | INTC270115P00085000  |       25,977 |    71,436,750 |
| INTC     | INTC261224C00057000  |        14,291 |      1,914,994 | INTC270115P00110000  |       12,065 |    64,463,295 |
| IONQ     | IONQ261224C00011000  |           123 |        250,182 | IONQ270115P00040000  |          287 |       264,901 |
| IREN     | IREN261231C00013000  |        10,281 |        514,050 | IREN270115P00037000  |        1,450 |     3,596,000 |
| IREN     | IREN270115C00012000  |         2,370 |        379,200 | IREN270115P00030000  |        1,900 |     3,448,500 |
| IREN     | IREN261224C00012500  |        11,022 |        330,660 | IREN270115P00050000  |          551 |     2,060,740 |
| IREN     | IREN270219C00015000  |         1,702 |        236,578 | IREN270115P00035000  |          804 |     1,813,020 |
| MARA     | MARA261231C00004500  |        40,230 |      1,609,200 | MARA261224P00005000  |        1,406 |        36,556 |
| MARA     | MARA261231C00005000  |        47,794 |        812,498 | MARA261231P00005000  |          785 |        31,400 |
| MRVL     | MRVL270115C00180000  |         6,647 |      2,991,150 | MRVL270115P00280000  |        6,134 |    71,405,894 |
| MRVL     | MRVL261231C00162500  |         3,905 |      2,460,150 | MRVL270115P00260000  |        5,941 |    57,390,060 |
| MRVL     | MRVL261231C00167500  |         4,050 |      1,599,750 | MRVL270115P00250000  |        4,488 |    38,866,080 |
| MRVL     | MRVL261231C00165000  |         2,553 |      1,296,924 | MRVL270115P00230000  |        3,793 |    25,792,400 |
| MSTR     | MSTR261224C00059000  |        22,488 |      5,959,320 | MSTR270115P00150000  |        6,244 |    55,559,112 |
| MSTR     | MSTR261224C00058000  |         9,589 |      3,404,095 | MSTR270115P00140000  |        4,536 |    36,083,880 |
| MSTR     | MSTR261231C00062000  |        11,259 |      2,882,304 | MSTR270115P00170000  |        2,932 |    31,812,200 |
| MSTR     | MSTR261224C00060000  |        14,730 |      2,828,160 | MSTR270115P00135000  |        1,483 |    10,877,805 |
| NET      | NET270115C00400000   |         1,056 |      1,967,328 | NET261231P00390000   |          625 |       525,625 |
| NET      | NET270115C00350000   |           115 |        580,520 | NET270108P00385000   |          224 |       268,800 |
| NET      | NET261231C00400000   |           366 |        265,350 | NET261231P00385000   |          274 |       167,962 |
| NFLX     | NFLX261224C00064000  |        17,385 |      1,512,495 | NFLX270115P00100000  |       11,533 |    42,314,577 |
| NFLX     | NFLX270115C00065000  |         5,987 |      1,221,348 | NFLX270115P00090000  |        9,192 |    23,761,320 |
| NFLX     | NFLX261231C00065000  |         8,775 |        824,850 | NFLX270115P00140000  |        1,620 |    12,093,300 |
| NFLX     | NFLX261224C00065000  |        31,191 |        810,966 | NFLX270115P00105000  |        2,731 |    11,128,825 |
| NVDA     | NVDA261223C00136000  |       187,851 |     89,041,374 | NVDA270115P00200000  |       92,534 |   547,801,280 |
| NVDA     | NVDA261223C00137000  |       192,117 |     69,162,120 | NVDA270115P00215000  |       36,203 |   270,798,440 |
| NVDA     | NVDA261223C00138000  |       176,317 |     48,134,541 | NVDA270115P00210000  |       33,609 |   236,943,450 |
| NVDA     | NVDA261223C00135000  |        76,073 |     45,643,800 | NVDA270115P00205000  |       35,578 |   231,434,890 |
| NVDU     | NVDU270115C00045000  |            14 |          5,600 | NVDU270115P00111560  |           50 |       346,250 |
| OKLO     | OKLO261224C00009000  |            81 |         93,798 | OKLO270115P00075000  |          264 |     1,432,200 |
| OKLO     | OKLO261224C00010000  |            81 |         86,265 | OKLO270115P00050000  |          264 |       772,200 |
| QCOM     | QCOM261224C00165000  |         5,123 |        558,407 | QCOM270115P00210000  |        1,067 |     5,196,290 |
| QCOM     | QCOM270219C00210000  |         1,749 |        328,812 | QCOM270115P00240000  |          261 |     2,055,375 |
| QCOM     | QCOM261231C00167500  |         1,373 |        322,655 | QCOM270115P00220000  |          250 |     1,468,750 |
| QCOM     | QCOM261231C00170000  |         1,530 |        249,390 | QCOM270115P00250000  |           97 |       857,965 |
| QQQ      | QQQ261223C00673000   |       404,455 |    192,925,035 | QQQ270115P00730000   |       30,948 |   162,910,272 |
| QQQ      | QQQ261223C00672000   |       322,615 |    190,342,850 | QQQ270115P00725000   |       29,058 |   138,432,312 |
| QQQ      | QQQ261223C00675000   |       500,327 |    141,592,541 | QQQ270115P00740000   |        8,575 |    53,593,750 |
| QQQ      | QQQ261223C00674000   |       334,085 |    126,284,130 | QQQ270115P00750000   |        3,334 |    24,904,980 |
| RGTI     | RGTI270219C00012000  |           607 |         60,700 | RGTI270115P00035000  |        1,130 |     2,693,920 |
| RGTI     | RGTI270115C00015000  |         6,055 |         54,495 | RGTI270115P00037000  |          435 |     1,152,750 |
| RGTI     | RGTI270108C00011000  |           739 |         42,123 | RGTI270115P00027000  |          226 |       374,030 |
| RGTI     | RGTI270115C00012000  |           714 |         30,702 | RGTI270115P00026000  |          180 |       262,800 |
| RIOT     | RIOT270219C00019000  |         5,423 |        889,372 | RIOT261224P00020500  |          558 |       153,450 |
| RIOT     | RIOT270115C00019000  |         4,024 |        333,992 | RIOT261224P00020000  |          390 |        88,140 |
| RIOT     | RIOT270219C00018000  |         1,192 |        251,512 | RIOT261224P00021000  |          211 |        66,465 |
| RKLB     | RKLB270115C00040000  |           904 |      1,572,960 | RKLB270115P00165000  |        4,100 |    44,038,100 |
| RKLB     | RKLB270115C00045000  |           900 |      1,129,500 | RKLB270115P00085000  |        4,280 |    11,949,760 |
| RKLB     | RKLB270115C00055000  |         1,082 |        568,050 | RKLB270115P00130000  |          422 |     3,135,460 |
| RKLB     | RKLB261224C00025000  |            64 |        202,816 | RKLB270115P00090000  |          407 |     1,310,540 |
| SLV      | SLV270219C00040000   |         6,359 |      1,208,210 | SLV270115P00095000   |       13,018 |    75,048,770 |
| SLV      | SLV261223C00037000   |         6,710 |        563,640 | SLV270115P00055000   |       34,957 |    60,126,040 |
| SLV      | SLV261223C00037500   |        16,903 |        557,799 | SLV270115P00070000   |        8,071 |    25,988,620 |
| SLV      | SLV270115C00027000   |           332 |        334,324 | SLV270115P00090000   |        3,717 |    19,607,175 |
| SMCI     | SMCI261224C00026500  |        18,699 |      1,888,599 | SMCI270115P00045000  |          634 |     1,113,304 |
| SMCI     | SMCI261231C00028000  |        16,707 |      1,152,783 | SMCI270115P00052000  |          326 |       806,198 |
| SMCI     | SMCI270115C00030000  |         7,184 |        639,376 | SMCI270115P00050000  |          178 |       399,610 |
| SMCI     | SMCI261224C00026000  |         2,841 |        411,945 | SMCI270115P00042000  |          148 |       212,380 |
| SMH      | SMH261223C00440000   |         4,380 |      5,606,400 | SMH270115P00580000   |       37,788 |   502,693,764 |
| SMH      | SMH261223C00447500   |         4,324 |      2,226,860 | SMH270115P00595000   |       10,693 |   152,321,785 |
| SMH      | SMH261231C00450000   |         1,436 |      1,601,140 | SMH270115P00565000   |        8,445 |    99,693,225 |
| SMH      | SMH270115C00450000   |           685 |      1,345,340 | SMH270115P00600000   |        5,720 |    84,341,400 |
| SNDK     | SNDK270219C00092500  |        10,110 |     10,120,110 | SNDK270115P00168750  |       19,714 |   161,654,800 |
| SNDK     | SNDK261224C00085000  |         8,485 |      2,375,800 | SNDK270115P00206250  |       11,256 |   134,621,760 |
| SNDK     | SNDK261231C00090000  |         9,140 |      2,211,880 | SNDK270115P00175000  |       14,208 |   125,740,800 |
| SNDK     | SNDK270115C00090000  |         3,214 |      1,880,190 | SNDK270115P00200000  |        4,420 |    50,211,200 |
| SPCX     | SPCX261224C00130000  |         2,604 |      6,512,604 | SPCX261223P00157500  |       76,478 |    19,272,456 |
| SPCX     | SPCX270115C00145000  |         4,561 |      5,819,836 | SPCX261223P00160000  |       14,415 |     7,178,670 |
| SPCX     | SPCX270219C00160000  |         5,599 |      5,263,060 | SPCX261224P00157500  |       16,431 |     4,880,007 |
| SPCX     | SPCX270115C00160000  |        12,764 |      5,143,892 | SPCX261224P00155000  |       33,750 |     4,421,250 |
| SPY      | SPY261223C00730000   |       665,090 |    315,252,660 | SPY270115P00785000   |       20,226 |   104,993,166 |
| SPY      | SPY261223C00731000   |       667,690 |    248,380,680 | SPY270115P00790000   |        7,484 |    41,640,976 |
| SPY      | SPY261223C00732000   |       854,622 |    235,875,672 | SPY270115P00770000   |        4,717 |    17,523,655 |
| SPY      | SPY261223C00729000   |       324,654 |    188,623,974 | SPY270115P00760000   |        5,634 |    14,220,216 |
| TLT      | TLT270115C00080000   |         4,829 |        424,952 | TLT270115P00090000   |       40,381 |    40,865,572 |
| TLT      | TLT270115C00075000   |           574 |        288,148 | TLT270115P00087000   |       34,430 |    24,961,750 |
| TLT      | TLT270115C00081000   |         5,058 |        232,668 | TLT270115P00095000   |       10,390 |    15,740,850 |
| TLT      | TLT270219C00080000   |         1,505 |        225,750 | TLT270115P00085000   |       27,895 |    14,282,240 |
| TSLA     | TSLA261223C00390000  |       108,977 |     42,174,099 | TSLA270115P00500000  |          774 |     8,064,306 |
| TSLA     | TSLA261223C00387500  |        45,136 |     31,053,568 | TSLA270115P00550000  |          356 |     5,489,520 |
| TSLA     | TSLA261223C00392500  |       151,244 |     27,072,676 | TSLA261223P00395000  |       38,547 |     4,856,922 |
| TSLA     | TSLA261224C00380000  |        11,607 |     16,284,621 | TSLA270115P00450000  |          488 |     2,751,344 |
| TSM      | TSM270219C00370000   |        10,495 |     14,325,675 | TSM270115P00450000   |        7,018 |    72,180,130 |
| TSM      | TSM270219C00380000   |        10,928 |     10,982,640 | TSM270115P00460000   |        5,694 |    62,531,508 |
| TSM      | TSM270219C00440000   |        10,033 |      1,565,148 | TSM270115P00500000   |        2,470 |    37,124,100 |
| TSM      | TSM261231C00350000   |         2,279 |      1,536,046 | TSM270115P00430000   |        3,005 |    24,896,425 |
| UNH      | UNH270219C00360000   |         2,045 |      2,873,225 | UNH270115P00350000   |          572 |       800,800 |
| UNH      | UNH270219C00350000   |           679 |      1,290,779 | UNH270115P00330000   |          844 |       472,640 |
| UNH      | UNH270115C00370000   |         1,447 |        642,468 | UNH270115P00340000   |          488 |       455,304 |
| UNH      | UNH270115C00360000   |           425 |        312,375 | UNH261231P00365000   |          258 |       448,920 |
| XLU      | XLU270115C00043000   |         1,601 |        147,292 | XLU270115P00047500   |          702 |       308,178 |
| ^VIX     | VIX270120C00019000   |        72,145 |     10,893,895 | VIX270120P00021000   |       14,784 |     4,435,200 |
| ^VIX     | VIX270120C00022000   |        69,517 |      5,630,877 | VIX270120P00022000   |        4,038 |     1,542,516 |
| ^VIX     | VIX270217C00030000   |        50,606 |      4,554,540 | VIX270120P00019000   |        9,898 |     1,524,292 |
| ^VIX     | VIX270120C00020000   |        35,022 |      4,272,684 | VIX270217P00021000   |        3,833 |     1,149,900 |

## T3 — Top 3 OTM Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL261224C00342500  |        20,921 |      2,510,520 | AAPL270115P00340000  |        2,615 |     1,359,800 |
| AAPL     | AAPL261231C00345000  |         8,162 |      1,975,204 | AAPL261231P00340000  |        2,266 |       521,180 |
| AAPL     | AAPL270115C00345000  |         1,586 |        943,670 | AAPL270219P00330000  |          618 |       511,086 |
| AMZN     | AMZN270115C00275000  |        11,110 |      7,665,900 | AMZN270115P00270000  |        3,246 |     1,791,792 |
| AMZN     | AMZN270115C00280000  |         4,523 |      2,080,580 | AMZN261228P00272500  |        4,625 |       809,375 |
| AMZN     | AMZN270219C00285000  |         1,509 |      1,644,810 | AMZN261231P00272500  |        2,358 |       742,770 |
| ANT      | ANT270219C00170000   |        11,801 |     13,063,707 | ANT270115P00150000   |        9,738 |     9,260,838 |
| ANT      | ANT261224C00155000   |        77,791 |     12,524,351 | ANT261224P00150000   |       66,392 |     8,630,960 |
| ANT      | ANT261231C00155000   |        12,370 |      6,741,650 | ANT261231P00150000   |       12,823 |     6,411,500 |
| ARM      | ARM261231C00192500   |         1,975 |        760,375 | ARM261231P00185000   |          237 |       121,107 |
| ARM      | ARM270219C00200000   |           372 |        569,160 | ARM270219P00185000   |           41 |        79,335 |
| AVGO     | AVGO270115C00400000  |         2,859 |      4,602,990 | AVGO270219P00350000  |          779 |       648,128 |
| AVGO     | AVGO261224C00400000  |        11,656 |      3,345,272 | AVGO270219P00360000  |          386 |       409,160 |
| AVGO     | AVGO270219C00410000  |         1,390 |      3,146,960 | AVGO270219P00380000  |          184 |       293,480 |
| BABA     | BABA261231C00086000  |         2,936 |        369,936 | BABA270219P00075000  |        1,168 |       192,720 |
| BABA     | BABA270115C00090000  |         1,871 |        306,844 | BABA270115P00080000  |        1,330 |       148,960 |
| COIN     | COIN261231C00100000  |         7,493 |      2,135,505 | COIN261231P00095000  |        5,473 |     1,143,857 |
| COIN     | COIN261231C00101000  |         4,222 |      1,034,390 | COIN261231P00091000  |        5,666 |       606,262 |
| COIN     | COIN261231C00102000  |         4,830 |        990,150 | COIN270115P00085000  |          951 |       180,690 |
| CRWD     | CRWD270219C00260000  |           764 |      1,612,040 | CRWD270219P00250000  |          162 |       292,572 |
| CRWD     | CRWD261231C00260000  |         1,707 |        959,334 | CRWD270115P00245000  |          253 |       209,484 |
| CRWD     | CRWD261224C00260000  |         3,758 |        533,636 | CRWD270115P00255000  |          167 |       205,410 |
| CRWV     | CRWV270115C00060000  |         3,769 |      1,081,703 | CRWV270219P00050000  |        2,222 |     1,044,340 |
| CRWV     | CRWV270122C00060000  |         1,842 |        589,440 | CRWV270108P00050000  |        7,442 |     1,041,880 |
| CRWV     | CRWV261224C00056000  |         6,052 |        532,576 | CRWV270115P00050000  |        4,120 |       865,200 |
| GLD      | GLD270115C00350000   |         3,995 |      1,006,740 | GLD270115P00330000   |        1,009 |       706,300 |
| GLD      | GLD270129C00335000   |         1,074 |        993,450 | GLD261231P00330000   |        1,240 |       446,400 |
| GLD      | GLD261228C00340000   |        10,734 |        740,646 | GLD270115P00320000   |          414 |       146,970 |
| GOOG     | GOOG270219C00300000  |           752 |        868,560 | GOOG270219P00245000  |        1,637 |       605,690 |
| GOOG     | GOOG270115C00300000  |         2,197 |        768,950 | GOOG270115P00280000  |          703 |       400,710 |
| GOOG     | GOOG261224C00287500  |         6,402 |        531,366 | GOOG270219P00270000  |          304 |       304,000 |
| GOOGL    | GOOGL270115C00300000 |         3,335 |      1,617,475 | GOOGL270219P00275000 |          542 |       569,100 |
| GOOGL    | GOOGL261224C00290000 |        11,223 |      1,470,213 | GOOGL270115P00275000 |          883 |       300,220 |
| GOOGL    | GOOGL261231C00292500 |         4,839 |      1,461,378 | GOOGL270115P00270000 |        1,250 |       281,250 |
| IBIT     | IBIT261231C00027000  |        13,461 |        942,270 | IBIT270219P00024000  |        2,818 |       391,702 |
| IBIT     | IBIT270219C00033000  |        11,482 |        746,330 | IBIT270115P00026000  |        3,011 |       373,364 |
| IBIT     | IBIT261224C00027000  |        39,763 |        516,919 | IBIT270129P00026500  |        1,370 |       260,300 |
| INTC     | INTC270219C00065000  |        13,966 |      5,027,760 | INTC270219P00052500  |        1,222 |       439,920 |
| INTC     | INTC270115C00060000  |        11,278 |      2,977,392 | INTC261231P00057000  |        3,231 |       423,261 |
| INTC     | INTC270108C00060000  |         6,330 |      1,266,000 | INTC270115P00055000  |        1,699 |       344,897 |
| IREN     | IREN261231C00013000  |        10,281 |        514,050 | IREN270219P00011000  |        2,473 |       333,855 |
| IREN     | IREN270219C00015000  |         1,702 |        236,578 | IREN270115P00012000  |        3,154 |       283,860 |
| MARA     | MARA261231C00005000  |        47,794 |        812,498 | MARA261231P00004500  |        1,503 |        21,042 |
| MRVL     | MRVL270115C00180000  |         6,647 |      2,991,150 | MRVL270219P00160000  |          404 |       565,600 |
| MRVL     | MRVL261231C00167500  |         4,050 |      1,599,750 | MRVL270219P00150000  |          366 |       353,190 |
| MRVL     | MRVL261231C00165000  |         2,553 |      1,296,924 | MRVL270115P00155000  |          509 |       295,220 |
| MSTR     | MSTR261231C00062000  |        11,259 |      2,882,304 | MSTR261231P00060000  |        5,585 |     1,228,700 |
| MSTR     | MSTR261231C00065000  |        14,260 |      2,224,560 | MSTR270115P00050000  |        6,346 |       939,208 |
| MSTR     | MSTR261231C00063000  |         8,048 |      1,875,184 | MSTR270115P00060000  |        1,362 |       629,244 |
| NET      | NET270115C00400000   |         1,056 |      1,967,328 | NET261231P00390000   |          625 |       525,625 |
| NET      | NET261231C00400000   |           366 |        265,350 | NET270108P00385000   |          224 |       268,800 |
| NFLX     | NFLX270115C00065000  |         5,987 |      1,221,348 | NFLX270219P00057500  |        6,334 |       918,430 |
| NFLX     | NFLX261231C00065000  |         8,775 |        824,850 | NFLX270219P00060000  |        2,007 |       441,540 |
| NFLX     | NFLX261224C00065000  |        31,191 |        810,966 | NFLX270219P00055000  |        1,967 |       182,931 |
| NVDA     | NVDA270115C00145000  |        14,224 |      7,225,792 | NVDA270115P00140000  |       16,385 |    10,158,700 |
| NVDA     | NVDA270219C00150000  |         8,499 |      6,204,270 | NVDA261224P00140000  |       18,296 |     1,701,528 |
| NVDA     | NVDA270115C00150000  |        18,176 |      6,179,840 | NVDA270219P00130000  |        2,419 |     1,395,763 |
| QCOM     | QCOM261224C00165000  |         5,123 |        558,407 | QCOM270219P00145000  |          242 |       120,758 |
| QCOM     | QCOM270219C00210000  |         1,749 |        328,812 | QCOM261231P00160000  |          232 |        41,064 |
| QCOM     | QCOM261231C00167500  |         1,373 |        322,655 | QCOM270115P00150000  |          163 |        35,860 |
| QQQ      | QQQ270115C00680000   |         7,981 |      9,569,219 | QQQ270219P00620000   |        7,521 |     4,738,230 |
| QQQ      | QQQ261231C00680000   |        14,998 |      8,248,900 | QQQ270115P00670000   |        5,449 |     4,609,854 |
| QQQ      | QQQ261224C00680000   |        62,865 |      6,223,635 | QQQ270115P00675000   |        4,242 |     4,318,356 |
| RIOT     | RIOT270219C00019000  |         5,423 |        889,372 | RIOT270108P00017500  |          428 |        40,232 |
| RIOT     | RIOT270115C00019000  |         4,024 |        333,992 | RIOT270115P00015000  |          465 |        16,740 |
| RIOT     | RIOT270219C00018000  |         1,192 |        251,512 | RIOT270129P00017000  |          104 |        13,936 |
| SLV      | SLV270219C00040000   |         6,359 |      1,208,210 | SLV270129P00037000   |          481 |        79,365 |
| SMCI     | SMCI261231C00028000  |        16,707 |      1,152,783 | SMCI270219P00020000  |        2,477 |       173,390 |
| SMCI     | SMCI270115C00030000  |         7,184 |        639,376 | SMCI270129P00023000  |        1,435 |       107,625 |
| SMCI     | SMCI261231C00030000  |        18,664 |        373,280 | SMCI270115P00025000  |        1,074 |        85,920 |
| SMH      | SMH270219C00500000   |           738 |        909,216 | SMH270115P00400000   |       14,173 |     4,747,955 |
| SMH      | SMH261224C00460000   |         8,027 |        802,700 | SMH270219P00430000   |        1,090 |     2,190,900 |
| SMH      | SMH270115C00465000   |           626 |        791,890 | SMH270115P00440000   |        1,187 |     1,543,100 |
| SNDK     | SNDK270219C00092500  |        10,110 |     10,120,110 | SNDK261224P00085000  |       10,518 |       452,274 |
| SNDK     | SNDK261231C00090000  |         9,140 |      2,211,880 | SNDK261231P00085000  |        1,145 |       265,640 |
| SNDK     | SNDK270115C00090000  |         3,214 |      1,880,190 | SNDK270219P00080000  |          320 |       248,640 |
| SPCX     | SPCX270219C00160000  |         5,599 |      5,263,060 | SPCX270219P00150000  |        1,564 |     1,345,040 |
| SPCX     | SPCX270115C00160000  |        12,764 |      5,143,892 | SPCX270115P00150000  |        3,403 |     1,293,140 |
| SPCX     | SPCX261224C00155000  |        35,265 |      4,725,510 | SPCX270115P00145000  |        3,453 |       804,549 |
| SPY      | SPY261224C00735000   |       129,082 |     19,749,546 | SPY261224P00733000   |       75,639 |     5,521,647 |
| SPY      | SPY261228C00735000   |        25,090 |      6,347,770 | SPY270219P00690000   |        9,848 |     5,170,200 |
| SPY      | SPY261224C00736000   |        55,572 |      5,835,060 | SPY270115P00698000   |       26,367 |     4,825,161 |
| TLT      | TLT270115C00080000   |         4,829 |        424,952 | TLT270219P00078000   |        6,761 |       412,421 |
| TSLA     | TSLA270115C00400000  |        12,851 |     15,549,710 | TSLA270115P00380000  |        3,241 |     2,657,620 |
| TSLA     | TSLA261231C00395000  |        15,422 |     10,564,070 | TSLA261224P00392500  |       13,865 |     2,565,025 |
| TSLA     | TSLA261224C00395000  |        29,226 |      6,371,268 | TSLA261224P00390000  |       20,350 |     2,197,800 |
| TSM      | TSM270219C00370000   |        10,495 |     14,325,675 | TSM270219P00340000   |        1,067 |     1,657,051 |
| TSM      | TSM270219C00380000   |        10,928 |     10,982,640 | TSM270122P00340000   |        1,119 |     1,197,330 |
| TSM      | TSM270219C00440000   |        10,033 |      1,565,148 | TSM261231P00340000   |        2,237 |       606,227 |
| UNH      | UNH270219C00360000   |         2,045 |      2,873,225 | UNH270115P00330000   |          844 |       472,640 |
| UNH      | UNH270219C00350000   |           679 |      1,290,779 | UNH270115P00340000   |          488 |       455,304 |
| UNH      | UNH270115C00370000   |         1,447 |        642,468 | UNH270219P00340000   |          172 |       263,160 |
| ^VIX     | VIX270120C00019000   |        72,145 |     10,893,895 | VIX270120P00015000   |        3,172 |        12,688 |
| ^VIX     | VIX270120C00022000   |        69,517 |      5,630,877 | VIX270120P00015500   |        1,124 |         7,868 |
| ^VIX     | VIX270217C00030000   |        50,606 |      4,554,540 | VIX270217P00015500   |          436 |         5,232 |

*premium = volume × lastPrice × 100 · OTM = calls strike>spot, puts strike<spot · T4 uses the cleaned chain: ≥2 DTE, OTM only, leveraged ETFs folded into their underlying, ^VIX ratio inverted · Net Signed Premium = bought calls/sold puts minus sold calls/bought puts, side from lastPrice vs bid/ask (prints outside the closing quote are not signed) · generated by options-flow-pipeline*

---

**Data quality:** requested: 56 · fetched: 56 · failed: 0 · gated: 10 · coverage: 68% quoted · 90% OI · stale volume: 19,198 contracts (14% of premium) dropped · run: scheduled 17:23 ET 12-23 · started 17:53 ET 12-23 (+30m)

_Signal check (full history, 2026-06-18 to 2026-12-16, single stocks): IC = average nightly rank correlation between a score and the following move. The interval is a block bootstrap over the overlapping windows; "separate windows" counts non-overlapping ones, the real sample size. A score whose IC flips sign between rising and falling baskets (both sides ±0.03 or more) is tracking market exposure. Describes the past; not a price forecast._

| Score                     | Horizon     | IC    | 95% interval   | Separate windows   | Rising baskets   | Falling baskets   | Sign flips   |
|:--------------------------|:------------|:------|:---------------|:-------------------|:-----------------|:------------------|:-------------|
| Composite (strength rank) | 5 sessions  | -0.03 | -0.10 to +0.06 | 24                 | -0.05            | -0.01             | no           |
| Trend                     | 5 sessions  | -0.00 | -0.10 to +0.10 | 24                 | -0.02            | +0.01             | no           |
| Flow                      | 5 sessions  | -0.01 | -0.06 to +0.05 | 24                 | -0.06            | +0.02             | no           |
| Rank v2 (shadow)          | 5 sessions  | +0.07 | +0.00 to +0.14 | 22                 | +0.08            | +0.06             | no           |
| Composite (strength rank) | 10 sessions | -0.00 | -0.08 to +0.09 | 11                 | +0.01            | -0.01             | no           |
| Trend                     | 10 sessions | +0.01 | -0.12 to +0.15 | 11                 | +0.06            | -0.02             | no           |
| Flow                      | 10 sessions | +0.02 | -0.06 to +0.10 | 11                 | -0.03            | +0.05             | no           |
| Rank v2 (shadow)          | 10 sessions | +0.07 | -0.02 to +0.17 | 10                 | +0.14            | +0.03             | no           |

_Rank v2 was designed on this same history, so its row above is in-sample. Out of sample (sessions after 2026-12-22, 5-session IC): none resolved yet; the promotion rule needs 30+ with a positive average._