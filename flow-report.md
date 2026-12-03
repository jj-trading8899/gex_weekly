# Options Flow Report (v1.3) — 2026-12-03

**Run stats:** 52/52 tickers fetched · 0 failed · 51,256 contracts

## Market Regime

**risk-on · contango (VIX/VIX3M=0.91, DoD +0.00) · negative gamma (moves amplified) · elevated vol · choppy/rangebound — momentum tilted**

`Vol: ELEVATED · Trend: CHOP · Risk: RISK_ON · Gamma: NEGATIVE (held; raw POSITIVE) · SPY GEX: $620M`

_Pipeline knobs: mom×0.85 · conviction≥0.80_

## Master Scoreboard (all tickers by composite)

| Rank   | Ticker   | Composite   | Trend%   | Mom%   | Flow%   | Rot%   | Conviction   | ΔRank   |
|:-------|:---------|:------------|:---------|:-------|:--------|:-------|:-------------|:--------|
| 1      | XLV      | 100.0       | 100      | 88     | N/A     | 93     | CONFIRMED    | 0       |
| 2      | XLP      | 98.4        | 98       | 88     | N/A     | 92     | CONFIRMED    | 0       |
| 3      | XLE      | 96.7        | 97       | 90     | N/A     | 87     | CONFIRMED    | 0       |
| 4      | XLB      | 93.4        | 93       | 77     | N/A     | 83     | NEUTRAL      | +5      |
| 5      | BIL      | 90.2        | 90       | 77     | N/A     | 75     | NEUTRAL      | +1      |
| 6      | TSLA     | 80.8        | 87       | 60     | 76      | 91     | NEUTRAL      | +4      |
| 7      | XLY      | 80.3        | 80       | 67     | N/A     | 82     | NEUTRAL      | -3      |
| 8      | XLRE     | 77.0        | 77       | 69     | N/A     | 79     | NEUTRAL      | -3      |
| 9      | XLI      | 75.4        | 75       | 72     | N/A     | 75     | NEUTRAL      | +2      |
| 10     | AMZN     | 72.6        | 79       | 64     | 67      | 84     | NEUTRAL      | -3      |
| 11     | SNDK     | 71.9        | 84       | 76     | 62      | 75     | NEUTRAL      | +4      |
| 12     | XLK      | 70.5        | 70       | 76     | N/A     | 62     | NEUTRAL      | +1      |
| 13     | RIOT     | 70.1        | 69       | 52     | 71      | 83     | NEUTRAL      | -5      |
| 14     | IONQ     | 67.4        | 41       | 39     | 90      | 43     | NEUTRAL      | +11     |
| 15     | IWM      | 67.2        | 67       | 68     | N/A     | 66     | NEUTRAL      | -3      |
| 16     | INTC     | 67.2        | 62       | 71     | 71      | 47     | NEUTRAL      | +7      |
| 17     | TLT      | 66.1        | 59       | 51     | 72      | 61     | NEUTRAL      | -3      |
| 18     | AAPL     | 63.9        | 95       | 75     | 37      | 95     | NEUTRAL      | +2      |
| 19     | MRVL     | 60.0        | 85       | 71     | 39      | 80     | NEUTRAL      | -2      |
| 20     | SMH      | 58.7        | 66       | 77     | 53      | 57     | NEUTRAL      | +28     |
| 21     | QCOM     | 58.3        | 61       | 48     | 56      | 69     | NEUTRAL      | -5      |
| 22     | QBTS     | 58.2        | 16       | 15     | 94      | 19     | CONFLICT     | -1      |
| 23     | AI       | 58.1        | 31       | 36     | 81      | 25     | CONFLICT     | +10     |
| 24     | HYG      | 57.4        | 57       | 49     | N/A     | 63     | NEUTRAL      | -2      |
| 25     | XLC      | 55.7        | 56       | 54     | N/A     | 58     | NEUTRAL      | -6      |
| 26     | EOSE     | 55.2        | 5        | 7      | 98      | 8      | CONFLICT     | +4      |
| 27     | GOOGL    | 55.1        | 43       | 37     | 66      | 46     | NEUTRAL      | -9      |
| 28     | HIMS     | 53.2        | 23       | 33     | 79      | 20     | CONFLICT     | +22     |
| 29     | LQD      | 52.5        | 52       | 43     | N/A     | 63     | NEUTRAL      | +9      |
| 30     | TSM      | 52.1        | 72       | 78     | 35      | 64     | NEUTRAL      | +10     |
| 31     | UNH      | 51.6        | 92       | 82     | 18      | 73     | CONFLICT     | -7      |
| 32     | CPER     | 50.8        | 51       | 59     | N/A     | 46     | NEUTRAL      | +3      |
| 33     | OPEN     | 50.2        | 2        | 1      | 91      | 1      | CONFLICT     | +28     |
| 34     | SPY      | 50.0        | 74       | 70     | 30      | 75     | CONFLICT     | -6      |
| 35     | NVDA     | 49.9        | 46       | 63     | 53      | 34     | NEUTRAL      | -9      |
| 36     | NFLX     | 49.3        | 21       | 15     | 73      | 29     | CONFLICT     | +18     |
| 37     | QQQ      | 48.5        | 64       | 68     | 35      | 62     | NEUTRAL      | +5      |
| 38     | WULF     | 48.3        | 34       | 38     | 60      | 39     | NEUTRAL      | +17     |
| 39     | SLV      | 47.7        | 25       | 24     | 67      | 29     | CONFLICT     | +14     |
| 40     | RGTI     | 47.2        | 30       | 27     | 62      | 30     | NEUTRAL      | -3      |
| 41     | XLF      | 43.7        | 89       | 73     | 6       | 79     | CONFLICT     | +2      |
| 42     | CRWV     | 43.6        | 28       | 34     | 57      | 23     | NEUTRAL      | +15     |
| 43     | AVGO     | 42.1        | 48       | 47     | 37      | 55     | NEUTRAL      | -4      |
| 44     | XLU      | 41.1        | 82       | 70     | 6       | 79     | CONFLICT     | +1      |
| 45     | GLD      | 40.9        | 39       | 39     | 42      | 42     | NEUTRAL      | -13     |
| 46     | RKLB     | 40.7        | 54       | 58     | 29      | 52     | NEUTRAL      | -17     |
| 47     | SMCI     | 39.5        | 44       | 50     | 35      | 34     | NEUTRAL      | +9      |
| 48     | GOOG     | 39.5        | 36       | 33     | 42      | 45     | NEUTRAL      | -14     |
| 49     | SMR      | 39.1        | 3        | 6      | 69      | 3      | CONFLICT     | -3      |
| 50     | OKLO     | 38.9        | 7        | 8      | 66      | 12     | CONFLICT     | -3      |
| 51     | CIFR     | 37.4        | 10       | 15     | 61      | 7      | NEUTRAL      | -7      |
| 52     | BABA     | 35.5        | 26       | 21     | 43      | 34     | NEUTRAL      | -1      |
| 53     | ARM      | 34.7        | 49       | 57     | 22      | 47     | NEUTRAL      | -17     |
| 54     | ETHA     | 33.0        | 38       | 50     | 29      | 30     | NEUTRAL      | +4      |
| 55     | IBIT     | 32.7        | 33       | 48     | 33      | 28     | NEUTRAL      | -14     |
| 56     | IREN     | 31.5        | 8        | 17     | 51      | 5      | NEUTRAL      | +3      |
| 57     | CLSK     | 29.4        | 11       | 15     | 45      | 10     | NEUTRAL      | -26     |
| 58     | MSTR     | 28.0        | 20       | 33     | 35      | 11     | NEUTRAL      | -9      |
| 59     | COIN     | 25.7        | 18       | 22     | 32      | 14     | NEUTRAL      | -7      |
| 60     | MARA     | 15.7        | 15       | 19     | 17      | 15     | NEUTRAL      | -33     |
| 61     | HIVE     | 7.2         | 13       | 15     | 2       | 14     | NEUTRAL      | -1      |
| N/A    | AAPX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| N/A    | NVDU     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| N/A    | NVDX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| N/A    | TSLL     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| N/A    | ^GSPC    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| N/A    | ^SKEW    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| N/A    | ^VIX     | N/A         | N/A      | N/A    | 5       | N/A    | INSUFFICIENT | ·       |
| N/A    | ^VIX3M   | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| N/A    | ^VVIX    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |

## Sector Rotation / Relative Strength (top 15)

