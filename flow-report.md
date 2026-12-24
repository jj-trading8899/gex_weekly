# Options Flow Report (v1.3) — 2026-12-24

**Run stats:** 56/56 tickers fetched · 0 failed · 46,412 contracts

> Changes (12-22): data checks tightened: coverage printed nightly, DEGRADED/SKIP gate, bad nights (11-23, 11-30, 12-01, 12-15) out of every baseline and record; gamma label from raw SPY GEX (NEAR FLIP band ±$0.5bn); risk headline needs 2 nights.  
> Changes (12-22): live flag records recalculated without the bad nights, counting repeat flags once, so they do not compare with the records printed up to 12-21; backtest records frozen.  
> Changes (12-22): stretched-up names now show vol-scaled z, move vs sector ETF, options turnover, crowding and whether the fade has started; a live flag whose record reverses over 40+ flags is tagged weak. New research detectors are scored weekly (reports/research) and stay out of the email until proven.  
> Changes (12-23): backtest records redone without 08-27 (a bad snapshot: 4% of contracts quoted); stretched up now 660 flags at -1.5%, hedging unwinding 205 at +1.7%.  
> Changes (12-23): the scoreboard is now the strength rank: it describes current trend and flow and has not predicted returns so far. It shows each name's expected 5-day move (size, not direction); the report adds a shadow rank v2 and a signal check. The rank itself and the rank movers are unchanged.

## Market Regime

**risk-on · contango (VIX/VIX3M=0.79, DoD -0.03) · positive gamma (moves dampened) · low vol (VIX<15.0) · choppy/rangebound — momentum de-emphasised**

`Vol: LOW · Trend: CHOP · Risk: RISK_ON (raw NEUTRAL, unconfirmed, 1 night) · Gamma: POSITIVE · SPY GEX: $9,028M`

_Risk inputs (ratio vs its 20-day average): XLY/XLP above, HYG/LQD above, SMH/SPY below, IWM/SPY below, SPY/TLT above (3 of 5 above; 4+ = risk-on, 1 or fewer = risk-off; the headline label changes after 2 nights in a row)._

_1-day moves: SPY +0.8% · QQQ +0.5%._

_Pipeline knobs: mom×0.60 · conviction≥0.80_

## Strength rank (all tickers by composite)

_Describes current trend and flow. It has not predicted returns so far._

_ΔRank vs 2026-12-23 (last clean session; bad or degraded nights are never a baseline)._

| Rank (of 50)   | Ticker   | Composite   | Trend%   | Mom%   | Flow%   | Rot%   | Conviction   | ΔRank   | Exp. 5d move   |
|:---------------|:---------|:------------|:---------|:-------|:--------|:-------|:-------------|:--------|:---------------|
| 1              | QCOM     | 72.9        | 53       | 50     | 85      | 54     | NEUTRAL      | +13     | ±5%            |
| 2              | AMZN     | 72.3        | 91       | 72     | 61      | 95     | NEUTRAL      | 0       | ±3%            |
| 3              | TLT      | 70.8        | 56       | 42     | 80      | 64     | NEUTRAL      | +29     | ±1%            |
| 4              | AI       | 68.9        | 17       | 26     | 100     | 14     | CONFLICT     | +8      | —              |
| 5              | GOOG     | 66.3        | 47       | 48     | 78      | 48     | NEUTRAL      | +34     | ±3%            |
| 6              | GOOGL    | 65.9        | 48       | 48     | 76      | 50     | NEUTRAL      | +12     | ±3%            |
| 7              | HIVE     | 64.6        | 19       | 20     | 92      | 21     | CONFLICT     | +8      | —              |
| 8              | NET      | 64.3        | 100      | 95     | 43      | 99     | NEUTRAL      | +8      | ±6%            |
| 9              | SNDK     | 61.8        | 59       | 57     | 63      | 55     | NEUTRAL      | -3      | ±9%            |
| 10             | OPEN     | 61.2        | 3        | 3      | 96      | 7      | CONFLICT     | +40     | —              |
| 11             | TSLA     | 60.0        | 66       | 55     | 57      | 72     | NEUTRAL      | -3      | ±4%            |
| 12             | RGTI     | 59.7        | 22       | 25     | 82      | 26     | CONFLICT     | +21     | —              |
| 13             | SMCI     | 57.7        | 42       | 51     | 67      | 40     | NEUTRAL      | +12     | ±8%            |
| 14             | MARA     | 57.3        | 14       | 15     | 83      | 10     | CONFLICT     | +9      | —              |
| 15             | MSTR     | 56.5        | 25       | 39     | 75      | 16     | CONFLICT     | +23     | ±10%           |
| 16             | CIFR     | 56.3        | 6        | 12     | 86      | 7      | CONFLICT     | +27     | —              |
| 17             | AVGO     | 55.3        | 89       | 72     | 35      | 95     | NEUTRAL      | -16     | ±4%            |
| 18             | WULF     | 55.1        | 27       | 32     | 72      | 32     | CONFLICT     | -1      | ±10%           |
| 19             | AAPL     | 53.9        | 92       | 82     | 31      | 91     | CONFLICT     | -12     | ±2%            |
| 20             | CLSK     | 52.5        | 9        | 13     | 78      | 7      | CONFLICT     | +29     | —              |
| 21             | RIOT     | 52.4        | 52       | 53     | 53      | 51     | NEUTRAL      | -10     | —              |
| 22             | EOSE     | 50.7        | 8        | 10     | 76      | 10     | CONFLICT     | +2      | —              |
| 23             | OKLO     | 50.7        | 11       | 10     | 75      | 14     | CONFLICT     | +24     | —              |
| 24             | GLD      | 49.1        | 38       | 44     | 56      | 43     | NEUTRAL      | -5      | ±3%            |
| 25             | HIMS     | 48.9        | 12       | 12     | 71      | 13     | CONFLICT     | +23     | ±8%            |
| 26             | CRWD     | 48.4        | 97       | 82     | 19      | 95     | CONFLICT     | -16     | ±6%            |
| 27             | ETHA     | 48.4        | 34       | 48     | 57      | 29     | NEUTRAL      | -1      | ±7%            |
| 28             | SPY      | 48.3        | 86       | 78     | 26      | 79     | CONFLICT     | -8      | ±1%            |
| 29             | SPCX     | 46.5        | 75       | 70     | 29      | N/A    | CONFLICT     | -26     | ±4%            |
| 30             | XLU      | 46.5        | 78       | 67     | 27      | 84     | CONFLICT     | -21     | —              |
| 31             | NVDA     | 45.6        | 36       | 48     | 51      | 32     | NEUTRAL      | +3      | ±5%            |
| 32             | INTC     | 44.4        | 41       | 53     | 47      | 34     | NEUTRAL      | -11     | ±7%            |
| 33             | QQQ      | 43.8        | 70       | 66     | 28      | 65     | NEUTRAL      | -3      | ±2%            |
| 34             | NFLX     | 43.2        | 44       | 49     | 43      | 45     | NEUTRAL      | -3      | ±5%            |
| 35             | MRVL     | 40.7        | 64       | 58     | 27      | 67     | CONFLICT     | -31     | ±7%            |
| 36             | COIN     | 39.4        | 20       | 27     | 51      | 19     | NEUTRAL      | +5      | ±8%            |
| 37             | IREN     | 38.4        | 5        | 13     | 59      | 1      | NEUTRAL      | +7      | ±11%           |
| 38             | TSM      | 37.6        | 61       | 63     | 24      | 49     | NEUTRAL      | -33     | ±4%            |
| 39             | SMR      | 37.4        | 2        | 3      | 59      | 1      | NEUTRAL      | -10     | —              |
| 40             | ARM      | 36.4        | 50       | 58     | 28      | 43     | NEUTRAL      | -12     | ±7%            |
| 41             | SLV      | 36.2        | 23       | 25     | 44      | 28     | NEUTRAL      | -14     | ±5%            |
| 42             | IBIT     | 34.7        | 31       | 43     | 37      | 26     | NEUTRAL      | 0       | ±7%            |
| 43             | BABA     | 33.9        | 39       | 49     | 31      | 39     | NEUTRAL      | -3      | ±4%            |
| 44             | XLF      | 31.0        | 77       | 67     | 4       | 82     | CONFLICT     | -9      | —              |
| 45             | SMH      | 30.7        | 55       | 57     | 16      | 49     | NEUTRAL      | -8      | ±4%            |
| 46             | IONQ     | 30.4        | 30       | 31     | 31      | 35     | NEUTRAL      | 0       | ±8%            |
| 47             | UNH      | 30.2        | 72       | 60     | 5       | 71     | CONFLICT     | -34     | ±4%            |
| 48             | QBTS     | 27.9        | 16       | 10     | 35      | 17     | NEUTRAL      | -26     | —              |
| 49             | CRWV     | 23.3        | 28       | 35     | 20      | 30     | NEUTRAL      | -4      | ±9%            |
| 50             | RKLB     | 21.8        | 33       | 33     | 15      | 38     | NEUTRAL      | -14     | ±7%            |
| —              | XLV      | 68.2†       | 98       | 86     | N/A     | 91     | NEUTRAL      | ·       | —              |
| —              | XLE      | 67.0†       | 95       | 89     | N/A     | 85     | NEUTRAL      | ·       | —              |
| —              | XLP      | 66.4†       | 94       | 84     | N/A     | 90     | NEUTRAL      | ·       | —              |
| —              | XLRE     | 64.1†       | 88       | 71     | N/A     | 89     | NEUTRAL      | ·       | —              |
| —              | XLC      | 62.9†       | 84       | 68     | N/A     | 86     | NEUTRAL      | ·       | —              |
| —              | BIL      | 62.3†       | 83       | 81     | N/A     | 72     | NEUTRAL      | ·       | —              |
| —              | XLB      | 61.7†       | 81       | 80     | N/A     | 72     | NEUTRAL      | ·       | —              |
| —              | XLY      | 61.1†       | 80       | 68     | N/A     | 84     | NEUTRAL      | ·       | —              |
| —              | XLK      | 58.8†       | 73       | 71     | N/A     | 63     | NEUTRAL      | ·       | —              |
| —              | XLI      | 57.0†       | 69       | 60     | N/A     | 69     | NEUTRAL      | ·       | —              |
| —              | HYG      | 56.4†       | 67       | 63     | N/A     | 65     | NEUTRAL      | ·       | —              |
| —              | IWM      | 54.7†       | 62       | 58     | N/A     | 62     | NEUTRAL      | ·       | —              |
| —              | LQD      | 52.9†       | 58       | 46     | N/A     | 65     | NEUTRAL      | ·       | —              |
| —              | CPER     | 48.2†       | 45       | 50     | N/A     | 46     | NEUTRAL      | ·       | —              |
| —              | AAPX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ANT      | N/A         | N/A      | N/A    | 50      | N/A    | INSUFFICIENT | ·       | ±8%            |
| —              | NVDU     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | NVDX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | TSLL     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | ±8%            |
| —              | ^GSPC    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^SKEW    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VIX     | N/A         | N/A      | N/A    | 18      | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VIX3M   | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VVIX    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |

_† no flow reading; flow counted as neutral in the composite, so the name is not ranked (—) and never a rank mover._

_Exp. 5d move: the typical size of a 5-session move priced by the options (0.8 × ATM IV × √(5/252)); size, not direction._

_Expected-move check (2026-12-18): actual 5-session moves averaged 0.89 of the one-sd implied move over the last 60 resolved sessions (fair 0.80; warn outside 0.65–0.95)._

## Sector Rotation / Relative Strength (top 15)

| Ticker   |   RS Rating |   Rel Str 63d | RS New-High   | Dual-Mom   |
|:---------|------------:|--------------:|:--------------|:-----------|
| CRWD     |          99 |           6.7 | No            | above cash |
| NET      |          97 |          17.4 | No            | above cash |
| AAPL     |          96 |           5.1 | No            | above cash |
| AMZN     |          94 |          13.6 | No            | above cash |
| AVGO     |          93 |          16.8 | No            | above cash |
| XLV      |          91 |          10.5 | No            | above cash |
| XLE      |          90 |           4.5 | No            | above cash |
| XLP      |          88 |          13.3 | No            | above cash |
| XLRE     |          86 |          13.5 | No            | above cash |
| XLC      |          85 |           8.5 | No            | below cash |
| MRVL     |          83 |         -34.9 | No            | above cash |
| XLF      |          82 |           6.4 | No            | below cash |
| XLY      |          80 |          11.6 | No            | below cash |
| XLU      |          78 |          15.2 | No            | above cash |
| SPY      |          77 |           0   | Yes           | above cash |

## Option Skew — Extremes (top/bottom 8)

_Board-wide: protection demand falling across the board (typical name z -1.1 vs its own norm; of the 36 names with a fit tonight and 10+ prior sessions; 2 fitted with shorter history left out: 0 at z +1 or more, 20 at −1 or less). Hedging arrows are measured net of this move._

| Ticker   | Group    | Tilt             | Skew25 (vol pts)   | 90-110   | ATM IV %   | Skew/IV   | 1d Skew25   | 1d Skew/IV   | Hedging                       | z    | Flow        | Positioning   |
|:---------|:---------|:-----------------|:-------------------|:---------|:-----------|:----------|:------------|:-------------|:------------------------------|:-----|:------------|:--------------|
| SPY      | top 8    | put-skewed       | 3.8                | 9.5      | 11.7       | 0.32      | -0.5        | -0.02        | steady →                      | -0.1 | Neutral +7  |               |
| QQQ      | top 8    | put-skewed       | 4.6                | 10.6     | 17.0       | 0.27      | -0.6        | -0.02        | steady → ~ (vol-level effect) | +0.1 | Neutral -3  |               |
| AAPL     | top 8    | put-skewed       | 3.4                | N/A      | 19.8       | 0.17      | +0.4        | +0.02        | steady →                      | +0.2 | Neutral +1  |               |
| IBIT     | top 8    | put-skewed       | 7.6                | 8.3      | 59.1       | 0.13      | +0.1        | 0.00         | steady → ~ (vol-level effect) | -0.3 | Neutral +3  |               |
| SMH      | top 8    | put-skewed       | 4.7                | 5.2      | 38.0       | 0.12      | -1.1        | -0.02        | steady →                      | +0.3 | Neutral -15 |               |
| AMZN     | top 8    | put-skewed       | 3.2                | 6.2      | 26.4       | 0.12      | -0.1        | 0.00         | steady →                      | +0.5 | Neutral -11 |               |
| ETHA     | top 8    | put-skewed       | 7.6                | 8.9      | 63.6       | 0.12      | +2.3        | +0.04        | steady →                      | +0.6 | Neutral +3  |               |
| SPCX     | top 8    | put-skewed       | 3.7                | 4.9      | 36.5       | 0.10      | +0.6        | +0.02        | n/a (short history)           |      | Neutral -8  |               |
| TLT      | bottom 8 | call-skewed      | -0.5               | N/A      | 9.7        | -0.06     | -0.3        | -0.03        | steady →                      | +0.6 | Bear -32    |               |
| BABA     | bottom 8 | call-skewed      | -1.4               | N/A      | 38.2       | -0.04     | -1.0        | -0.03        | steady →                      | -0.8 | Neutral -3  |               |
| SLV      | bottom 8 | call-skewed      | -1.3               | -0.9     | 41.3       | -0.03     | -1.4        | -0.03        | steady →                      | -0.9 | Neutral -4  |               |
| HIMS     | bottom 8 | least put-skewed | 0.4                | 1.6      | 67.6       | 0.01      | -0.3        | 0.00         | hedging building ↑            | +1.2 | Bear -37    | defensive     |
| SMCI     | bottom 8 | least put-skewed | 0.6                | 1.0      | 67.2       | 0.01      | -3.7        | -0.06        | hedging easing ↓              | -1.1 | Neutral -2  |               |
| INTC     | bottom 8 | least put-skewed | 0.7                | 0.0      | 63.0       | 0.01      | -1.3        | -0.02        | steady →                      | -0.5 | Neutral -5  |               |
| RKLB     | bottom 8 | least put-skewed | 0.7                | 0.7      | 65.0       | 0.01      | +0.6        | +0.01        | steady →                      | -0.5 | Neutral -13 |               |
| IONQ     | bottom 8 | least put-skewed | 0.8                | 0.4      | 69.5       | 0.01      | -19.6       | -0.12        | hedging building ↑            | +1.3 | Neutral -2  |               |