| Ticker   |   RS Rating |   Rel Str 63d | RS New-High   | Dual-Mom   |
|:---------|------------:|--------------:|:--------------|:-----------|
| SNDK     |          99 |         -43.8 | No            | above cash |
| MRVL     |          97 |         -18.5 | No            | above cash |
| AAPL     |          96 |           9.9 | No            | above cash |
| XLV      |          94 |           9.9 | No            | above cash |
| XLE      |          92 |           2   | No            | above cash |
| XLP      |          91 |          12.4 | No            | above cash |
| RIOT     |          89 |           0.7 | No            | above cash |
| TSLA     |          88 |          17   | No            | below cash |
| AMZN     |          86 |           4.1 | No            | above cash |
| XLB      |          84 |           3.8 | No            | above cash |
| XLF      |          83 |           1.2 | No            | above cash |
| XLY      |          81 |           8.1 | No            | below cash |
| UNH      |          79 |          -4.8 | No            | above cash |
| XLRE     |          78 |           4.2 | No            | above cash |
| XLU      |          76 |           8.7 | No            | above cash |

## Option Skew — Extremes (top/bottom 8)

_Board-wide: protection demand in its usual range across the board (typical name z -0.5 vs its own norm; 5 of 31 names at z +1 or more, 8 at −1 or less). Hedging arrows are measured net of this move._

| Ticker   | Group    | Tilt             |   Skew25 (vol pts) | 90-110   |   ATM IV % |   Skew/IV | Hedging            |    z | Flow        | Positioning   |
|:---------|:---------|:-----------------|-------------------:|:---------|-----------:|----------:|:-------------------|-----:|:------------|:--------------|
| SPY      | top 8    | put-skewed       |                5.1 | 11.7     |       14.5 |      0.35 | steady →           | -0.4 | Neutral +3  |               |
| IBIT     | top 8    | put-skewed       |               21.3 | 16.4     |       73   |      0.29 | hedging building ↑ |  4.1 | Neutral +9  |               |
| QQQ      | top 8    | put-skewed       |                6.4 | 12.5     |       23   |      0.28 | steady →           |  0.1 | Neutral -4  |               |
| MSTR     | top 8    | put-skewed       |               22.6 | 12.5     |      109.2 |      0.21 | hedging building ↑ |  2.2 | Neutral -5  |               |
| AAPL     | top 8    | put-skewed       |                4.1 | 8.3      |       22.4 |      0.18 | steady →           | -0.2 | Neutral +5  |               |
| ETHA     | top 8    | put-skewed       |               10.7 | 8.7      |       71.5 |      0.15 | hedging building ↑ |  2.4 | Neutral -8  |               |
| COIN     | top 8    | put-skewed       |               11.4 | 9.2      |       86.4 |      0.13 | hedging building ↑ |  1.9 | Neutral +0  |               |
| WULF     | top 8    | put-skewed       |               10.8 | 8.4      |       94   |      0.12 | hedging building ↑ |  1.5 | Neutral +14 |               |
| RGTI     | bottom 8 | call-skewed      |               -6.7 | -4.6     |      108.4 |     -0.06 | steady →           |  0.7 | Neutral -19 |               |
| TLT      | bottom 8 | call-skewed      |               -0.2 | N/A      |       11.9 |     -0.02 | steady →           |  0.7 | Neutral +1  |               |
| SLV      | bottom 8 | least put-skewed |                0.3 | 1.4      |       46.6 |      0.01 | hedging easing ↓   | -1.6 | Neutral +8  |               |
| BABA     | bottom 8 | least put-skewed |                0.5 | N/A      |       43.4 |      0.01 | steady →           |  0.2 | Neutral -5  |               |
| GLD      | bottom 8 | least put-skewed |                0.5 | 1.7      |       26.3 |      0.02 | hedging easing ↓   | -1.2 | Neutral +10 |               |
| IREN     | bottom 8 | least put-skewed |                2.3 | 2.6      |      117.5 |      0.02 | hedging easing ↓   | -1.1 | Neutral -5  |               |
| GOOGL    | bottom 8 | put-skewed       |                1.1 | 3.4      |       33.9 |      0.03 | steady →           | -0.6 | Neutral +6  |               |
| UNH      | bottom 8 | put-skewed       |                1.4 | 4.8      |       34.4 |      0.04 | hedging easing ↓   | -1.6 | Bull +24    | speculative   |

_31 of 52 tickers had a fittable smile. Skew25 = how much more an out-of-the-money put costs than the matching out-of-the-money call, in vol points, at a constant 30-day tenor, re-derived from bid/ask mids (Yahoo's own IV field is not used). Positive = puts richer, the normal state — so read the *ranking*, not the level. Tilt is by sign: call-skewed = Skew/IV below 0; least put-skewed = 0 to 0.02; put-skewed above. Hedging = tonight's Skew/IV against the name's own previous 20 sessions (z = standard deviations from that average), net of the typical name's move tonight (the Board-wide line above): building when z is at least +1, easing at −1 or below, else steady; n/a until 10 prior sessions exist. It describes protection demand, not a price forecast._

## Mega-Cap Tech Skew

| Ticker   |   Skew25 (vol pts) |   90-110 |   ATM IV % |   Skew/IV | Rank     | Read           | Hedging   |    z | Flow        | Positioning   |
|:---------|-------------------:|---------:|-----------:|----------:|:---------|:---------------|:----------|-----:|:------------|:--------------|
| NVDA     |                3.3 |      3.8 |       53.6 |      0.06 | 16 of 31 | put-skewed     | steady →  | -0.5 | Neutral +18 |               |
| AAPL     |                4.1 |      8.3 |       22.4 |      0.18 | 5 of 31  | steep put skew | steady →  | -0.2 | Neutral +5  |               |
| AMZN     |                3.1 |      5.4 |       33.4 |      0.09 | 11 of 31 | put-skewed     | steady →  | -0.8 | Neutral -10 |               |
| GOOGL    |                1.1 |      3.4 |       33.9 |      0.03 | 25 of 31 | put-skewed     | steady →  | -0.6 | Neutral +6  |               |
| TSLA     |                3.5 |      4.5 |       44.4 |      0.08 | 13 of 31 | put-skewed     | steady →  | -0.8 | Neutral +2  |               |
| AVGO     |                5.3 |      5.2 |       54.6 |      0.1  | 10 of 31 | put-skewed     | steady →  |  0.2 | Neutral -6  |               |

_Mega-cap tech: 6 of 6 fitted · median Skew/IV 0.09 vs 0.06 for the other names · richer downside protection than the rest of the board · steepest: AAPL · flattest: GOOGL._

_Flow = premium-weighted flow score: 100 × (bought calls + sold puts − sold calls − bought puts) ÷ total out-of-the-money premium, sides estimated from the last trade against bid/ask (a last trade outside the closing quote is left unsigned); Bull at +20 or more, Bear at −20 or less. Positioning: defensive = hedging building with Bear flow; speculative = hedging easing with Bull flow; blank otherwise. Positioning describes what is being hedged and flowed tonight. It is not a price forecast._

## Stretch & Reversal Watch (experimental)

| Watch             | Tonight                                                                           | Backtest (before live)                                       | Live since 2026-11-06                      |
|:------------------|:----------------------------------------------------------------------------------|:-------------------------------------------------------------|:-------------------------------------------|
| hedging unwinding | UNH (z -1.6), SLV (z -1.6)                                                        | 194 flags · +1.6% vs avg name · 59% beat it                  | 8 flags · -3.7% vs avg name · 38% beat it  |
| stretched up      | RGTI (+58%), QBTS (+56%), IONQ (+54%), EOSE (+44%), CIFR (+34%)                   | 595 flags · -1.5% vs avg name · 41% beat it                  | 65 flags · -2.1% vs avg name · 46% beat it |
| washed out        | IBIT (-13%)                                                                       | 118 flags · -0.1% vs avg name · 57% beat it (no edge so far) | 17 flags · +2.0% vs avg name · 65% beat it |
| puts closing      | SMR (99% puts), CRWV (98% puts), UNH (90% puts), BABA (81% puts), AAPL (81% puts) | 819 flags · +0.7% vs avg name · 55% beat it (to 2026-11-16)  | none resolved yet (counts from 2026-11-16) |

_Experimental, not proven. Hedging unwinding = tonight's Skew/IV at z -1.5 or lower against the name's own norm, net of the board (as the Hedging column): protection being sold off. Stretched up = price up 5% or more over the last 5 sessions. Washed out = down 5% or more with hedging at z +2 or more on its own norm. Puts closing = the fifth of names where puts made up most of the out-of-the-money positions closed in the previous session (volume matched against the drop in open interest): protection taken off. The record columns score each past flag 5 sessions later against the average name that night (prices from the option chains' implied forwards). The backtest is in-sample: the thresholds were picked on that same history, so it flatters the flags; the live column counts only flags raised since this block was added and is the one that matters. If the live record does not hold up, the block goes. Not a price forecast._

---

# Flow Detail

## T4 — OTM Flow Summary (ranked by OTM Call/Put premium ratio)

|   Rank | Ticker   |   Premium Ratio |   Premium Ratio All |   Total Call Premium |   Total Put Premium |   Net Signed Premium |   Close Price | 1-Day Return   | 1-Week Return   | % Close to MA20   | % Close to MA50   | % Close to High   | % Close to Low   |   52 Week High |   52 Week Low |   MA20 |   MA50 |
|-------:|:---------|----------------:|--------------------:|---------------------:|--------------------:|---------------------:|--------------:|:---------------|:----------------|:------------------|:------------------|:------------------|:-----------------|---------------:|--------------:|-------:|-------:|
|      1 | QBTS     |           10.63 |               10.24 |            3,901,482 |             366,917 |             -109,928 |         10.64 | 13.43%         | 45.55%          | 21.21%            | -8.22%            | -67.15%           | 75.14%           |          32.39 |          6.07 |   8.78 |  11.59 |
|      2 | IONQ     |            7.25 |                6.3  |           10,837,288 |           1,495,084 |              143,171 |         34.64 | 20.32%         | 48.41%          | 25.23%            | 5.54%             | -52.97%           | 70.81%           |          73.65 |         20.28 |  27.66 |  32.82 |
|      3 | TLT      |            5.66 |                0.84 |            4,660,625 |             823,677 |               53,227 |         79.87 | 0.09%          | -2.23%          | -1.11%            | -0.21%            | -12.10%           | 4.50%            |          90.86 |         76.43 |  80.77 |  80.04 |
|      4 | NFLX     |            4.08 |                0.02 |            4,313,931 |           1,057,860 |           -1,159,350 |         59.78 | -0.70%         | 2.89%           | -2.07%            | -8.07%            | -45.13%           | 5.69%            |         108.95 |         56.56 |  61.04 |  65.03 |
|      5 | TSLA     |            4.03 |                2.8  |          162,795,167 |          40,366,211 |            4,039,907 |        424.76 | 0.04%          | 10.20%          | 9.76%             | 11.30%            | -14.85%           | 42.83%           |         498.83 |        297.38 | 386.99 | 381.62 |
|      6 | SLV      |            3.83 |                0.03 |            8,883,244 |           2,320,425 |              865,014 |         41.53 | 3.18%          | 6.73%           | -0.94%            | -13.24%           | -62.19%           | 20.45%           |         109.83 |         34.48 |  41.93 |  47.87 |
|      7 | GOOGL    |            3.62 |                3.81 |           19,145,622 |           5,284,199 |            1,485,035 |        291.71 | 0.03%          | 3.41%           | 2.30%             | -6.65%            | -28.61%           | 11.03%           |         408.61 |        262.73 | 285.14 | 312.49 |
|      8 | AMZN     |            3.45 |                2.55 |           29,242,318 |           8,471,872 |           -3,812,529 |        258.78 | -1.41%         | 1.33%           | -0.35%            | 1.21%             | -9.90%            | 32.03%           |         287.2  |        196    | 259.69 | 255.7  |
|      9 | RIOT     |            3.37 |                9.03 |            4,269,480 |           1,268,677 |             -103,237 |         20.41 | -1.45%         | 19.01%          | 15.06%            | 20.44%            | -32.68%           | 77.48%           |          30.32 |         11.5  |  17.74 |  16.95 |
|     10 | INTC     |            3.34 |                0.04 |           19,754,040 |           5,920,381 |           -2,860,621 |         63.06 | 4.23%          | 5.70%           | 9.35%             | -23.13%           | -55.70%           | 80.43%           |         142.35 |         34.95 |  57.67 |  82.04 |
|     11 | CIFR     |            3.15 |                2.28 |            1,354,842 |             430,776 |              -13,406 |          7.39 | 4.97%          | 19.19%          | 14.99%            | -22.31%           | -75.48%           | 51.12%           |          30.14 |          4.89 |   6.43 |   9.51 |
|     12 | QCOM     |            3.03 |                0.01 |            2,112,126 |             696,003 |             -154,992 |        169.03 | 1.46%          | 2.21%           | 0.75%             | -2.99%            | -34.97%           | 38.56%           |         259.92 |        121.99 | 167.78 | 174.24 |
|     13 | IREN     |            2.59 |                1.82 |            3,976,352 |           1,533,375 |             -264,065 |         16.3  | 0.25%          | 11.34%          | -1.29%            | -37.72%           | -76.95%           | 43.70%           |          70.71 |         11.34 |  16.51 |  26.17 |
|     14 | RGTI     |            2.34 |                5.72 |            1,973,776 |             843,328 |             -539,655 |         12.03 | 16.12%         | 48.61%          | 25.22%            | 1.99%             | -60.17%           | 75.11%           |          30.2  |          6.87 |   9.61 |  11.8  |
|     15 | SNDK     |            2.3  |                0.21 |           54,459,243 |          23,706,550 |           -2,975,932 |        101.12 | 12.27%         | 15.29%          | 4.01%             | -31.90%           | -65.64%           | 326.49%          |         294.3  |         23.71 |  97.22 | 148.48 |
|     16 | CRWV     |            2.21 |                1.52 |           17,493,873 |           7,913,654 |             -338,804 |         54.62 | 4.82%          | 13.01%          | 12.19%            | -12.34%           | -60.49%           | 46.04%           |         138.25 |         37.4  |  48.68 |  62.31 |
|     17 | SMH      |            2.2  |                0.27 |           29,428,475 |          13,373,986 |           -8,409,681 |        469.17 | 3.02%          | 1.95%           | 2.02%             | -11.14%           | -30.17%           | 38.78%           |         671.83 |        338.06 | 459.88 | 527.96 |
|     18 | GOOG     |            2.19 |                2.54 |            8,328,650 |           3,806,933 |              696,559 |        287.74 | -0.26%         | 2.94%           | 1.81%             | -7.06%            | -28.86%           | 10.38%           |         404.47 |        260.69 | 282.62 | 309.6  |
|     19 | NVDA     |            2.13 |                0.27 |          141,011,385 |          66,223,466 |           36,504,838 |        150.57 | -0.76%         | -8.77%          | -5.43%            | -23.35%           | -38.13%           | 20.94%           |         243.37 |        124.5  | 159.22 | 196.43 |
|     20 | BABA     |            2.02 |                0    |            2,155,459 |           1,069,315 |             -170,984 |         87.26 | -1.11%         | 1.42%           | -5.19%            | -13.17%           | -51.82%           | 7.78%            |         181.1  |         80.96 |  92.04 | 100.5  |
|     21 | TSM      |            2    |               10.89 |            8,365,591 |           4,185,135 |           -1,881,130 |        376.05 | 1.47%          | 3.42%           | 1.68%             | -8.50%            | -22.86%           | 36.71%           |         487.47 |        275.08 | 369.83 | 410.96 |
|     22 | GLD      |            1.99 |                0.13 |           35,059,676 |          17,610,269 |            5,071,399 |        342.82 | 2.21%          | 2.94%           | -1.18%            | -6.01%            | -32.74%           | 9.19%            |         509.7  |        313.96 | 346.92 | 364.73 |
|     23 | AVGO     |            1.79 |                2.94 |           24,484,537 |          13,656,303 |           -2,150,843 |        344.08 | 1.09%          | 9.74%           | 5.03%             | 1.78%             | -30.49%           | 23.77%           |         495    |        278    | 327.59 | 338.07 |
|     24 | MRVL     |            1.77 |                0.51 |           16,354,281 |           9,240,047 |             -165,585 |        161.45 | 4.89%          | 11.54%          | 9.98%             | -21.16%           | -51.06%           | 128.39%          |         329.88 |         70.69 | 146.79 | 204.79 |
|     25 | ETHA     |            1.46 |                1.21 |            3,036,522 |           2,078,985 |             -399,526 |         36.45 | -3.55%         | -6.51%          | -12.31%           | -27.67%           | -53.43%           | 5.42%            |          78.27 |         34.58 |  41.57 |  50.4  |
|     26 | AAPL     |            1.3  |                1.26 |           29,405,548 |          22,674,973 |            2,466,716 |        346.85 | -1.17%         | -0.64%          | -1.21%            | 0.68%             | -3.87%            | 42.49%           |         360.83 |        243.42 | 351.08 | 344.5  |
|     27 | RKLB     |            1.23 |                0.02 |            2,654,715 |           2,150,564 |              590,577 |         60.13 | 2.68%          | 21.16%          | 9.43%             | 1.66%             | -60.18%           | 42.76%           |         151    |         42.12 |  54.95 |  59.15 |
|     28 | COIN     |            1.02 |                0.01 |           13,186,539 |          12,891,023 |              -53,304 |         97.38 | -9.92%         | -10.48%         | -16.47%           | -35.37%           | -65.80%           | 2.63%            |         284.74 |         94.88 | 116.57 | 150.68 |
|     29 | MSTR     |            0.86 |                0.34 |           54,728,330 |          63,501,506 |           -6,139,569 |         70.96 | -15.49%        | -15.92%         | -27.24%           | -44.67%           | -64.23%           | 2.37%            |         198.4  |         69.32 |  97.52 | 128.24 |
|     30 | QQQ      |            0.75 |                0.78 |          184,797,252 |         246,594,153 |          -19,265,199 |        672.16 | 0.89%          | 3.25%           | 1.93%             | -3.98%            | -11.89%           | 20.98%           |         762.86 |        555.6  | 659.4  | 700.03 |
|     31 | IBIT     |            0.74 |                0.18 |           30,835,439 |          41,580,074 |            6,847,882 |         29.67 | -12.01%        | -14.30%         | -19.23%           | -30.33%           | -46.64%           | 2.74%            |          55.6  |         28.88 |  36.73 |  42.59 |
|     32 | MARA     |            0.71 |                0.58 |            1,109,485 |           1,572,242 |              -66,318 |          5.82 | -8.92%         | 4.30%           | -7.01%            | -26.48%           | -64.58%           | 18.29%           |          16.43 |          4.92 |   6.26 |   7.92 |
|     33 | SPY      |            0.52 |                5.9  |           93,753,106 |         181,714,216 |            7,560,131 |        739.18 | 0.04%          | 2.34%           | 0.66%             | -2.05%            | -5.43%            | 17.46%           |         781.62 |        629.28 | 734.33 | 754.68 |
|     34 | ARM      |            0.43 |                0.01 |            4,914,959 |          11,532,364 |            2,236,391 |        179.63 | 3.34%          | 1.68%           | 1.23%             | -19.10%           | -60.32%           | 79.59%           |         452.7  |        100.02 | 177.45 | 222.05 |
|     35 | UNH      |            0.38 |                0.29 |            3,008,200 |           7,861,601 |            2,555,886 |        362.97 | 1.04%          | 8.00%           | -2.34%            | -5.62%            | -21.37%           | 41.80%           |         461.62 |        255.97 | 371.68 | 384.6  |
|     36 | ^VIX     |            0.16 |                1.29 |           41,283,729 |           6,501,040 |              707,335 |         18.46 | 0.44%          | -29.97%         | -21.06%           | -6.72%            | -53.88%           | 37.97%           |          40.03 |         13.38 |  23.39 |  19.79 |
|     37 | XLF      |            0.05 |                0.08 |              912,887 |          20,277,747 |           -2,271,689 |         56.6  | -1.07%         | 1.71%           | -0.81%            | 1.08%             | -5.73%            | 18.73%           |          60.04 |         47.67 |  57.06 |  55.99 |

## T2 — Premium Ratio Leaderboard (all strikes, call subtotal ≥ $1,000,000)

|   Rank | Ticker   |   Premium Ratio |   Call Volume |   Call Premium |   Put Volume |   Put Premium |
|-------:|:---------|----------------:|--------------:|---------------:|-------------:|--------------:|
|      1 | TSM      |           10.89 |         6,290 |     26,856,696 |        1,159 |     2,466,712 |
|      2 | QBTS     |           10.24 |        42,728 |      3,687,576 |        3,058 |       359,949 |
|      3 | RIOT     |            9.03 |       142,847 |      9,579,489 |        8,477 |     1,061,235 |
|      4 | IONQ     |            6.3  |        38,026 |      8,966,070 |        4,179 |     1,423,464 |
|      5 | SPY      |            5.9  |     1,261,663 |    300,887,848 |      369,272 |    51,004,937 |
|      6 | RGTI     |            5.72 |        23,918 |      3,507,515 |        4,591 |       612,748 |
|      7 | GOOGL    |            3.81 |        12,316 |     12,431,600 |        9,725 |     3,262,247 |
|      8 | AVGO     |            2.94 |         9,843 |     27,913,750 |        3,358 |     9,503,980 |
|      9 | TSLA     |            2.8  |       113,333 |     91,645,147 |       62,241 |    32,689,939 |
|     10 | AMZN     |            2.55 |        57,017 |     18,127,268 |       36,890 |     7,109,235 |
|     11 | GOOG     |            2.54 |         9,740 |      5,148,994 |        5,077 |     2,028,393 |
|     12 | IREN     |            1.82 |        12,557 |      2,311,734 |       11,871 |     1,271,761 |
|     13 | CRWV     |            1.52 |        34,667 |      9,904,400 |       26,562 |     6,536,988 |
|     14 | ^VIX     |            1.29 |       291,484 |     23,569,430 |      123,345 |    18,270,847 |
|     15 | AAPL     |            1.26 |       134,626 |     28,985,607 |       16,704 |    23,012,810 |
|     16 | ETHA     |            1.21 |        10,845 |      2,116,755 |        1,027 |     1,745,522 |
|     17 | TLT      |            0.84 |        40,276 |      2,897,921 |       21,164 |     3,435,292 |
|     18 | QQQ      |            0.78 |       602,277 |    187,578,291 |       38,807 |   239,332,217 |
|     19 | MRVL     |            0.51 |        17,149 |     12,135,991 |        2,728 |    23,837,949 |
|     20 | MSTR     |            0.34 |       112,085 |     26,037,397 |        9,065 |    77,141,485 |
|     21 | UNH      |            0.29 |         2,297 |      1,677,904 |        6,310 |     5,713,160 |
|     22 | SMCI     |            0.28 |         8,193 |      1,037,358 |        8,360 |     3,664,436 |
|     23 | NVDA     |            0.27 |       542,542 |    111,487,745 |       49,182 |   416,954,425 |
|     23 | SMH      |            0.27 |         9,790 |     16,023,204 |        3,917 |    59,779,557 |
|     25 | SNDK     |            0.21 |       110,152 |     53,372,110 |       21,712 |   248,827,930 |
|     26 | IBIT     |            0.18 |        73,440 |     10,349,530 |       68,746 |    56,479,230 |
|     27 | GLD      |            0.13 |        26,321 |     25,581,500 |       21,726 |   202,191,656 |
|     28 | XLF      |            0.08 |        10,487 |      1,373,209 |      245,497 |    16,522,768 |
|     29 | INTC     |            0.04 |        45,980 |     11,197,771 |       59,140 |   256,683,545 |
|     30 | SLV      |            0.03 |        24,436 |      3,850,819 |       27,844 |   122,388,770 |
|     31 | NFLX     |            0.02 |        27,469 |      2,411,483 |       45,555 |   120,184,650 |
|     31 | RKLB     |            0.02 |         3,805 |      2,361,321 |       18,011 |   127,412,500 |
|     33 | ARM      |            0.01 |         7,687 |      4,338,407 |       20,801 |   383,942,640 |
|     33 | COIN     |            0.01 |        13,073 |      4,335,017 |       22,276 |   297,505,980 |
|     35 | BABA     |            0    |        11,915 |      1,071,596 |       86,145 |   339,239,771 |

## T1 — Top 4 Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL261204C00345000  |        29,097 |      9,020,070 | AAPL261204P00362500  |        4,567 |     7,238,695 |
| AAPL     | AAPL261218C00260000  |         1,011 |      8,782,557 | AAPL261204P00360000  |        4,648 |     6,172,544 |
| AAPL     | AAPL261204C00347500  |        44,471 |      7,159,831 | AAPL270115P00355000  |        3,446 |     4,810,616 |
| AAPL     | AAPL261204C00350000  |        60,047 |      4,023,149 | AAPL270115P00350000  |        4,043 |     4,790,955 |
| AI       | AI261218C00008500    |        10,830 |        108,300 | AI261204P00011000    |          683 |       252,710 |
| AMZN     | AMZN261204C00260000  |        35,276 |      6,102,748 | AMZN261204P00260000  |       10,725 |     2,949,375 |
| AMZN     | AMZN261204C00257500  |        16,661 |      4,998,300 | AMZN261204P00257500  |       10,201 |     1,642,361 |
| AMZN     | AMZN270115C00260000  |         3,301 |      3,895,180 | AMZN261218P00262500  |        1,345 |     1,260,265 |
| AMZN     | AMZN270115C00250000  |         1,779 |      3,131,040 | AMZN261204P00255000  |       14,619 |     1,257,234 |
| ARM      | ARM261211C00187500   |         2,136 |      1,275,192 | ARM270115P00360000   |       14,559 |   263,517,900 |
| ARM      | ARM261204C00175000   |         2,284 |      1,244,780 | ARM270115P00420000   |        3,420 |    82,678,500 |
| ARM      | ARM261204C00180000   |         2,532 |        962,160 | ARM261218P00310000   |        2,280 |    30,039,000 |
| ARM      | ARM261204C00167500   |           735 |        856,275 | ARM261218P00320000   |          542 |     7,707,240 |
| AVGO     | AVGO270115C00200000  |         1,227 |     17,852,850 | AVGO261218P00350000  |        1,556 |     3,485,440 |
| AVGO     | AVGO270115C00380000  |         3,182 |      3,643,390 | AVGO261218P00370000  |          600 |     2,250,000 |
| AVGO     | AVGO261218C00340000  |         1,661 |      3,587,760 | AVGO261231P00350000  |          800 |     2,052,000 |
| AVGO     | AVGO261204C00340000  |         3,773 |      2,829,750 | AVGO261218P00380000  |          402 |     1,716,540 |
| BABA     | BABA270115C00095000  |         1,483 |        364,818 | BABA270115P00140000  |       18,952 |    99,403,240 |
| BABA     | BABA270115C00100000  |         1,752 |        248,784 | BABA270115P00130000  |       20,513 |    88,144,361 |
| BABA     | BABA261211C00090000  |         1,938 |        242,250 | BABA261218P00120000  |       26,890 |    87,849,630 |
| BABA     | BABA261218C00100000  |         6,742 |        215,744 | BABA270115P00120000  |       19,790 |    63,842,540 |
| CIFR     | CIFR261204C00006000  |         2,575 |        370,800 | CIFR261224P00007000  |        4,005 |       288,360 |
| CIFR     | CIFR261224C00008000  |         4,359 |        278,976 | CIFR261218P00006000  |        2,384 |        69,136 |
| CIFR     | CIFR261218C00007500  |         3,045 |        255,780 | CIFR261211P00008000  |          424 |        39,432 |
| COIN     | COIN261211C00100000  |         2,957 |      1,271,510 | COIN270115P00250000  |        8,300 |   127,031,500 |
| COIN     | COIN261218C00100000  |         1,929 |      1,170,903 | COIN270115P00230000  |        8,984 |   119,217,680 |
| COIN     | COIN261204C00100000  |         7,254 |        950,274 | COIN270115P00210000  |        2,280 |    25,764,000 |
| COIN     | COIN270115C00100000  |           933 |        942,330 | COIN261218P00190000  |        2,712 |    25,492,800 |
| CRWV     | CRWV270115C00070000  |        22,892 |      5,494,080 | CRWV261204P00056000  |        9,546 |     2,252,856 |
| CRWV     | CRWV261218C00055000  |         3,643 |      1,639,350 | CRWV270115P00045000  |        6,118 |     1,768,102 |
| CRWV     | CRWV261204C00053000  |         6,331 |      1,481,454 | CRWV261204P00055000  |        8,834 |     1,545,950 |
| CRWV     | CRWV261218C00050000  |         1,801 |      1,289,516 | CRWV261218P00055000  |        2,064 |       970,080 |
| ETHA     | ETHA270115C00040000  |         8,085 |      1,608,915 | ETHA261218P00053000  |          647 |     1,052,022 |
| ETHA     | ETHA261211C00036000  |         2,760 |        507,840 | ETHA261218P00055000  |          380 |       693,500 |
| GLD      | GLD270115C00350000   |        12,143 |     11,608,708 | GLD270115P00425000   |       11,082 |    91,127,286 |
| GLD      | GLD261218C00325000   |         3,125 |      6,590,625 | GLD261218P00430000   |        5,790 |    50,604,600 |
| GLD      | GLD261218C00350000   |         7,723 |      4,085,467 | GLD270115P00500000   |        1,976 |    31,003,440 |
| GLD      | GLD261218C00340000   |         3,330 |      3,296,700 | GLD261218P00445000   |        2,878 |    29,456,330 |
| GOOG     | GOOG270115C00300000  |         3,363 |      2,888,817 | GOOG270115P00285000  |          686 |       758,030 |
| GOOG     | GOOG261204C00290000  |         6,122 |        948,910 | GOOG261218P00275000  |        2,037 |       702,765 |
| GOOG     | GOOG261218C00250000  |           207 |        790,947 | GOOG261204P00285000  |        2,292 |       297,960 |
| GOOG     | GOOG270115C00180000  |            48 |        520,320 | GOOG270115P00330000  |           62 |       269,638 |
| GOOGL    | GOOGL270115C00300000 |         3,487 |      3,622,993 | GOOGL261204P00290000 |        7,404 |     1,243,872 |
| GOOGL    | GOOGL261204C00287500 |         6,362 |      3,314,602 | GOOGL270115P00295000 |          691 |     1,012,315 |
| GOOGL    | GOOGL261218C00270000 |         1,228 |      2,873,520 | GOOGL261218P00290000 |          680 |       521,560 |
| GOOGL    | GOOGL261204C00270000 |         1,239 |      2,620,485 | GOOGL270115P00270000 |          950 |       484,500 |
| HIMS     | HIMS261211C00015000  |         4,862 |        461,890 | HIMS270115P00080000  |        8,098 |    52,272,590 |
| HIMS     | HIMS261204C00015000  |         2,176 |        115,328 | HIMS270115P00105000  |        5,283 |    47,309,265 |
| HIMS     | HIMS270115C00016000  |           672 |         94,080 | HIMS270115P00040000  |       13,623 |    33,444,465 |
| HIMS     | HIMS261211C00016000  |         1,807 |         84,929 | HIMS261218P00040000  |        1,617 |     3,977,820 |
| IBIT     | IBIT270115C00030000  |        13,538 |      3,452,190 | IBIT261218P00050000  |       14,240 |    28,907,200 |
| IBIT     | IBIT261218C00030000  |        15,921 |      2,738,412 | IBIT261218P00045000  |        7,933 |    12,177,155 |
| IBIT     | IBIT270115C00035000  |        28,146 |      2,195,388 | IBIT270115P00030000  |       27,286 |     7,776,510 |
| IBIT     | IBIT261218C00031000  |        15,835 |      1,963,540 | IBIT261218P00033000  |       19,287 |     7,618,365 |
| INTC     | INTC261204C00058000  |         7,400 |      3,589,000 | INTC261218P00100000  |       20,857 |    79,360,885 |
| INTC     | INTC261204C00063000  |        20,859 |      2,586,516 | INTC270115P00105000  |       17,316 |    74,025,900 |
| INTC     | INTC270115C00065000  |         5,226 |      2,560,740 | INTC270115P00110000  |       14,818 |    70,830,040 |
| INTC     | INTC261211C00065000  |        12,495 |      2,461,515 | INTC270115P00115000  |        6,149 |    32,466,720 |
| IONQ     | IONQ261218C00031000  |         6,203 |      3,194,545 | IONQ270115P00040000  |          504 |       408,240 |
| IONQ     | IONQ270115C00040000  |         8,772 |      2,280,720 | IONQ261204P00042000  |          453 |       360,588 |
| IONQ     | IONQ261218C00035000  |         6,920 |      1,958,360 | IONQ261211P00033000  |        2,266 |       353,496 |
| IONQ     | IONQ261204C00035000  |        16,131 |      1,532,445 | IONQ261218P00035000  |          956 |       301,140 |
| IREN     | IREN270115C00017000  |         3,130 |        748,070 | IREN261204P00017000  |        3,557 |       345,029 |
| IREN     | IREN270115C00014000  |         2,010 |        743,700 | IREN261204P00047000  |          104 |       315,640 |
| IREN     | IREN270115C00020000  |         3,200 |        432,000 | IREN261204P00016000  |        8,107 |       308,066 |
| IREN     | IREN261211C00017000  |         4,217 |        387,964 | IREN261204P00046000  |          103 |       303,026 |
| MARA     | MARA270115C00007000  |        13,101 |        510,939 | MARA270115P00005000  |       17,724 |       726,684 |
| MARA     | MARA261204C00006000  |        20,025 |        180,225 | MARA261218P00005500  |       10,125 |       374,625 |
| MARA     | MARA261211C00006000  |         4,196 |        130,076 | MARA261204P00006000  |       10,616 |       307,864 |
| MRVL     | MRVL261204C00150000  |         3,567 |      4,102,050 | MRVL270115P00280000  |        1,204 |    13,955,564 |
| MRVL     | MRVL261204C00160000  |         8,172 |      3,334,176 | MRVL261218P00250000  |          553 |     4,918,935 |
| MRVL     | MRVL261204C00155000  |         3,557 |      2,596,610 | MRVL270115P00200000  |          831 |     3,448,650 |
| MRVL     | MRVL261211C00155000  |         1,853 |      2,103,155 | MRVL261218P00270000  |          140 |     1,514,800 |
| MSTR     | MSTR261211C00075000  |        33,939 |     12,557,430 | MSTR261218P00140000  |        4,807 |    33,480,755 |
| MSTR     | MSTR261211C00080000  |        41,871 |      8,457,942 | MSTR270115P00160000  |        2,490 |    22,180,920 |
| MSTR     | MSTR270115C00100000  |        11,525 |      2,547,025 | MSTR261218P00160000  |        1,302 |    11,698,470 |
| MSTR     | MSTR261204C00075000  |        24,750 |      2,475,000 | MSTR261218P00280000  |          466 |     9,781,340 |
| NFLX     | NFLX261204C00060000  |        16,561 |        662,440 | NFLX270115P00100000  |       11,205 |    45,940,500 |
| NFLX     | NFLX270115C00041000  |           329 |        605,689 | NFLX261218P00075000  |       17,028 |    27,074,520 |
| NFLX     | NFLX261204C00059000  |         6,006 |        594,594 | NFLX270115P00084000  |        9,540 |    23,706,900 |
| NFLX     | NFLX261211C00060000  |         4,573 |        548,760 | NFLX270115P00090000  |        7,782 |    23,462,730 |
| NVDA     | NVDA261204C00150000  |       196,686 |     54,678,708 | NVDA261218P00230000  |       18,409 |   148,376,540 |
| NVDA     | NVDA261204C00152500  |       132,833 |     22,847,276 | NVDA270115P00245000  |       10,692 |   102,162,060 |
| NVDA     | NVDA261204C00155000  |       176,817 |     18,212,151 | NVDA270115P00230000  |       10,784 |    86,972,960 |
| NVDA     | NVDA270115C00170000  |        36,206 |     15,749,610 | NVDA270115P00235000  |        9,297 |    79,442,865 |
| OKLO     | OKLO270115C00022500  |           621 |        175,743 | OKLO270115P00075000  |          180 |       923,400 |
| OKLO     | OKLO261218C00018500  |           302 |        141,034 | OKLO270115P00060000  |          180 |       653,400 |
| QBTS     | QBTS270115C00012000  |        18,074 |      1,915,844 | QBTS261218P00010000  |        1,590 |       108,120 |
| QBTS     | QBTS270115C00011000  |         5,777 |        814,557 | QBTS261204P00021000  |           99 |       103,455 |
| QBTS     | QBTS261231C00010000  |         3,882 |        582,300 | QBTS261211P00011000  |          745 |        75,990 |
| QBTS     | QBTS261204C00011000  |        14,995 |        374,875 | QBTS270115P00010000  |          624 |        72,384 |
| QCOM     | QCOM261218C00170000  |           370 |        259,000 | QCOM270115P00250000  |        6,986 |    57,879,010 |
| QCOM     | QCOM261204C00170000  |         1,296 |        238,464 | QCOM261218P00240000  |        5,742 |    41,830,470 |
| QCOM     | QCOM261231C00170000  |           256 |        198,400 | QCOM261218P00250000  |        2,752 |    22,814,080 |
| QCOM     | QCOM261204C00167500  |           539 |        185,955 | QCOM270115P00260000  |        1,505 |    13,981,450 |
| QQQ      | QQQ261203C00670000   |       277,178 |     59,038,914 | QQQ261218P00735000   |       11,003 |    67,261,339 |
| QQQ      | QQQ261203C00668000   |       112,299 |     47,502,477 | QQQ261204P00720000   |       12,901 |    60,776,611 |
| QQQ      | QQQ261203C00667000   |        84,892 |     41,257,512 | QQQ261218P00745000   |        7,910 |    56,406,210 |
| QQQ      | QQQ261203C00669000   |       127,908 |     39,779,388 | QQQ261218P00750000   |        6,993 |    54,888,057 |
| RGTI     | RGTI270115C00012000  |         9,697 |      1,580,611 | RGTI261218P00012000  |        2,221 |       262,078 |
| RGTI     | RGTI261204C00010000  |         3,978 |        779,688 | RGTI270115P00012000  |          842 |       131,352 |
| RGTI     | RGTI261204C00011000  |         5,435 |        608,720 | RGTI270115P00011000  |        1,218 |       129,108 |
| RGTI     | RGTI261218C00012000  |         4,808 |        538,496 | RGTI270115P00014000  |          310 |        90,210 |
| RIOT     | RIOT261204C00018000  |        20,128 |      5,032,000 | RIOT270115P00018000  |        3,517 |       457,210 |
| RIOT     | RIOT261211C00021000  |        27,116 |      2,142,164 | RIOT261218P00020000  |        2,653 |       331,625 |
| RIOT     | RIOT261211C00023000  |        51,614 |      1,393,578 | RIOT261211P00020000  |        1,719 |       151,272 |
| RIOT     | RIOT261204C00021000  |        43,989 |      1,011,747 | RIOT270115P00020000  |          588 |       121,128 |
| RKLB     | RKLB270115C00055000  |           852 |        771,060 | RKLB270115P00165000  |        7,040 |    73,356,800 |
| RKLB     | RKLB270115C00060000  |           971 |        621,440 | RKLB261218P00110000  |        9,190 |    45,214,800 |
| RKLB     | RKLB261218C00060000  |         1,187 |        490,231 | RKLB261218P00100000  |        1,169 |     4,605,860 |
| RKLB     | RKLB261231C00059000  |           795 |        478,590 | RKLB270115P00130000  |          612 |     4,235,040 |
| SLV      | SLV270115C00045000   |         9,628 |      1,376,804 | SLV270115P00095000   |       12,538 |    66,827,540 |
| SLV      | SLV270115C00030000   |           798 |        941,640 | SLV270115P00070000   |       10,074 |    28,660,530 |
| SLV      | SLV270115C00040000   |         2,345 |        832,475 | SLV270115P00090000   |        3,618 |    17,474,940 |
| SLV      | SLV261218C00045000   |        11,665 |        699,900 | SLV270115P00100000   |        1,614 |     9,425,760 |
| SMCI     | SMCI270115C00010000  |           200 |        315,000 | SMCI261218P00050000  |          902 |     2,095,346 |
| SMCI     | SMCI261204C00025000  |         2,424 |        273,912 | SMCI261218P00044000  |          438 |       748,980 |
| SMCI     | SMCI261204C00024500  |         1,621 |        243,150 | SMCI261218P00047000  |          222 |       446,220 |
| SMCI     | SMCI261204C00026000  |         3,948 |        205,296 | SMCI261204P00026000  |        6,798 |       373,890 |
| SMH      | SMH270115C00475000   |         2,658 |      6,732,714 | SMH261218P00635000   |        2,327 |    38,514,177 |
| SMH      | SMH261218C00475000   |         3,212 |      5,460,400 | SMH261218P00600000   |          620 |     8,363,800 |
| SMH      | SMH261218C00500000   |         3,037 |      2,125,900 | SMH261218P00595000   |          610 |     7,672,580 |
| SMH      | SMH270115C00490000   |           883 |      1,704,190 | SMH261218P00615000   |          360 |     5,229,000 |
| SMR      | SMR261211C00004000   |           544 |         10,336 | SMR270115P00017000   |          410 |       543,660 |
| SMR      | SMR261204C00004000   |         1,260 |          8,820 | SMR270115P00011000   |          480 |       345,600 |
| SNDK     | SNDK261204C00100000  |        50,981 |     18,353,160 | SNDK261218P00225000  |        9,328 |   115,480,640 |
| SNDK     | SNDK261218C00100000  |        13,161 |     12,502,950 | SNDK261218P00212500  |        8,483 |    93,397,830 |
| SNDK     | SNDK261211C00100000  |        16,875 |     12,318,750 | SNDK261218P00193750  |        2,740 |    25,947,800 |
| SNDK     | SNDK261211C00110000  |        29,135 |     10,197,250 | SNDK261218P00220000  |        1,161 |    14,001,660 |
| SPY      | SPY261203C00736000   |       253,614 |     83,439,006 | SPY261203P00740000   |      215,031 |    14,837,139 |
| SPY      | SPY261203C00735000   |       170,427 |     74,476,599 | SPY261204P00739000   |       54,029 |    12,534,728 |
| SPY      | SPY261203C00738000   |       541,649 |     73,122,615 | SPY261204P00738000   |       64,002 |    12,480,390 |
| SPY      | SPY261203C00737000   |       295,973 |     69,849,628 | SPY261210P00730000   |       36,210 |    11,152,680 |
| TLT      | TLT270115C00080000   |        12,901 |      1,651,328 | TLT261204P00082500   |        5,728 |     1,449,184 |
| TLT      | TLT261218C00080000   |         7,666 |        590,282 | TLT261204P00081500   |        5,536 |       847,008 |
| TLT      | TLT261231C00080000   |         3,523 |        348,777 | TLT270115P00080000   |        4,260 |       575,100 |
| TLT      | TLT261218C00082000   |        16,186 |        307,534 | TLT261218P00080000   |        5,640 |       564,000 |
| TSLA     | TSLA261231C00440000  |        21,973 |     32,102,553 | TSLA261204P00425000  |       23,698 |    13,389,370 |
| TSLA     | TSLA261204C00425000  |        40,237 |     22,130,350 | TSLA261204P00420000  |       21,876 |     7,656,600 |
| TSLA     | TSLA261218C00180000  |           831 |     20,312,964 | TSLA261204P00422500  |       13,080 |     5,951,400 |
| TSLA     | TSLA261204C00430000  |        50,292 |     17,099,280 | TSLA261204P00440000  |        3,587 |     5,692,569 |
| TSLL     | TSLL261224C00009500  |         1,289 |        333,851 | TSLL261204P00012000  |        3,084 |       107,940 |
| TSLL     | TSLL261204C00009500  |         1,342 |        332,816 | TSLL261204P00011500  |        2,619 |        39,285 |
| TSLL     | TSLL261204C00010000  |         1,330 |        252,700 | TSLL261218P00015000  |          111 |        34,965 |
| TSM      | TSM261204C00330000   |         2,024 |      9,310,400 | TSM270115P00430000   |          181 |       991,880 |
| TSM      | TSM261218C00330000   |         2,020 |      9,150,600 | TSM270115P00380000   |          308 |       762,916 |
| TSM      | TSM261204C00340000   |         1,219 |      4,374,991 | TSM261211P00365000   |          553 |       370,510 |
| TSM      | TSM261218C00340000   |         1,027 |      4,020,705 | TSM261218P00400000   |          117 |       341,406 |
| UNH      | UNH261204C00345000   |           273 |        493,311 | UNH261218P00360000   |        2,985 |     3,059,625 |
| UNH      | UNH261204C00347500   |           297 |        463,023 | UNH261211P00360000   |        2,094 |     1,413,450 |
| UNH      | UNH270115C00400000   |           933 |        419,850 | UNH270115P00350000   |          615 |       710,325 |
| UNH      | UNH261211C00370000   |           794 |        301,720 | UNH261218P00355000   |          616 |       529,760 |
| WULF     | WULF270115C00010000  |           938 |        361,130 | WULF261218P00014000  |        2,041 |       349,011 |
| XLF      | XLF270115C00049000   |           681 |        528,456 | XLF270115P00056000   |      103,841 |    11,007,146 |
| XLF      | XLF270115C00059000   |         8,075 |        331,075 | XLF261218P00056000   |       42,017 |     2,394,969 |
| XLF      | XLF270115C00039000   |           184 |        324,944 | XLF270115P00055000   |       21,164 |     1,629,628 |
| XLF      | XLF261218C00056000   |         1,547 |        188,734 | XLF261218P00054000   |       78,475 |     1,491,025 |
| ^VIX     | VIX270120C00025000   |        94,660 |     11,264,540 | VIX261216P00020000   |       33,794 |     6,522,242 |
| ^VIX     | VIX270120C00020000   |        29,443 |      6,035,815 | VIX270120P00020000   |       24,045 |     5,121,585 |
| ^VIX     | VIX270120C00050000   |        91,403 |      3,381,911 | VIX261216P00018000   |       58,466 |     4,092,620 |
| ^VIX     | VIX261216C00025000   |        75,978 |      2,887,164 | VIX261216P00022000   |        7,040 |     2,534,400 |

## T3 — Top 3 OTM Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL261204C00347500  |        44,471 |      7,159,831 | AAPL261204P00345000  |       38,743 |     4,494,188 |
| AAPL     | AAPL261204C00350000  |        60,047 |      4,023,149 | AAPL270115P00340000  |        4,407 |     3,217,110 |
| AAPL     | AAPL270115C00350000  |         4,043 |      4,002,570 | AAPL270115P00345000  |        2,442 |     2,234,430 |
| AMZN     | AMZN261204C00260000  |        35,276 |      6,102,748 | AMZN261204P00257500  |       10,201 |     1,642,361 |
| AMZN     | AMZN270115C00260000  |         3,301 |      3,895,180 | AMZN261204P00255000  |       14,619 |     1,257,234 |
| AMZN     | AMZN261231C00270000  |         4,546 |      2,386,650 | AMZN261231P00235000  |        4,245 |       938,145 |
| ARM      | ARM261211C00187500   |         2,136 |      1,275,192 | ARM261218P00165000   |        5,440 |     3,019,200 |
| ARM      | ARM261204C00180000   |         2,532 |        962,160 | ARM261211P00170000   |        5,633 |     2,675,675 |
| ARM      | ARM261211C00192500   |         1,976 |        652,080 | ARM270115P00150000   |        1,140 |       750,120 |
| AVGO     | AVGO270115C00380000  |         3,182 |      3,643,390 | AVGO261204P00340000  |        4,021 |     1,266,615 |
| AVGO     | AVGO261218C00350000  |         1,529 |      2,551,901 | AVGO270115P00280000  |        2,125 |       956,250 |
| AVGO     | AVGO261204C00350000  |        10,062 |      2,495,376 | AVGO261218P00340000  |          547 |       937,558 |
| BABA     | BABA270115C00095000  |         1,483 |        364,818 | BABA270115P00085000  |        1,400 |       522,200 |
| CIFR     | CIFR261224C00008000  |         4,359 |        278,976 | CIFR261224P00007000  |        4,005 |       288,360 |
| CIFR     | CIFR261218C00007500  |         3,045 |        255,780 | CIFR261218P00006000  |        2,384 |        69,136 |
| COIN     | COIN261211C00100000  |         2,957 |      1,271,510 | COIN261224P00095000  |        1,742 |     1,238,562 |
| COIN     | COIN261218C00100000  |         1,929 |      1,170,903 | COIN270115P00085000  |        1,815 |     1,098,075 |
| COIN     | COIN261204C00100000  |         7,254 |        950,274 | COIN270115P00090000  |        1,304 |       984,520 |
| CRWV     | CRWV270115C00070000  |        22,892 |      5,494,080 | CRWV270115P00045000  |        6,118 |     1,768,102 |
| CRWV     | CRWV261218C00055000  |         3,643 |      1,639,350 | CRWV261218P00050000  |        3,602 |       900,500 |
| CRWV     | CRWV270115C00060000  |         2,526 |      1,247,844 | CRWV261211P00052000  |        3,282 |       728,604 |
| ETHA     | ETHA270115C00040000  |         8,085 |      1,608,915 | ETHA270115P00029000  |        2,297 |       238,888 |
| GLD      | GLD270115C00350000   |        12,143 |     11,608,708 | GLD270115P00330000   |        8,998 |     5,713,730 |
| GLD      | GLD261218C00350000   |         7,723 |      4,085,467 | GLD270115P00320000   |       10,592 |     4,099,104 |
| GLD      | GLD270115C00375000   |         8,708 |      2,673,356 | GLD261218P00330000   |        3,078 |       991,116 |
| GOOG     | GOOG270115C00300000  |         3,363 |      2,888,817 | GOOG270115P00285000  |          686 |       758,030 |
| GOOG     | GOOG261204C00290000  |         6,122 |        948,910 | GOOG261218P00275000  |        2,037 |       702,765 |
| GOOG     | GOOG270115C00290000  |           374 |        480,964 | GOOG261204P00285000  |        2,292 |       297,960 |
| GOOGL    | GOOGL270115C00300000 |         3,487 |      3,622,993 | GOOGL261204P00290000 |        7,404 |     1,243,872 |
| GOOGL    | GOOGL261218C00300000 |         4,844 |      2,494,660 | GOOGL261218P00290000 |          680 |       521,560 |
| GOOGL    | GOOGL261204C00292500 |        10,665 |      2,314,305 | GOOGL270115P00270000 |          950 |       484,500 |
| IBIT     | IBIT270115C00030000  |        13,538 |      3,452,190 | IBIT270115P00025000  |       23,894 |     3,010,644 |
| IBIT     | IBIT261218C00030000  |        15,921 |      2,738,412 | IBIT261218P00028000  |       20,028 |     2,783,892 |
| IBIT     | IBIT270115C00035000  |        28,146 |      2,195,388 | IBIT261231P00025000  |       26,209 |     2,673,318 |
| INTC     | INTC270115C00065000  |         5,226 |      2,560,740 | INTC261204P00063000  |       18,698 |     2,168,968 |
| INTC     | INTC261211C00065000  |        12,495 |      2,461,515 | INTC261204P00062000  |       22,995 |     1,678,635 |
| INTC     | INTC261218C00070000  |        16,067 |      2,265,447 | INTC261211P00060000  |        5,931 |       865,926 |
| IONQ     | IONQ270115C00040000  |         8,772 |      2,280,720 | IONQ261211P00033000  |        2,266 |       353,496 |
| IONQ     | IONQ261218C00035000  |         6,920 |      1,958,360 | IONQ261204P00033000  |        6,316 |       296,852 |
| IONQ     | IONQ261204C00035000  |        16,131 |      1,532,445 | IONQ261218P00030000  |        2,378 |       237,800 |
| IREN     | IREN270115C00017000  |         3,130 |        748,070 | IREN261204P00016000  |        8,107 |       308,066 |
| IREN     | IREN270115C00020000  |         3,200 |        432,000 | IREN261218P00016000  |        2,060 |       296,640 |
| IREN     | IREN261211C00017000  |         4,217 |        387,964 | IREN270115P00015000  |        1,221 |       219,780 |
| MARA     | MARA270115C00007000  |        13,101 |        510,939 | MARA270115P00005000  |       17,724 |       726,684 |
| MARA     | MARA261204C00006000  |        20,025 |        180,225 | MARA261218P00005500  |       10,125 |       374,625 |
| MRVL     | MRVL261204C00165000  |         8,026 |      1,532,966 | MRVL261211P00160000  |        1,712 |     1,215,520 |
| MRVL     | MRVL261204C00162500  |         4,868 |      1,387,380 | MRVL270115P00160000  |          831 |     1,163,400 |
| MRVL     | MRVL261204C00170000  |        14,791 |      1,227,653 | MRVL261204P00160000  |        3,033 |       770,382 |
| MSTR     | MSTR261211C00075000  |        33,939 |     12,557,430 | MSTR270115P00070000  |        6,377 |     6,211,198 |
| MSTR     | MSTR261211C00080000  |        41,871 |      8,457,942 | MSTR270115P00065000  |        8,151 |     6,154,005 |
| MSTR     | MSTR270115C00100000  |        11,525 |      2,547,025 | MSTR261204P00070000  |       23,302 |     4,870,118 |
| NFLX     | NFLX261204C00060000  |        16,561 |        662,440 | NFLX261211P00059000  |        1,694 |       154,154 |
| NFLX     | NFLX261211C00060000  |         4,573 |        548,760 | NFLX261204P00059000  |        6,878 |       144,438 |
| NFLX     | NFLX270115C00060000  |         1,410 |        430,050 | NFLX261218P00059000  |          919 |       124,065 |
| NVDA     | NVDA261204C00152500  |       132,833 |     22,847,276 | NVDA261204P00150000  |       75,152 |    17,811,024 |
| NVDA     | NVDA261204C00155000  |       176,817 |     18,212,151 | NVDA261204P00149000  |       42,425 |     8,188,025 |
| NVDA     | NVDA270115C00170000  |        36,206 |     15,749,610 | NVDA261204P00148000  |       47,028 |     7,195,284 |
| QBTS     | QBTS270115C00012000  |        18,074 |      1,915,844 | QBTS261218P00010000  |        1,590 |       108,120 |
| QBTS     | QBTS270115C00011000  |         5,777 |        814,557 | QBTS270115P00010000  |          624 |        72,384 |
| QBTS     | QBTS261204C00011000  |        14,995 |        374,875 | QBTS261204P00010500  |        1,897 |        56,910 |
| QCOM     | QCOM261218C00170000  |           370 |        259,000 | QCOM270115P00165000  |           82 |        77,982 |
| QQQ      | QQQ261204C00675000   |        46,554 |     11,778,162 | QQQ270115P00670000   |       12,282 |    23,814,798 |
| QQQ      | QQQ261218C00683000   |        13,436 |     11,232,496 | QQQ261204P00670000   |       63,472 |    19,168,544 |
| QQQ      | QQQ261231C00691000   |        12,856 |     11,146,152 | QQQ261231P00625000   |       32,409 |    16,625,817 |
| RGTI     | RGTI270115C00015000  |         7,285 |        502,665 | RGTI261218P00012000  |        2,221 |       262,078 |
| RGTI     | RGTI261211C00013000  |         5,321 |        282,013 | RGTI270115P00012000  |          842 |       131,352 |
| RGTI     | RGTI261211C00012500  |         3,899 |        272,930 | RGTI270115P00011000  |        1,218 |       129,108 |
| RIOT     | RIOT261211C00021000  |        27,116 |      2,142,164 | RIOT270115P00018000  |        3,517 |       457,210 |
| RIOT     | RIOT261211C00023000  |        51,614 |      1,393,578 | RIOT261218P00020000  |        2,653 |       331,625 |
| RIOT     | RIOT261204C00021000  |        43,989 |      1,011,747 | RIOT261211P00020000  |        1,719 |       151,272 |
| RKLB     | RKLB270115C00065000  |           670 |        294,800 | RKLB261231P00059000  |          868 |       381,920 |
| RKLB     | RKLB270115C00070000  |         1,014 |        288,990 | RKLB261211P00059000  |        1,370 |       339,760 |
| RKLB     | RKLB261211C00063000  |         1,405 |        281,000 | RKLB261211P00060000  |          861 |       247,107 |
| SLV      | SLV270115C00045000   |         9,628 |      1,376,804 | SLV270115P00039000   |        2,918 |       431,864 |
| SLV      | SLV261218C00045000   |        11,665 |        699,900 | SLV270115P00040000   |        1,052 |       194,620 |
| SLV      | SLV261218C00042500   |         3,662 |        498,032 | SLV261204P00041500   |        3,100 |       179,800 |
| SMH      | SMH270115C00475000   |         2,658 |      6,732,714 | SMH270115P00450000   |          509 |     1,129,980 |
| SMH      | SMH261218C00475000   |         3,212 |      5,460,400 | SMH261218P00450000   |          973 |     1,099,490 |
| SMH      | SMH261218C00500000   |         3,037 |      2,125,900 | SMH270115P00440000   |          559 |     1,006,200 |
| SNDK     | SNDK261211C00110000  |        29,135 |     10,197,250 | SNDK261204P00100000  |       19,376 |     4,650,240 |
| SNDK     | SNDK261218C00110000  |         8,068 |      4,477,740 | SNDK261211P00100000  |        4,533 |     2,719,800 |
| SNDK     | SNDK261204C00102500  |        15,953 |      3,844,673 | SNDK261211P00095000  |        3,701 |     1,428,586 |
| SPY      | SPY261204C00740000   |       109,713 |     25,563,129 | SPY261204P00739000   |       54,029 |    12,534,728 |
| SPY      | SPY261204C00742000   |        51,462 |      7,410,528 | SPY261204P00738000   |       64,002 |    12,480,390 |
| SPY      | SPY270115C00740000   |         4,490 |      7,004,400 | SPY261210P00730000   |       36,210 |    11,152,680 |
| TLT      | TLT270115C00080000   |        12,901 |      1,651,328 | TLT261218P00079000   |        6,336 |       335,808 |
| TLT      | TLT261218C00080000   |         7,666 |        590,282 | TLT261204P00079500   |       17,798 |       249,172 |
| TLT      | TLT261231C00080000   |         3,523 |        348,777 | TLT270115P00078000   |        1,129 |        63,224 |
| TSLA     | TSLA261231C00440000  |        21,973 |     32,102,553 | TSLA261204P00420000  |       21,876 |     7,656,600 |
| TSLA     | TSLA261204C00425000  |        40,237 |     22,130,350 | TSLA261204P00422500  |       13,080 |     5,951,400 |
| TSLA     | TSLA261204C00430000  |        50,292 |     17,099,280 | TSLA261218P00420000  |        2,468 |     3,381,160 |
| TSM      | TSM270115C00380000   |           405 |        830,250 | TSM261211P00365000   |          553 |       370,510 |
| TSM      | TSM270115C00400000   |           661 |        826,250 | TSM261211P00375000   |          296 |       335,072 |
| TSM      | TSM261211C00380000   |           922 |        691,500 | TSM261204P00370000   |        1,394 |       317,832 |
| UNH      | UNH270115C00400000   |           933 |        419,850 | UNH261218P00360000   |        2,985 |     3,059,625 |
| UNH      | UNH261211C00370000   |           794 |        301,720 | UNH261211P00360000   |        2,094 |     1,413,450 |
| UNH      | UNH261218C00365000   |           242 |        225,060 | UNH270115P00350000   |          615 |       710,325 |
| XLF      | XLF270115C00059000   |         8,075 |        331,075 | XLF270115P00056000   |      103,841 |    11,007,146 |
| XLF      | XLF261218C00057500   |         4,555 |        186,755 | XLF261218P00056000   |       42,017 |     2,394,969 |
| XLF      | XLF261218C00058000   |         4,800 |        139,200 | XLF270115P00055000   |       21,164 |     1,629,628 |
| ^VIX     | VIX270120C00025000   |        94,660 |     11,264,540 | VIX261216P00018000   |       58,466 |     4,092,620 |
| ^VIX     | VIX270120C00020000   |        29,443 |      6,035,815 | VIX261216P00017000   |       23,441 |       726,671 |
| ^VIX     | VIX270120C00050000   |        91,403 |      3,381,911 | VIX261216P00017500   |       13,720 |       644,840 |

*premium = volume × lastPrice × 100 · OTM = calls strike>spot, puts strike<spot · T4 uses the cleaned chain: ≥2 DTE, OTM only, leveraged ETFs folded into their underlying, ^VIX ratio inverted · Net Signed Premium = bought calls/sold puts minus sold calls/bought puts, side from lastPrice vs bid/ask (prints outside the closing quote are not signed) · generated by options-flow-pipeline*

---

**Data quality:** requested: 52 · fetched: 52 · failed: 0 · gated: 9 · stale volume: 21,089 contracts (27% of premium) dropped

_Signal check (next-day rank correlation, last 20 sessions): composite IC +0.096 (t +1.9, n=20) · flow_pct IC +0.009 (t +0.2, n=20) · trend_pct IC +0.071 (t +0.9, n=20)_

_Signal check, next 5 sessions (rank correlation, last 20 resolved sessions; windows overlap, so t is overstated): composite IC +0.115 (t +2.7, n=20) · flow_pct IC -0.119 (t -3.0, n=20) · trend_pct IC +0.163 (t +2.6, n=20)_