_38 of 56 tickers had a fittable smile. Skew25 = how much more an out-of-the-money put costs than the matching out-of-the-money call, in vol points, at a constant 30-day tenor, re-derived from bid/ask mids (Yahoo's own IV field is not used). Positive = puts richer, the normal state — so read the *ranking*, not the level. Tilt is by sign: call-skewed = Skew/IV below 0; least put-skewed = 0 to 0.02; put-skewed above. Hedging = tonight's Skew/IV against the name's own previous 20 sessions (z = standard deviations from that average), net of the typical name's move tonight (the Board-wide line above): building when z is at least +1, easing at −1 or below, else steady; n/a until 10 prior sessions exist. It describes protection demand, not a price forecast. 1d = change since the name's previous session. A Hedging arrow marked ~ (vol-level effect) means Skew/IV and Skew25 moved in opposite directions: the ratio moved because ATM IV moved, not because put premium did._

## Mega-Cap Tech Skew

| Ticker   | Skew25 (vol pts)   | 90-110   | ATM IV %   | Skew/IV   | Rank     | Read           | Hedging   | z    | Flow        | Positioning   |
|:---------|:-------------------|:---------|:-----------|:----------|:---------|:---------------|:----------|:-----|:------------|:--------------|
| NVDA     | 3.1                | 4.0      | 45.3       | 0.07      | 14 of 38 | put-skewed     | steady →  | +0.3 | Neutral -7  |               |
| AAPL     | 3.4                | N/A      | 19.8       | 0.17      | 3 of 38  | steep put skew | steady →  | +0.2 | Neutral +1  |               |
| AMZN     | 3.2                | 6.2      | 26.4       | 0.12      | 6 of 38  | steep put skew | steady →  | +0.5 | Neutral -11 |               |
| GOOGL    | 1.2                | 2.5      | 29.6       | 0.04      | 21 of 38 | put-skewed     | steady →  | -0.2 | Neutral -11 |               |
| TSLA     | 2.7                | 4.7      | 36.1       | 0.07      | 11 of 38 | put-skewed     | steady →  | -0.1 | Neutral -4  |               |
| AVGO     | 2.9                | 4.2      | 37.5       | 0.08      | 10 of 38 | steep put skew | steady →  | +0.1 | Neutral -2  |               |

_Mega-cap tech: 6 of 6 fitted · median Skew/IV 0.08 vs 0.04 for the other names · richer downside protection than the rest of the board · steepest: AAPL, AMZN, AVGO._ _Steep put skew = put-skewed and in the top quarter of the board (rank 10 or better of 38)._

_Flow = premium-weighted flow score: 100 × (bought calls + sold puts − sold calls − bought puts) ÷ total out-of-the-money premium, sides estimated from the last trade against bid/ask (a last trade outside the closing quote is left unsigned); Bull at +20 or more, Bear at −20 or less. Positioning: defensive = hedging building with Bear flow; speculative = hedging easing with Bull flow; blank otherwise. Positioning describes what is being hedged and flowed tonight. It is not a price forecast._

## Stretch & Reversal Watch (experimental)

| Watch                                     | Tonight                                                                                                                                                                                                                                                                                                                                                                                                                                                | Flagged   | Backtest (before live)                                       | Live since 2026-11-06                                                             | Vs similar-vol names           |
|:------------------------------------------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:----------|:-------------------------------------------------------------|:----------------------------------------------------------------------------------|:-------------------------------|
| hedging unwinding                         | none                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 0 of 35   | 205 flags · +1.7% vs avg name · 60% beat it                  | 26 flags, 11 distinct · +2.4% vs avg name · 64% beat it                           | +1.3% before live · -1.3% live |
| stretched up (weak, live record reversed) | MSTR (+12%, z 0.8, sector-rel +5%, turnover 0.8×, not crowded, fade not yet active, 1d +7.3%), CRWV (+10%, z 0.5, turnover 1.1×, not crowded, fade not yet active, 1d +2.4%), COIN (+10%, z 0.9, sector-rel +3%, turnover 1.3×, not crowded, fade not yet active, 1d +3.6%), SMCI (+9%, z 0.7, sector-rel +11%, turnover 0.7×, crowded ✓, fade not yet active, 1d +1.0%), NFLX (+8%, z 1.8, turnover 0.8×, not crowded, fade not yet active, 1d +1.3%) | 12 of 41  | 660 flags · -1.5% vs avg name · 41% beat it                  | 177 flags, 63 distinct · -0.6% vs avg name · 46% beat it                          | -0.7% before live · +0.1% live |
| washed out                                | none                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 0 of 35   | 118 flags · -0.1% vs avg name · 57% beat it (no edge so far) | 61 flags, 34 distinct · +3.1% vs avg name · 53% beat it                           | +0.2% before live · +2.4% live |
| puts closing                              | none                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 0 of 0    | 858 flags · +0.7% vs avg name · 56% beat it (to 2026-11-16)  | 118 flags, 40 distinct · +0.7% vs avg name · 57% beat it (counts from 2026-11-16) | +0.4% before live · -1.0% live |

_Records as of 2026-12-17 (the latest flag night whose 5-session outcome is known; a flag resolves 5 clean sessions later, bad snapshots skipped). Backtest records are frozen (records/prelive_frozen.json). Live: a name flagged again within 5 sessions counts once (distinct); the stats are over the distinct flags. Vs similar-vol names: the same distinct flags against the average of names within 20 percentile points of the same 20-session volatility; the weak tag is judged on these._

_Stretched up by regime (every flag since the history began, distinct, vs avg name over 5 sessions): risk-off -2.4% (n 79) · neutral -2.4% (n 118) · risk-on -0.3% (n 52); elevated+ vol -2.5% (n 204) · normal vol +0.2% (n 45)._

_Experimental, not proven. Hedging unwinding = tonight's Skew/IV at z -1.5 or lower against the name's own norm, net of the board (as the Hedging column): protection being sold off. Stretched up = price up 5% or more over the last 5 sessions; z = that move over its 20-session realised vol, sector-rel = against its sector ETF, turnover = 5-session options premium over its 60-session average, crowded = at least 2 of: least put-skewed, hedging easing (z −1 or lower), Bull flow; fade active = the first down night with a 10+ rank drop while z is 1.5 or more. Washed out = down 5% or more with hedging at z +2 or more on its own norm. Puts closing = the fifth of names where puts made up most of the out-of-the-money positions closed in the previous session (volume matched against the drop in open interest): protection taken off. The record columns score each past flag 5 sessions later against the average name that night (prices from the option chains' implied forwards). The backtest is in-sample: the thresholds were picked on that same history, so it flatters the flags; the live column counts only flags raised since this block was added and is the one that matters. If the live record does not hold up, the block goes. Not a price forecast._

## Research detectors (not promoted)

- BOUNCE SETUP: unwind after stress (fired 12-17; stress peak 12-10)
- Call-skewed breadth 3% of 34 names (60-session pct 31%), speculative 0% · BABA call-skewed 2 nights (INVERTED)
- TOP SETUP: complacent 5 nights (deep_contango, board_easy, spy_skew_low, gex_pinned, pc_low) — watching for first turn

_Research only: these detectors are scored in reports/research/summary.md and reach the email only once their record passes the promotion rule (n ≥ 30 distinct events, CI clear of 0, same sign as before live). Setup readings are early by design; the trigger is the timing signal. Describes positioning, not a price forecast._

## Rank v2 (shadow, unproven)

_Shadow rank under test (docs/ranking-v2.md): trend with the volatility tilt removed, smoothed over ~3 sessions; flow has no weight (Flow% shown only). Stocks and ETFs are ranked separately. It replaces nothing until it passes the promotion rule fixed in advance. Describes positioning; not a price forecast._

**Single stocks**

| v2 (of 38)   | Ticker   | Strength rank   | Trend%   | Vol 20d   | Flow% (not used)   |
|:-------------|:---------|:----------------|:---------|:----------|:-------------------|
| 1            | NET      | 8               | 100      | 5.5%      | 43                 |
| 2            | SNDK     | 9               | 59       | 6.8%      | 63                 |
| 3            | MRVL     | 35              | 64       | 6.0%      | 27                 |
| 4            | RIOT     | 21              | 52       | 6.6%      | 53                 |
| 5            | AVGO     | 17              | 89       | 5.0%      | 35                 |
| 6            | CRWD     | 26              | 97       | 4.0%      | 19                 |
| 7            | TSLA     | 11              | 66       | 5.5%      | 57                 |
| 8            | ARM      | 40              | 50       | 6.5%      | 28                 |
| 9            | AMZN     | 2               | 91       | 2.3%      | 61                 |
| 10           | AAPL     | 19              | 92       | 1.6%      | 31                 |
| 11           | UNH      | 47              | 72       | 1.5%      | 5                  |
| 12           | TSM      | 38              | 61       | 4.4%      | 24                 |
| 13           | IONQ     | 46              | 30       | 8.3%      | 31                 |
| 14           | QCOM     | 1               | 53       | 4.6%      | 85                 |
| 15           | RGTI     | 12              | 22       | 9.3%      | 82                 |
| 16           | NVDA     | 31              | 36       | 7.6%      | 51                 |
| 17           | RKLB     | 50              | 33       | 5.9%      | 15                 |
| 18           | WULF     | 18              | 27       | 9.0%      | 72                 |
| 19           | CRWV     | 49              | 28       | 8.6%      | 20                 |
| 20           | SMCI     | 13              | 42       | 5.3%      | 67                 |
| 21           | INTC     | 32              | 41       | 5.0%      | 47                 |
| 22           | QBTS     | 48              | 16       | 8.9%      | 35                 |
| 23           | GOOGL    | 6               | 48       | 2.6%      | 76                 |
| 24           | MARA     | 14              | 14       | 9.1%      | 83                 |
| 25           | GOOG     | 5               | 47       | 2.6%      | 78                 |
| 26           | CIFR     | 16              | 6        | 9.1%      | 86                 |
| 27           | MSTR     | 15              | 25       | 6.8%      | 75                 |
| 28           | EOSE     | 22              | 8        | 10.4%     | 76                 |
| 29           | AI       | 4               | 17       | 5.3%      | 100                |
| 30           | IREN     | 37              | 5        | 9.2%      | 59                 |
| 31           | NFLX     | 34              | 44       | 2.1%      | 43                 |
| 32           | CLSK     | 20              | 9        | 8.7%      | 78                 |
| 33           | BABA     | 43              | 39       | 2.1%      | 31                 |
| 34           | COIN     | 36              | 20       | 5.3%      | 51                 |
| 35           | OKLO     | 23              | 11       | 5.9%      | 75                 |
| 36           | HIMS     | 25              | 12       | 3.6%      | 71                 |
| 37           | SMR      | 39              | 2        | 6.3%      | 59                 |
| 38           | OPEN     | 10              | 3        | 5.7%      | 96                 |

**ETFs (ranked among ETFs only)**

| v2 (of 9)   | Ticker   | Strength rank   | Trend%   | Vol 20d   | Flow% (not used)   |
|:------------|:---------|:----------------|:---------|:----------|:-------------------|
| 1           | SPY      | 28              | 86       | 1.7%      | 26                 |
| 2           | SMH      | 45              | 55       | 4.3%      | 16                 |
| 3           | QQQ      | 33              | 70       | 2.3%      | 28                 |
| 4           | XLF      | 44              | 77       | 1.1%      | 4                  |
| 5           | ETHA     | 27              | 34       | 4.4%      | 57                 |
| 6           | IBIT     | 42              | 31       | 4.7%      | 37                 |
| 7           | TLT      | 3               | 56       | 0.8%      | 80                 |
| 8           | GLD      | 24              | 38       | 1.7%      | 56                 |
| 9           | SLV      | 41              | 23       | 3.4%      | 44                 |


---

# Flow Detail

## T4 — OTM Flow Summary (ranked by OTM Call/Put premium ratio)

|   Rank | Ticker   |   Premium Ratio |   Premium Ratio All |   Total Call Premium |   Total Put Premium |   Net Signed Premium |   Close Price | 1-Day Return   | 1-Week Return   | % Close to MA20   | % Close to MA50   | % Close to High   | % Close to Low   |   52 Week High |   52 Week Low |   MA20 | MA50   |
|-------:|:---------|----------------:|--------------------:|---------------------:|--------------------:|---------------------:|--------------:|:---------------|:----------------|:------------------|:------------------|:------------------|:-----------------|---------------:|--------------:|-------:|:-------|
|      1 | QCOM     |           15.63 |               24.1  |            4,634,151 |             296,546 |             -105,238 |        164.86 | 0.41%          | 12.93%          | 1.64%             | -1.47%            | -36.57%           | 35.14%           |         259.92 |        121.99 | 162.19 | 167.33 |
|      2 | MARA     |            8.13 |               14.68 |              609,211 |              74,946 |             -351,696 |          4.9  | 2.73%          | 13.69%          | -3.09%            | -19.67%           | -70.18%           | 21.29%           |          16.43 |          4.04 |   5.06 | 6.10   |
|      3 | TLT      |            7.2  |                0.5  |            2,743,505 |             381,169 |           -1,002,423 |         79.67 | -0.28%         | -3.23%          | -1.33%            | -1.48%            | -12.32%           | 4.24%            |          90.86 |         76.43 |  80.74 | 80.86  |
|      4 | WULF     |            6.29 |                7.83 |              844,964 |             134,268 |               99,076 |         10.68 | 1.91%          | 15.96%          | -0.74%            | -6.32%            | -64.21%           | 29.30%           |          29.84 |          8.26 |  10.76 | 11.40  |
|      5 | GOOG     |            5.74 |                0.42 |           10,103,882 |           1,761,281 |              741,470 |        289.2  | 1.30%          | 11.69%          | 3.67%             | -0.13%            | -28.50%           | 13.05%           |         404.47 |        255.82 | 278.95 | 289.57 |
|      6 | GOOGL    |            5.43 |                0.36 |           20,752,186 |           3,823,857 |           -2,738,613 |        292.91 | 1.21%          | 11.56%          | 3.60%             | 0.10%             | -28.32%           | 13.09%           |         408.61 |        259    | 282.72 | 292.62 |
|      7 | MSTR     |            3.7  |               12.16 |           28,406,862 |           7,676,328 |            1,743,799 |         65.9  | 7.31%          | 16.10%          | -0.46%            | -34.00%           | -66.55%           | 27.59%           |         197    |         51.65 |  66.21 | 99.85  |
|      8 | HIMS     |            3.37 |                2.98 |              507,094 |             150,347 |             -241,265 |         13.26 | -0.82%         | 10.13%          | -4.12%            | -32.20%           | -66.04%           | 14.11%           |          39.05 |         11.62 |  13.83 | 19.56  |
|      9 | SMCI     |            3.14 |               10.39 |            1,970,839 |             628,093 |              -51,780 |         27.68 | 1.02%          | 31.25%          | 13.72%            | 1.12%             | -46.15%           | 42.09%           |          51.4  |         19.48 |  24.34 | 27.37  |
|      9 | SNDK     |            3.14 |                0.33 |           14,034,660 |           4,465,347 |            2,138,404 |         87.46 | 0.17%          | 6.33%           | -3.35%            | -22.85%           | -70.28%           | 197.43%          |         294.3  |         29.41 |  90.49 | 113.36 |
|     11 | IREN     |            3.04 |                0.73 |            2,899,137 |             953,566 |             -496,189 |         13.74 | 8.62%          | 16.05%          | 0.55%             | -25.06%           | -80.57%           | 24.12%           |          70.71 |         11.07 |  13.66 | 18.34  |
|     12 | GLD      |            3.02 |                0.09 |            7,644,873 |           2,530,504 |           -2,108,486 |        332.44 | 0.34%          | -1.97%          | -1.53%            | -5.47%            | -34.78%           | 5.89%            |         509.7  |        313.96 | 337.62 | 351.67 |
|     13 | AMZN     |            2.94 |                8.7  |           18,961,250 |           6,460,347 |           -2,797,029 |        274.21 | 0.35%          | 9.30%           | 5.59%             | 6.41%             | -4.52%            | 39.90%           |         287.2  |        196    | 259.69 | 257.70 |
|     14 | TSLA     |            2.77 |                0.66 |           45,828,468 |          16,529,127 |           -2,787,880 |        393.52 | -0.13%         | 7.47%           | 2.08%             | 2.76%             | -19.54%           | 32.33%           |         489.09 |        297.38 | 385.5  | 382.97 |
|     15 | NET      |            2.7  |               12.55 |            2,803,430 |           1,036,748 |               30,855 |        396.92 | 0.39%          | 15.54%          | 11.80%            | 24.15%            | -0.85%            | 149.90%          |         400.31 |        158.83 | 355.01 | 319.70 |
|     15 | INTC     |            2.7  |                0.39 |            8,146,639 |           3,017,761 |             -587,888 |         57.07 | -1.60%         | 11.20%          | -0.14%            | -12.05%           | -59.91%           | 59.32%           |         142.35 |         35.82 |  57.15 | 64.89  |
|     17 | COIN     |            2.5  |               11.95 |            6,314,781 |           2,521,569 |             -690,788 |        101.72 | 3.55%          | 12.65%          | 3.16%             | -18.05%           | -61.33%           | 20.09%           |         263.07 |         84.7  |  98.6  | 124.13 |
|     18 | NVDA     |            2.23 |                0.27 |           94,150,997 |          42,191,437 |           -9,852,426 |        141.83 | 0.72%          | 18.96%          | 3.09%             | -15.18%           | -41.72%           | 19.94%           |         243.37 |        118.25 | 137.58 | 167.21 |
|     19 | NFLX     |            2.16 |                5.99 |            3,883,557 |           1,798,913 |           -1,677,358 |         65.59 | 1.30%          | 11.99%          | 7.71%             | 5.12%             | -39.80%           | 15.97%           |         108.95 |         56.56 |  60.9  | 62.39  |
|     20 | ANT      |            2.03 |                3.51 |          139,650,201 |          68,680,166 |             -427,570 |        157.05 | 2.71%          | 21.54%          | 24.18%            | N/A               | -2.98%            | 112.66%          |         161.87 |         73.85 | 126.47 | N/A    |
|     21 | BABA     |            1.94 |                0.24 |            2,006,618 |           1,036,655 |              -88,220 |         85.29 | 0.20%          | 2.88%           | -0.75%            | -8.63%            | -52.90%           | 5.35%            |         181.1  |         80.96 |  85.94 | 93.35  |
|     22 | AVGO     |            1.9  |                3.16 |           14,314,239 |           7,527,612 |             -387,582 |        398.38 | -0.32%         | 13.84%          | 13.53%            | 17.82%            | -19.52%           | 43.30%           |         495    |        278    | 350.89 | 338.11 |
|     23 | IBIT     |            1.74 |                0.99 |            8,989,370 |           5,163,567 |              480,741 |         28.1  | 5.36%          | 9.47%           | -0.06%            | -22.68%           | -49.46%           | 16.99%           |          55.6  |         24.02 |  28.12 | 36.34  |
|     24 | TSM      |            1.64 |                0.04 |            4,170,785 |           2,544,368 |              215,075 |        348.11 | -0.50%         | 9.67%           | -0.06%            | -7.42%            | -28.59%           | 16.61%           |         487.47 |        298.52 | 348.32 | 376.00 |
|     25 | MRVL     |            1.53 |                3.36 |            4,154,047 |           2,720,735 |              -99,331 |        160.61 | -2.41%         | 7.68%           | 3.05%             | -6.50%            | -51.31%           | 127.20%          |         329.88 |         70.69 | 155.86 | 171.78 |
|     26 | AAPL     |            1.51 |               14.13 |           12,115,793 |           8,029,316 |              249,781 |        345.67 | 0.95%          | 5.49%           | 0.66%             | -0.01%            | -4.20%            | 42.01%           |         360.83 |        243.42 | 343.42 | 345.69 |
|     27 | CRWD     |            1.44 |                1.15 |            5,495,656 |           3,815,502 |             -244,605 |        259.64 | 1.00%          | 12.03%          | 6.08%             | 8.64%             | -9.53%            | 203.03%          |         286.99 |         85.68 | 244.77 | 238.98 |
|     28 | SPCX     |            1.08 |                0.92 |           12,424,819 |          11,508,343 |           -1,962,047 |        155.15 | 0.15%          | 3.95%           | 8.23%             | 9.58%             | -31.24%           | 48.00%           |         225.64 |        104.83 | 143.35 | 141.58 |
|     29 | CRWV     |            1.02 |                4.62 |            4,294,765 |           4,224,762 |             -309,068 |         57.05 | 2.35%          | 38.34%          | 17.08%            | 10.95%            | -58.73%           | 52.54%           |         138.25 |         37.4  |  48.73 | 51.42  |
|     30 | QQQ      |            0.78 |                0.36 |           91,834,079 |         118,397,457 |           -6,786,639 |        680.84 | 0.53%          | 8.67%           | 3.62%             | 1.19%             | -10.75%           | 22.54%           |         762.86 |        555.6  | 657.03 | 672.84 |
|     31 | SPY      |            0.71 |                2.6  |           99,263,965 |         140,499,195 |           17,733,478 |        740.23 | 0.79%          | 7.50%           | 2.46%             | 0.22%             | -5.30%            | 17.63%           |         781.62 |        629.28 | 722.45 | 738.61 |
|     32 | UNH      |            0.66 |                0.91 |            1,334,601 |           2,036,296 |               13,763 |        350.35 | 1.17%          | 3.73%           | -0.06%            | -6.92%            | -24.10%           | 36.87%           |         461.62 |        255.97 | 350.57 | 376.41 |
|     33 | SMH      |            0.64 |                0.01 |            5,364,948 |           8,351,571 |           -2,032,803 |        448.65 | -0.67%         | 9.54%           | 1.39%             | -5.94%            | -33.22%           | 24.67%           |         671.83 |        359.86 | 442.5  | 477.00 |
|     34 | XLF      |            0.26 |                3.55 |              122,864 |             479,182 |              -28,217 |         56.1  | 1.04%          | 6.23%           | 1.12%             | -0.24%            | -6.56%            | 17.68%           |          60.04 |         47.67 |  55.48 | 56.23  |
|     35 | ^VIX     |            0    |                1.74 |           25,437,694 |               2,558 |              330,304 |         14.82 | -5.48%         | -41.65%         | -28.62%           | -30.63%           | -62.98%           | 9.62%            |          40.03 |         13.52 |  20.76 | 21.36  |

## T2 — Premium Ratio Leaderboard (all strikes, call subtotal ≥ $1,000,000)

|   Rank | Ticker   |   Premium Ratio |   Call Volume |   Call Premium |   Put Volume |   Put Premium |
|-------:|:---------|----------------:|--------------:|---------------:|-------------:|--------------:|
|      1 | QCOM     |           24.1  |        19,220 |      5,743,996 |          452 |       238,373 |
|      2 | AAPL     |           14.13 |       128,922 |     53,891,863 |        3,010 |     3,814,420 |
|      3 | NET      |           12.55 |         1,509 |      7,425,822 |          768 |       591,745 |
|      4 | MSTR     |           12.16 |        83,049 |     67,629,778 |        8,275 |     5,562,177 |
|      5 | COIN     |           11.95 |        19,238 |     14,216,196 |        4,701 |     1,189,749 |
|      6 | SMCI     |           10.39 |        34,724 |      2,634,848 |        1,574 |       253,581 |
|      7 | AMZN     |            8.7  |        43,943 |     23,649,969 |        9,103 |     2,716,896 |
|      8 | NFLX     |            5.99 |        28,495 |      5,778,000 |        2,012 |       964,103 |
|      9 | CRWV     |            4.62 |         5,996 |      8,751,830 |        7,188 |     1,896,057 |
|     10 | ANT      |            3.51 |       117,324 |    160,734,343 |      119,157 |    45,838,798 |
|     11 | MRVL     |            3.36 |         2,723 |      4,138,072 |        3,020 |     1,233,166 |
|     12 | AVGO     |            3.16 |         1,847 |     11,635,159 |        7,847 |     3,678,166 |
|     13 | SPY      |            2.6  |     1,394,010 |    151,794,456 |      703,242 |    58,455,804 |
|     14 | ^VIX     |            1.74 |        79,212 |     12,688,363 |       54,552 |     7,309,326 |
|     15 | CRWD     |            1.15 |         2,331 |      2,480,577 |        2,495 |     2,150,613 |
|     16 | IBIT     |            0.99 |        74,713 |      5,797,884 |       19,456 |     5,835,823 |
|     17 | SPCX     |            0.92 |        21,630 |      7,238,505 |       32,969 |     7,891,052 |
|     18 | UNH      |            0.91 |           855 |      1,289,199 |          591 |     1,424,350 |
|     19 | IREN     |            0.73 |        38,651 |      2,198,686 |        3,347 |     2,998,430 |
|     20 | TSLA     |            0.66 |        28,381 |     16,988,643 |       71,491 |    25,833,041 |
|     21 | TLT      |            0.5  |        73,342 |      1,937,623 |        7,967 |     3,868,665 |
|     22 | GOOG     |            0.42 |        18,097 |      8,946,667 |        1,575 |    21,112,625 |
|     23 | INTC     |            0.39 |        30,460 |      3,875,212 |        2,300 |    10,029,000 |
|     24 | GOOGL    |            0.36 |        14,355 |     11,583,984 |        4,590 |    32,212,650 |
|     24 | QQQ      |            0.36 |        30,921 |     59,170,024 |      765,040 |   165,176,907 |
|     26 | SNDK     |            0.33 |        20,990 |     17,626,600 |        6,726 |    53,134,350 |
|     27 | NVDA     |            0.27 |       110,962 |     74,397,899 |       39,211 |   273,216,545 |
|     28 | BABA     |            0.24 |         5,317 |      1,416,380 |        1,632 |     5,793,534 |
|     29 | GLD      |            0.09 |         4,601 |      4,360,905 |        6,253 |    50,913,780 |
|     30 | TSM      |            0.04 |         1,148 |      1,553,815 |        3,912 |    41,696,390 |
|     31 | SMH      |            0.01 |         1,309 |      1,936,520 |        9,955 |   130,026,750 |

## T1 — Top 4 Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL270115C00300000  |         6,581 |     30,535,840 | AAPL270108P00360000  |        1,007 |     1,551,787 |
| AAPL     | AAPL261224C00345000  |       119,148 |     10,127,580 | AAPL261231P00355000  |        1,031 |     1,058,837 |
| AAPL     | AAPL270129C00305000  |         1,595 |      6,691,025 | AAPL270219P00330000  |          868 |       629,300 |
| AAPL     | AAPL270115C00305000  |         1,598 |      6,537,418 | AAPL261231P00400000  |          104 |       574,496 |
| AMZN     | AMZN261224C00260000  |         7,697 |     10,929,740 | AMZN270115P00325000  |          150 |       768,300 |
| AMZN     | AMZN261224C00267500  |         7,909 |      5,314,848 | AMZN270115P00275000  |        1,000 |       702,000 |
| AMZN     | AMZN261224C00270000  |         9,812 |      4,052,356 | AMZN261228P00272500  |        7,545 |       633,780 |
| AMZN     | AMZN261224C00272500  |        18,525 |      3,353,025 | AMZN270219P00275000  |          408 |       612,816 |
| ANT      | ANT270115C00140000   |        34,282 |     74,871,888 | ANT261224P00160000   |       59,366 |    18,581,558 |
| ANT      | ANT270219C00165000   |        35,847 |     52,695,090 | ANT261231P00160000   |       15,676 |    11,600,240 |
| ANT      | ANT261231C00160000   |        45,829 |     21,310,485 | ANT261231P00150000   |       28,050 |     8,106,450 |
| ANT      | ANT261231C00070000   |         1,366 |     11,856,880 | ANT261231P00155000   |       16,065 |     7,550,550 |
| ARM      | ARM261224C00160000   |           117 |        285,480 | ARM270115P00360000   |        3,250 |    56,875,000 |
| ARM      | ARM270129C00190000   |           173 |        216,250 | ARM270115P00420000   |          300 |     7,046,100 |
| ARM      | ARM270122C00210000   |           423 |        194,580 | ARM270115P00280000   |          600 |     5,683,200 |
| ARM      | ARM261224C00125000   |            17 |        103,037 | ARM270122P00185000   |          526 |       623,310 |
| AVGO     | AVGO270115C00125000  |           167 |      4,560,770 | AVGO270115P00380000  |        2,625 |     1,876,875 |
| AVGO     | AVGO270115C00360000  |           679 |      2,867,417 | AVGO270219P00380000  |          435 |       703,395 |
| AVGO     | AVGO270115C00330000  |           350 |      2,467,500 | AVGO261224P00400000  |        4,323 |       657,096 |
| AVGO     | AVGO270115C00380000  |           651 |      1,739,472 | AVGO261224P00407500  |          464 |       440,800 |
| BABA     | BABA270219C00095000  |         1,963 |        504,491 | BABA270115P00120000  |          601 |     2,046,405 |
| BABA     | BABA270219C00090000  |           883 |        357,615 | BABA270115P00130000  |          450 |     1,991,250 |
| BABA     | BABA270115C00085000  |           819 |        286,650 | BABA270115P00115000  |          400 |     1,166,000 |
| BABA     | BABA261231C00085000  |         1,652 |        267,624 | BABA261224P00118000  |          181 |       589,879 |
| COIN     | COIN261224C00088000  |         4,009 |      5,688,771 | COIN270219P00070000  |        3,146 |       566,280 |
| COIN     | COIN261224C00092000  |         4,090 |      4,008,200 | COIN261231P00100000  |          896 |       233,856 |
| COIN     | COIN261224C00096000  |         5,074 |      2,790,700 | COIN261224P00109000  |          283 |       208,005 |
| COIN     | COIN261231C00103000  |         6,065 |      1,728,525 | COIN270219P00085000  |          376 |       181,608 |
| CRWD     | CRWD261224C00105000  |            55 |        850,135 | CRWD270219P00230000  |        1,453 |     1,309,153 |
| CRWD     | CRWD261231C00260000  |         1,126 |        677,852 | CRWD270219P00220000  |          482 |       308,480 |
| CRWD     | CRWD261224C00115000  |            35 |        506,590 | CRWD270219P00250000  |          182 |       294,840 |
| CRWD     | CRWD261231C00265000  |         1,115 |        446,000 | CRWD261231P00260000  |          378 |       238,140 |
| CRWV     | CRWV261224C00042000  |         1,525 |      2,386,625 | CRWV270115P00070000  |          552 |       716,496 |
| CRWV     | CRWV270115C00042500  |         1,505 |      2,362,850 | CRWV261231P00055000  |        3,573 |       453,771 |
| CRWV     | CRWV261224C00044000  |         1,525 |      2,157,875 | CRWV270115P00050000  |        2,689 |       419,484 |
| CRWV     | CRWV270115C00045000  |         1,441 |      1,844,480 | CRWV270219P00060000  |          374 |       306,306 |
| GLD      | GLD270219C00345000   |         2,894 |      2,300,730 | GLD270115P00425000   |        2,700 |    25,015,500 |
| GLD      | GLD270219C00320000   |           480 |      1,022,400 | GLD270115P00400000   |        1,803 |    12,188,280 |
| GLD      | GLD261231C00330000   |         1,086 |        564,720 | GLD261231P00400000   |        1,500 |    10,147,500 |
| GLD      | GLD261228C00299000   |           141 |        473,055 | GLD270115P00475000   |          250 |     3,562,500 |
| GOOG     | GOOG261224C00272500  |         1,844 |      3,046,288 | GOOG270115P00480000  |          825 |    15,807,000 |
| GOOG     | GOOG261224C00277500  |         2,039 |      2,244,939 | GOOG270115P00360000  |          325 |     2,320,500 |
| GOOG     | GOOG270115C00300000  |         5,109 |      2,171,325 | GOOG270115P00355000  |          275 |     1,838,375 |
| GOOG     | GOOG261224C00287500  |         9,105 |      1,484,115 | GOOG270115P00365000  |          150 |     1,146,750 |
| GOOGL    | GOOGL270115C00300000 |         5,865 |      3,313,725 | GOOGL270115P00360000 |        2,225 |    14,885,250 |
| GOOGL    | GOOGL261224C00277500 |         1,881 |      2,996,433 | GOOGL270115P00370000 |        1,475 |    11,379,625 |
| GOOGL    | GOOGL270115C00295000 |         3,784 |      2,985,576 | GOOGL270115P00355000 |          765 |     4,731,525 |
| GOOGL    | GOOGL261224C00285000 |         2,825 |      2,288,250 | GOOGL270115P00390000 |          125 |     1,216,250 |
| HIMS     | HIMS261231C00013500  |        10,040 |        301,200 | HIMS270115P00020000  |          151 |       101,170 |
| IBIT     | IBIT261224C00026500  |        12,697 |      1,752,186 | IBIT270115P00035000  |        4,712 |     3,274,840 |
| IBIT     | IBIT261224C00027000  |        15,450 |      1,467,750 | IBIT270115P00043000  |          903 |     1,346,373 |
| IBIT     | IBIT261231C00029000  |        30,120 |      1,295,160 | IBIT270115P00027000  |        6,011 |       721,320 |
| IBIT     | IBIT270115C00030000  |        16,446 |      1,282,788 | IBIT261231P00027500  |        7,830 |       493,290 |
| INTC     | INTC270115C00060000  |         5,932 |      1,233,856 | INTC270115P00100000  |          900 |     3,843,000 |
| INTC     | INTC261231C00058000  |         8,061 |        959,259 | INTC270115P00105000  |          600 |     2,850,000 |
| INTC     | INTC261231C00059000  |        10,836 |        899,388 | INTC270115P00092500  |          500 |     1,755,000 |
| INTC     | INTC270115C00062500  |         5,631 |        782,709 | INTC270115P00110000  |          300 |     1,581,000 |
| IONQ     | IONQ270115C00030000  |         2,073 |        580,440 | IONQ270115P00120000  |           15 |       133,485 |
| IONQ     | IONQ261224C00022500  |           318 |        276,660 | IONQ270219P00030000  |          241 |        74,951 |
| IREN     | IREN261224C00013000  |        12,485 |        886,435 | IREN270115P00037000  |          602 |     1,411,088 |
| IREN     | IREN261231C00013000  |         4,392 |        452,376 | IREN270115P00040000  |          405 |     1,063,530 |
| IREN     | IREN261224C00012500  |         3,627 |        442,494 | IREN270115P00014000  |        2,247 |       325,815 |
| IREN     | IREN261224C00013500  |        18,147 |        417,381 | IREN270115P00035000  |           93 |       197,997 |
| MARA     | MARA261231C00005000  |        16,439 |        295,902 | MARA270108P00004500  |        1,120 |        20,160 |
| MARA     | MARA261224C00004500  |         7,139 |        292,699 | MARA261231P00005000  |          712 |        19,936 |
| MRVL     | MRVL261231C00140000  |           819 |      1,678,950 | MRVL261231P00162500  |          770 |       447,370 |
| MRVL     | MRVL261224C00145000  |           839 |      1,287,865 | MRVL261224P00162500  |        1,356 |       286,116 |
| MRVL     | MRVL270219C00170000  |           522 |        634,230 | MRVL270115P00160000  |          296 |       260,480 |
| MRVL     | MRVL270115C00160000  |           543 |        537,027 | MRVL261231P00160000  |          598 |       239,200 |
| MSTR     | MSTR261224C00020000  |         6,294 |     28,637,700 | MSTR270115P00095000  |          976 |     2,840,160 |
| MSTR     | MSTR261224C00060000  |        36,469 |     21,224,958 | MSTR261231P00064000  |        5,308 |     1,040,368 |
| MSTR     | MSTR261224C00055000  |         9,584 |     10,398,640 | MSTR270219P00080000  |          502 |       929,704 |
| MSTR     | MSTR261224C00063500  |        30,702 |      7,368,480 | MSTR270115P00065000  |        1,489 |       751,945 |
| NET      | NET270219C00380000   |           831 |      4,071,900 | NET270108P00370000   |          522 |       264,132 |
| NET      | NET261231C00210000   |            62 |      1,165,910 | NET261231P00400000   |          121 |       128,865 |
| NET      | NET261231C00205000   |            60 |      1,158,300 | NET270115P00400000   |           61 |       125,660 |
| NET      | NET270115C00400000   |           556 |      1,029,712 | NET270115P00380000   |           64 |        73,088 |
| NFLX     | NFLX270115C00060000  |         2,842 |      1,733,620 | NFLX270115P00090000  |          135 |       327,645 |
| NFLX     | NFLX261224C00060000  |         3,049 |      1,707,440 | NFLX270219P00110000  |           55 |       246,675 |
| NFLX     | NFLX261224C00062000  |         3,269 |      1,176,840 | NFLX270219P00062500  |          871 |       239,525 |
| NFLX     | NFLX261224C00065000  |        19,335 |      1,160,100 | NFLX270115P00065000  |          951 |       150,258 |
| NVDA     | NVDA261224C00100000  |        10,055 |     42,200,835 | NVDA270115P00200000  |       18,894 |   110,813,310 |
| NVDA     | NVDA261224C00138000  |        29,770 |     11,223,290 | NVDA270115P00220000  |        8,805 |    69,339,375 |
| NVDA     | NVDA261224C00140000  |        57,243 |     10,761,684 | NVDA270115P00230000  |        5,300 |    47,064,000 |
| NVDA     | NVDA270219C00150000  |        13,894 |     10,212,090 | NVDA270115P00215000  |        6,212 |    45,999,860 |
| QCOM     | QCOM261231C00165000  |        10,383 |      3,374,475 | QCOM261231P00165000  |          290 |        91,350 |
| QCOM     | QCOM261224C00162500  |         6,892 |      1,171,640 | QCOM261231P00175000  |           55 |        53,350 |
| QCOM     | QCOM261224C00160000  |         1,227 |        668,715 | QCOM270115P00165000  |           76 |        52,288 |
| QCOM     | QCOM261224C00157500  |           718 |        529,166 | QCOM270115P00175000  |           31 |        41,385 |
| QQQ      | QQQ270108C00650000   |         7,813 |     25,939,160 | QQQ261224P00682000   |      341,531 |    71,721,510 |
| QQQ      | QQQ261224C00661000   |         7,076 |     13,656,680 | QQQ261224P00683000   |      163,649 |    52,531,329 |
| QQQ      | QQQ270115C00685000   |        12,660 |     11,862,420 | QQQ261224P00681000   |      224,567 |    26,948,040 |
| QQQ      | QQQ270115C00665000   |         3,372 |      7,711,764 | QQQ261224P00684000   |       35,293 |    13,976,028 |
| RKLB     | RKLB261224C00035000  |           232 |        502,280 | RKLB261231P00060000  |          445 |       180,225 |
| SLV      | SLV270219C00042000   |         1,867 |        246,444 | SLV270115P00095000   |          560 |     3,175,200 |
| SLV      | SLV270219C00035000   |           454 |        208,840 | SLV270115P00050000   |          868 |     1,011,220 |
| SLV      | SLV270115C00033000   |           362 |        201,272 | SLV270115P00070000   |          300 |       954,000 |
| SLV      | SLV270115C00038000   |         1,113 |        199,227 | SLV270115P00090000   |          150 |       774,750 |
| SMCI     | SMCI261224C00026500  |        15,550 |      1,834,900 | SMCI270108P00028000  |          621 |        93,150 |
| SMCI     | SMCI261231C00029000  |        15,062 |        512,108 | SMCI270115P00034000  |          130 |        80,600 |
| SMCI     | SMCI261231C00028000  |         4,112 |        287,840 | SMCI270108P00027000  |          823 |        79,831 |
| SMH      | SMH270115C00460000   |           738 |        811,800 | SMH270115P00580000   |        5,455 |    71,187,750 |
| SMH      | SMH270115C00310000   |            32 |        457,920 | SMH270115P00595000   |        2,100 |    30,655,800 |
| SMH      | SMH270219C00500000   |           317 |        336,020 | SMH270115P00550000   |        1,500 |    14,595,000 |
| SMH      | SMH270219C00490000   |           222 |        330,780 | SMH270115P00600000   |          900 |    13,588,200 |
| SNDK     | SNDK270219C00080000  |         7,834 |     12,064,360 | SNDK270115P00206250  |        2,100 |    24,612,000 |
| SNDK     | SNDK270115C00090000  |         4,376 |      2,384,920 | SNDK270115P00175000  |        2,195 |    18,789,200 |
| SNDK     | SNDK261231C00090000  |         8,148 |      1,711,080 | SNDK270115P00112500  |        2,051 |     5,024,950 |
| SNDK     | SNDK270115C00065000  |           632 |      1,466,240 | SNDK270115P00212500  |          380 |     4,708,200 |
| SPCX     | SPCX261231C00155000  |         7,018 |      1,951,004 | SPCX261224P00157500  |       15,190 |     3,615,220 |
| SPCX     | SPCX261224C00152500  |         7,006 |      1,807,548 | SPCX270115P00150000  |        5,407 |     1,816,752 |
| SPCX     | SPCX270115C00160000  |         4,797 |      1,774,890 | SPCX261228P00155000  |       11,089 |     1,408,303 |
| SPCX     | SPCX261231C00150000  |         2,809 |      1,705,063 | SPCX270115P00160000  |        1,283 |     1,050,777 |
| SPY      | SPY261224C00738000   |       344,267 |     51,640,050 | SPY261224P00740000   |      510,941 |    27,079,873 |
| SPY      | SPY261224C00737000   |       172,523 |     41,750,566 | SPY261224P00741000   |       94,218 |    14,603,790 |
| SPY      | SPY261224C00739000   |       737,385 |     36,869,250 | SPY261228P00740000   |       44,582 |     8,693,490 |
| SPY      | SPY261228C00740000   |       139,835 |     21,534,590 | SPY261228P00739000   |       53,501 |     8,078,651 |
| TLT      | TLT261231C00080000   |        39,159 |        900,657 | TLT270115P00090000   |        1,456 |     1,498,224 |
| TLT      | TLT270115C00081000   |        11,221 |        381,514 | TLT270115P00082000   |        5,300 |     1,245,500 |
| TLT      | TLT261230C00080000   |        20,616 |        350,472 | TLT270115P00087000   |          911 |       665,941 |
| TLT      | TLT270219C00080000   |         2,346 |        304,980 | TLT270115P00095000   |          300 |       459,000 |
| TSLA     | TSLA261231C00395000  |        10,982 |      6,204,830 | TSLA270115P00450000  |        1,921 |    10,815,230 |
| TSLA     | TSLA261231C00400000  |        10,785 |      3,904,170 | TSLA261224P00395000  |       58,059 |     9,231,381 |
| TSLA     | TSLA261231C00392500  |         5,019 |      3,498,243 | TSLA261224P00397500  |        9,920 |     3,670,400 |
| TSLA     | TSLA270129C00395000  |         1,595 |      3,381,400 | TSLA270115P00395000  |        1,591 |     2,116,030 |
| TSM      | TSM270115C00350000   |           368 |        463,680 | TSM270115P00460000   |        1,350 |    14,796,000 |
| TSM      | TSM270219C00360000   |           245 |        401,800 | TSM270115P00450000   |        1,355 |    13,563,550 |
| TSM      | TSM270219C00380000   |           374 |        347,820 | TSM270115P00500000   |          600 |     9,015,000 |
| TSM      | TSM270219C00350000   |           161 |        340,515 | TSM270115P00420000   |          607 |     4,321,840 |
| UNH      | UNH270219C00350000   |           314 |        650,608 | UNH270115P00360000   |          283 |       472,610 |
| UNH      | UNH270115C00350000   |           239 |        311,895 | UNH261224P00510000   |           20 |       321,400 |
| UNH      | UNH270115C00360000   |           211 |        181,460 | UNH270115P00350000   |          268 |       318,920 |
| UNH      | UNH270219C00360000   |            91 |        145,236 | UNH261224P00505000   |           20 |       311,420 |
| WULF     | WULF270219C00011000  |         2,790 |        393,390 | WULF270219P00009000  |          750 |        50,250 |
| XLF      | XLF270115C00053000   |         2,819 |        947,184 | XLF270115P00055000   |        7,627 |       266,945 |
| ^VIX     | VIX270120C00019000   |        31,772 |      4,130,360 | VIX270120P00020000   |        9,980 |     2,405,180 |
| ^VIX     | VIX270120C00017500   |        20,091 |      3,656,562 | VIX270217P00019500   |        9,470 |     1,988,700 |
| ^VIX     | VIX270120C00018000   |        16,166 |      2,586,560 | VIX270120P00017500   |       23,328 |     1,726,272 |
| ^VIX     | VIX270217C00020000   |        11,183 |      2,314,881 | VIX270120P00018000   |       11,774 |     1,189,174 |

## T3 — Top 3 OTM Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL270115C00350000  |         3,050 |      1,479,250 | AAPL270219P00330000  |          868 |       629,300 |
| AAPL     | AAPL261231C00347500  |         5,125 |      1,132,625 | AAPL270115P00340000  |        1,471 |       573,690 |
| AAPL     | AAPL261231C00350000  |         7,723 |      1,096,666 | AAPL270115P00345000  |          841 |       496,190 |
| AMZN     | AMZN270219C00280000  |         1,658 |      2,188,560 | AMZN261228P00272500  |        7,545 |       633,780 |
| AMZN     | AMZN261231C00277500  |         9,364 |      1,732,340 | AMZN261231P00272500  |        2,537 |       606,343 |
| AMZN     | AMZN270115C00275000  |         2,159 |      1,532,890 | AMZN270219P00255000  |          777 |       559,440 |
| ANT      | ANT270219C00165000   |        35,847 |     52,695,090 | ANT261231P00150000   |       28,050 |     8,106,450 |
| ANT      | ANT261231C00160000   |        45,829 |     21,310,485 | ANT261231P00155000   |       16,065 |     7,550,550 |
| ANT      | ANT270115C00160000   |         7,293 |      7,212,777 | ANT270115P00150000   |        6,156 |     4,740,120 |
| AVGO     | AVGO270115C00400000  |         1,015 |      1,449,420 | AVGO270115P00380000  |        2,625 |     1,876,875 |
| AVGO     | AVGO270219C00410000  |           655 |      1,408,250 | AVGO270219P00380000  |          435 |       703,395 |
| AVGO     | AVGO261231C00400000  |         2,141 |      1,327,420 | AVGO261231P00380000  |        2,842 |       409,248 |
| BABA     | BABA270219C00095000  |         1,963 |        504,491 | BABA261231P00084000  |        3,130 |       259,790 |
| BABA     | BABA270219C00090000  |           883 |        357,615 | BABA270115P00085000  |          551 |       160,892 |
| COIN     | COIN261231C00103000  |         6,065 |      1,728,525 | COIN270219P00070000  |        3,146 |       566,280 |
| COIN     | COIN261231C00107000  |         5,414 |        812,100 | COIN261231P00100000  |          896 |       233,856 |
| COIN     | COIN261231C00105000  |         2,347 |        492,870 | COIN270219P00085000  |          376 |       181,608 |
| CRWD     | CRWD261231C00260000  |         1,126 |        677,852 | CRWD270219P00230000  |        1,453 |     1,309,153 |
| CRWD     | CRWD261231C00265000  |         1,115 |        446,000 | CRWD270219P00220000  |          482 |       308,480 |
| CRWD     | CRWD270115C00260000  |           339 |        434,259 | CRWD270219P00250000  |          182 |       294,840 |
| CRWV     | CRWV270115C00060000  |         2,286 |        720,090 | CRWV261231P00055000  |        3,573 |       453,771 |
| CRWV     | CRWV270219C00060000  |           881 |        537,410 | CRWV270115P00050000  |        2,689 |       419,484 |
| CRWV     | CRWV270122C00060000  |         1,110 |        427,350 | CRWV261231P00054000  |        2,987 |       286,752 |
| GLD      | GLD270219C00345000   |         2,894 |      2,300,730 | GLD270115P00320000   |        1,102 |       315,172 |
| GLD      | GLD270219C00335000   |           364 |        440,440 | GLD270115P00330000   |          226 |       138,312 |
| GLD      | GLD270129C00335000   |           357 |        335,580 | GLD270115P00332000   |          134 |        93,398 |
| GOOG     | GOOG270115C00300000  |         5,109 |      2,171,325 | GOOG270219P00280000  |          175 |       211,575 |
| GOOG     | GOOG270115C00295000  |         1,786 |      1,071,600 | GOOG270219P00260000  |          321 |       192,600 |
| GOOG     | GOOG261231C00290000  |         2,430 |        862,650 | GOOG261231P00285000  |          497 |       106,855 |
| GOOGL    | GOOGL270115C00300000 |         5,865 |      3,313,725 | GOOGL270115P00290000 |          530 |       357,750 |
| GOOGL    | GOOGL270115C00295000 |         3,784 |      2,985,576 | GOOGL270115P00275000 |        1,097 |       252,310 |
| GOOGL    | GOOGL261231C00295000 |         6,033 |      1,900,395 | GOOGL270219P00290000 |          151 |       225,745 |
| HIMS     | HIMS261231C00013500  |        10,040 |        301,200 | HIMS261231P00013000  |          955 |        26,740 |
| IBIT     | IBIT261231C00029000  |        30,120 |      1,295,160 | IBIT270115P00027000  |        6,011 |       721,320 |
| IBIT     | IBIT270115C00030000  |        16,446 |      1,282,788 | IBIT261231P00027500  |        7,830 |       493,290 |
| IBIT     | IBIT270219C00030000  |         3,546 |        645,372 | IBIT270115P00028000  |        2,197 |       353,717 |
| INTC     | INTC270115C00060000  |         5,932 |      1,233,856 | INTC270219P00055000  |          793 |       377,468 |
| INTC     | INTC261231C00058000  |         8,061 |        959,259 | INTC270115P00055000  |        1,268 |       287,836 |
| INTC     | INTC261231C00059000  |        10,836 |        899,388 | INTC270219P00052500  |          651 |       234,360 |
| IREN     | IREN270219C00015000  |         1,972 |        388,484 | IREN270219P00012000  |          898 |       132,006 |
| IREN     | IREN261231C00014000  |         7,300 |        379,600 | IREN261231P00013500  |        2,249 |       116,948 |
| IREN     | IREN270115C00014000  |         3,043 |        371,246 | IREN261231P00013000  |        3,473 |       111,136 |
| MARA     | MARA261231C00005000  |        16,439 |        295,902 | MARA270108P00004500  |        1,120 |        20,160 |
| MRVL     | MRVL270219C00170000  |           522 |        634,230 | MRVL270115P00160000  |          296 |       260,480 |
| MRVL     | MRVL270115C00180000  |         1,638 |        466,830 | MRVL261231P00160000  |          598 |       239,200 |
| MRVL     | MRVL261231C00165000  |         1,290 |        337,980 | MRVL270219P00140000  |          220 |       155,100 |
| MSTR     | MSTR261231C00067000  |        22,948 |      5,346,884 | MSTR261231P00064000  |        5,308 |     1,040,368 |
| MSTR     | MSTR261231C00071000  |        34,407 |      4,025,619 | MSTR270115P00065000  |        1,489 |       751,945 |
| MSTR     | MSTR261231C00066000  |        14,053 |      3,934,840 | MSTR270115P00060000  |        2,252 |       657,584 |
| NET      | NET270115C00400000   |           556 |      1,029,712 | NET270108P00370000   |          522 |       264,132 |
| NET      | NET270115C00420000   |           340 |        365,500 | NET270115P00380000   |           64 |        73,088 |
| NET      | NET270115C00440000   |           463 |        254,650 | NET261231P00395000   |           72 |        57,528 |
| NFLX     | NFLX261231C00066000  |         9,351 |        682,623 | NFLX270219P00062500  |          871 |       239,525 |
| NFLX     | NFLX270219C00070000  |         1,237 |        333,990 | NFLX270115P00065000  |          951 |       150,258 |
| NVDA     | NVDA270219C00150000  |        13,894 |     10,212,090 | NVDA270219P00130000  |       22,746 |    12,078,126 |
| NVDA     | NVDA261231C00145000  |        50,164 |      9,079,684 | NVDA270219P00140000  |        5,616 |     5,110,560 |
| NVDA     | NVDA261228C00143000  |        54,727 |      5,636,881 | NVDA270115P00140000  |        6,410 |     3,461,400 |
| QCOM     | QCOM261231C00165000  |        10,383 |      3,374,475 | QCOM261231P00162500  |          137 |        34,387 |
| QCOM     | QCOM270108C00165000  |           745 |        416,455 | QCOM261231P00160000  |          159 |        24,804 |
| QQQ      | QQQ270115C00685000   |        12,660 |     11,862,420 | QQQ270122P00675000   |        7,954 |     7,747,196 |
| QQQ      | QQQ270115C00690000   |        11,012 |      7,598,280 | QQQ261231P00680000   |       13,474 |     6,790,896 |
| QQQ      | QQQ261228C00682000   |        45,432 |      6,451,344 | QQQ261228P00680000   |       25,907 |     6,114,052 |
| SMCI     | SMCI261231C00029000  |        15,062 |        512,108 | SMCI270108P00027000  |          823 |        79,831 |
| SMCI     | SMCI261231C00028000  |         4,112 |        287,840 | SMCI261231P00027500  |          743 |        59,440 |
| SMH      | SMH270115C00460000   |           738 |        811,800 | SMH270115P00445000   |        1,106 |     1,653,470 |
| SMH      | SMH270219C00500000   |           317 |        336,020 | SMH270115P00420000   |          970 |       657,660 |
| SMH      | SMH270219C00490000   |           222 |        330,780 | SMH270219P00395000   |          630 |       647,010 |
| SNDK     | SNDK270115C00090000  |         4,376 |      2,384,920 | SNDK261231P00085000  |        2,625 |       532,875 |
| SNDK     | SNDK261231C00090000  |         8,148 |      1,711,080 | SNDK270115P00080000  |        1,345 |       453,265 |
| SNDK     | SNDK270115C00088750  |         1,333 |        813,130 | SNDK270115P00085000  |          557 |       297,995 |
| SPCX     | SPCX270115C00160000  |         4,797 |      1,774,890 | SPCX270115P00150000  |        5,407 |     1,816,752 |
| SPCX     | SPCX261231C00160000  |        12,838 |      1,270,962 | SPCX261228P00155000  |       11,089 |     1,408,303 |
| SPCX     | SPCX270219C00160000  |         1,147 |      1,057,534 | SPCX270129P00155000  |        1,291 |       957,922 |
| SPY      | SPY261228C00741000   |        94,174 |     10,547,488 | SPY261224P00740000   |      510,941 |    27,079,873 |
| SPY      | SPY270115C00755000   |        36,592 |      8,891,856 | SPY261228P00740000   |       44,582 |     8,693,490 |
| SPY      | SPY270108C00750000   |        34,359 |      7,593,339 | SPY261228P00739000   |       53,501 |     8,078,651 |
| TLT      | TLT261231C00080000   |        39,159 |        900,657 | TLT270115P00079000   |        2,754 |       112,914 |
| TLT      | TLT270115C00081000   |        11,221 |        381,514 | TLT270219P00079000   |        1,117 |       106,115 |
| TLT      | TLT261230C00080000   |        20,616 |        350,472 | TLT270122P00079000   |          625 |        30,000 |
| TSLA     | TSLA261231C00395000  |        10,982 |      6,204,830 | TSLA261231P00390000  |        4,282 |     2,033,950 |
| TSLA     | TSLA261231C00400000  |        10,785 |      3,904,170 | TSLA261228P00392500  |        5,570 |     1,470,480 |
| TSLA     | TSLA270129C00395000  |         1,595 |      3,381,400 | TSLA261231P00385000  |        3,555 |     1,091,385 |
| TSM      | TSM270115C00350000   |           368 |        463,680 | TSM270115P00330000   |          556 |       319,144 |
| TSM      | TSM270219C00360000   |           245 |        401,800 | TSM261231P00340000   |          891 |       237,897 |
| TSM      | TSM270219C00380000   |           374 |        347,820 | TSM270219P00300000   |          412 |       195,288 |
| UNH      | UNH270115C00360000   |           211 |        181,460 | UNH270115P00350000   |          268 |       318,920 |
| UNH      | UNH270219C00360000   |            91 |        145,236 | UNH270219P00330000   |          248 |       253,456 |
| UNH      | UNH270122C00380000   |           302 |        120,800 | UNH270115P00340000   |          348 |       251,604 |
| WULF     | WULF270219C00011000  |         2,790 |        393,390 | WULF270219P00009000  |          750 |        50,250 |
| XLF      | XLF270122C00057000   |         1,015 |         51,765 | XLF270115P00055000   |        7,627 |       266,945 |
| ^VIX     | VIX270120C00019000   |        31,772 |      4,130,360 | VIXW261230P00014500  |          401 |           802 |
| ^VIX     | VIX270120C00017500   |        20,091 |      3,656,562 | VIXW270106P00014500  |          217 |           651 |
| ^VIX     | VIX270120C00018000   |        16,166 |      2,586,560 | VIX270217P00014500   |          116 |           580 |

*premium = volume × lastPrice × 100 · OTM = calls strike>spot, puts strike<spot · T4 uses the cleaned chain: ≥2 DTE, OTM only, leveraged ETFs folded into their underlying, ^VIX ratio inverted · Net Signed Premium = bought calls/sold puts minus sold calls/bought puts, side from lastPrice vs bid/ask (prints outside the closing quote are not signed) · generated by options-flow-pipeline*

---

**Data quality:** requested: 56 · fetched: 56 · failed: 0 · gated: 10 · coverage: 68% quoted · 90% OI · stale volume: 20,541 contracts (50% of premium) dropped · run: scheduled 17:23 ET 12-24 · started 16:17 ET 12-24 (-1h06m)

_Signal check (full history, 2026-06-18 to 2026-12-17, single stocks): IC = average nightly rank correlation between a score and the following move. The interval is a block bootstrap over the overlapping windows; "separate windows" counts non-overlapping ones, the real sample size. A score whose IC flips sign between rising and falling baskets (both sides ±0.03 or more) is tracking market exposure. Describes the past; not a price forecast._

| Score                     | Horizon     | IC    | 95% interval   | Separate windows   | Rising baskets   | Falling baskets   | Sign flips            |
|:--------------------------|:------------|:------|:---------------|:-------------------|:-----------------|:------------------|:----------------------|
| Composite (strength rank) | 5 sessions  | -0.03 | -0.10 to +0.06 | 24                 | -0.05            | -0.01             | no                    |
| Trend                     | 5 sessions  | -0.00 | -0.10 to +0.10 | 24                 | -0.02            | +0.01             | no                    |
| Flow                      | 5 sessions  | -0.01 | -0.06 to +0.04 | 24                 | -0.06            | +0.02             | no                    |
| Rank v2 (shadow)          | 5 sessions  | +0.07 | +0.00 to +0.14 | 22                 | +0.07            | +0.06             | no                    |
| Composite (strength rank) | 10 sessions | -0.00 | -0.08 to +0.09 | 11                 | +0.01            | -0.01             | no                    |
| Trend                     | 10 sessions | +0.01 | -0.12 to +0.15 | 11                 | +0.07            | -0.02             | no                    |
| Flow                      | 10 sessions | +0.02 | -0.06 to +0.10 | 11                 | -0.04            | +0.05             | yes (market exposure) |
| Rank v2 (shadow)          | 10 sessions | +0.07 | -0.02 to +0.17 | 10                 | +0.14            | +0.03             | no                    |

_Rank v2 was designed on this same history, so its row above is in-sample. Out of sample (sessions after 2026-12-22, 5-session IC): none resolved yet; the promotion rule needs 30+ with a positive average._