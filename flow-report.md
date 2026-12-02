# Options Flow Report (v1.3) — 2026-12-02

**Run stats:** 52/52 tickers fetched · 0 failed · 53,131 contracts

## Market Regime

**risk-on · contango (VIX/VIX3M=0.91, DoD -0.02) · negative gamma (moves amplified) · elevated vol · choppy/rangebound — momentum tilted**

`Vol: ELEVATED · Trend: CHOP · Risk: RISK_ON · Gamma: NEGATIVE (held; raw POSITIVE) · SPY GEX: $1,111M`

_Pipeline knobs: mom×0.85 · conviction≥0.80_

## Master Scoreboard (all tickers by composite)

| Rank   | Ticker   | Composite   | Trend%   | Mom%   | Flow%   | Rot%   | Conviction   | ΔRank   |
|:-------|:---------|:------------|:---------|:-------|:--------|:-------|:-------------|:--------|
| 1      | XLV      | 100.0       | 100      | 87     | N/A     | 94     | CONFIRMED    | 0       |
| 2      | XLP      | 98.4        | 98       | 87     | N/A     | 90     | CONFIRMED    | 0       |
| 3      | XLE      | 96.7        | 97       | 90     | N/A     | 86     | CONFIRMED    | 0       |
| 4      | XLY      | 90.2        | 90       | 67     | N/A     | 84     | NEUTRAL      | +1      |
| 5      | XLRE     | 88.5        | 89       | 70     | N/A     | 81     | NEUTRAL      | +4      |
| 6      | BIL      | 83.6        | 84       | 76     | N/A     | 73     | NEUTRAL      | 0       |
| 7      | AMZN     | 82.6        | 85       | 64     | 80      | 86     | NEUTRAL      | 0       |
| 8      | RIOT     | 82.2        | 74       | 50     | 89      | 92     | NEUTRAL      | 0       |
| 9      | XLB      | 82.0        | 82       | 74     | N/A     | 74     | NEUTRAL      | -5      |
| 10     | TSLA     | 78.7        | 87       | 61     | 72      | 90     | NEUTRAL      | +1      |
| 11     | XLI      | 75.4        | 75       | 71     | N/A     | 74     | NEUTRAL      | +1      |
| 12     | IWM      | 68.9        | 69       | 68     | N/A     | 66     | NEUTRAL      | +3      |
| 13     | XLK      | 67.2        | 67       | 74     | N/A     | 60     | NEUTRAL      | +1      |
| 14     | TLT      | 66.1        | 54       | 52     | 76      | 57     | NEUTRAL      | +3      |
| 15     | SNDK     | 65.3        | 72       | 69     | 59      | 73     | NEUTRAL      | -5      |
| 16     | QCOM     | 61.2        | 51       | 43     | 70      | 62     | NEUTRAL      | +17     |
| 17     | MRVL     | 61.1        | 80       | 70     | 45      | 77     | NEUTRAL      | +2      |
| 18     | GOOGL    | 61.0        | 43       | 44     | 77      | 45     | NEUTRAL      | +4      |
| 19     | XLC      | 60.7        | 61       | 55     | N/A     | 64     | NEUTRAL      | +2      |
| 20     | AAPL     | 60.6        | 95       | 75     | 31      | 96     | CONFLICT     | -2      |
| 21     | QBTS     | 60.1        | 13       | 13     | 100     | 13     | CONFLICT     | +5      |
| 22     | HYG      | 59.0        | 59       | 50     | N/A     | 62     | NEUTRAL      | +5      |
| 23     | INTC     | 56.6        | 56       | 66     | 57      | 43     | NEUTRAL      | +26     |
| 24     | UNH      | 56.0        | 92       | 82     | 26      | 72     | CONFLICT     | -8      |
| 25     | IONQ     | 55.9        | 28       | 25     | 80      | 30     | CONFLICT     | +21     |
| 26     | NVDA     | 55.8        | 44       | 64     | 66      | 32     | NEUTRAL      | +14     |
| 27     | MARA     | 55.4        | 18       | 22     | 87      | 18     | CONFLICT     | +3      |
| 28     | SPY      | 54.5        | 77       | 69     | 35      | 76     | NEUTRAL      | -5      |
| 29     | RKLB     | 54.0        | 57       | 59     | 51      | 52     | NEUTRAL      | +8      |
| 30     | EOSE     | 54.0        | 5        | 5      | 96      | 4      | CONFLICT     | +1      |
| 31     | CLSK     | 53.9        | 11       | 14     | 90      | 10     | CONFLICT     | -7      |
| 32     | GLD      | 53.3        | 36       | 38     | 68      | 41     | NEUTRAL      | -7      |
| 33     | AI       | 53.1        | 66       | 59     | 43      | 74     | NEUTRAL      | +20     |
| 34     | GOOG     | 52.6        | 39       | 42     | 64      | 43     | NEUTRAL      | +20     |
| 35     | CPER     | 52.5        | 52       | 61     | N/A     | 45     | NEUTRAL      | +3      |
| 36     | ARM      | 52.3        | 48       | 57     | 56      | 44     | NEUTRAL      | -4      |
| 37     | RGTI     | 50.3        | 16       | 19     | 79      | 21     | CONFLICT     | +6      |
| 38     | LQD      | 49.2        | 49       | 44     | N/A     | 61     | NEUTRAL      | -4      |
| 39     | AVGO     | 48.9        | 41       | 36     | 56      | 50     | NEUTRAL      | -11     |
| 40     | TSM      | 48.3        | 70       | 75     | 29      | 62     | CONFLICT     | -11     |
| 41     | IBIT     | 46.2        | 46       | 59     | 46      | 37     | NEUTRAL      | -6      |
| 42     | QQQ      | 45.4        | 64       | 67     | 30      | 63     | CONFLICT     | +2      |
| 43     | XLF      | 43.9        | 93       | 76     | 2       | 82     | CONFLICT     | -30     |
| 44     | CIFR     | 41.0        | 10       | 14     | 67      | 7      | CONFLICT     | -3      |
| 45     | XLU      | 39.6        | 79       | 68     | 6       | 79     | CONFLICT     | -25     |
| 46     | SMR      | 39.5        | 3        | 4      | 70      | 4      | CONFLICT     | -10     |
| 47     | OKLO     | 39.4        | 7        | 7      | 67      | 11     | CONFLICT     | -8      |
| 48     | SMH      | 39.1        | 62       | 70     | 19      | 51     | CONFLICT     | -1      |
| 49     | MSTR     | 37.9        | 31       | 45     | 44      | 25     | NEUTRAL      | +6      |
| 50     | HIMS     | 37.4        | 21       | 31     | 51      | 18     | NEUTRAL      | +6      |
| 51     | BABA     | 35.0        | 30       | 21     | 40      | 34     | NEUTRAL      | -3      |
| 52     | COIN     | 34.3        | 23       | 34     | 44      | 17     | NEUTRAL      | 0       |
| 53     | SLV      | 32.2        | 25       | 25     | 39      | 25     | NEUTRAL      | -8      |
| 54     | NFLX     | 31.5        | 20       | 18     | 42      | 30     | NEUTRAL      | +4      |
| 55     | WULF     | 30.9        | 33       | 35     | 29      | 42     | NEUTRAL      | -13     |
| 56     | SMCI     | 28.6        | 34       | 47     | 24      | 30     | NEUTRAL      | -6      |
| 57     | CRWV     | 27.3        | 26       | 33     | 28      | 22     | NEUTRAL      | 0       |
| 58     | ETHA     | 26.5        | 38       | 52     | 17      | 33     | NEUTRAL      | +1      |
| 59     | IREN     | 24.0        | 8        | 13     | 38      | 5      | NEUTRAL      | -8      |
| 60     | HIVE     | 6.8         | 15       | 19     | 0       | 15     | NEUTRAL      | +1      |
| 61     | OPEN     | 6.5         | 2        | 1      | 11      | 0      | NEUTRAL      | -1      |
| N/A    | AAPX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| N/A    | NVDU     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| N/A    | NVDX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| N/A    | TSLL     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| N/A    | ^GSPC    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| N/A    | ^SKEW    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| N/A    | ^VIX     | N/A         | N/A      | N/A    | 7       | N/A    | INSUFFICIENT | ·       |
| N/A    | ^VIX3M   | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |
| N/A    | ^VVIX    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       |

## Sector Rotation / Relative Strength (top 15)

| Ticker   |   RS Rating |   Rel Str 63d | RS New-High   | Dual-Mom   |
|:---------|------------:|--------------:|:--------------|:-----------|
| SNDK     |          99 |         -50.4 | No            | above cash |
| AAPL     |          97 |          11.3 | No            | above cash |
| XLV      |          96 |           9.9 | No            | above cash |
| MRVL     |          94 |         -22.2 | No            | above cash |
| XLE      |          92 |           1.5 | No            | above cash |
| RIOT     |          91 |          14.3 | No            | above cash |
| XLP      |          89 |          11.1 | No            | above cash |
| AMZN     |          88 |           6.1 | No            | above cash |
| TSLA     |          86 |          22.1 | No            | below cash |
| XLF      |          84 |           2.8 | No            | above cash |
| XLY      |          83 |           9.1 | No            | above cash |
| XLRE     |          81 |           4.2 | No            | above cash |
| UNH      |          79 |          -6.4 | No            | above cash |
| XLB      |          78 |           1   | No            | above cash |
| XLU      |          76 |           8.3 | No            | above cash |

## Option Skew — Extremes (top/bottom 8)

_Board-wide: protection demand in its usual range across the board (typical name z -0.9 vs its own norm; 1 of 34 names at z +1 or more, 16 at −1 or less). Hedging arrows are measured net of this move._

| Ticker   | Group    | Tilt             |   Skew25 (vol pts) | 90-110   |   ATM IV % |   Skew/IV | Hedging            |    z | Flow        | Positioning   |
|:---------|:---------|:-----------------|-------------------:|:---------|-----------:|----------:|:-------------------|-----:|:------------|:--------------|
| SPY      | top 8    | put-skewed       |                4.9 | 11.2     |       14.6 |      0.34 | steady →           | -0.4 | Neutral +9  |               |
| QQQ      | top 8    | put-skewed       |                5.6 | 11.3     |       22.8 |      0.25 | steady →           | -0.7 | Neutral +10 |               |
| AAPL     | top 8    | put-skewed       |                3.7 | 8.1      |       21.4 |      0.17 | steady →           | -0.1 | Neutral +2  |               |
| IBIT     | top 8    | put-skewed       |                6.6 | 7.7      |       47.7 |      0.14 | steady →           |  0.7 | Neutral -18 |               |
| AMZN     | top 8    | put-skewed       |                3.6 | 5.6      |       33.2 |      0.11 | steady →           |  0.1 | Neutral +0  |               |
| ETHA     | top 8    | put-skewed       |                5   | 4.9      |       57.7 |      0.09 | steady →           |  0.4 | Neutral +18 |               |
| TSLA     | top 8    | put-skewed       |                3.5 | 3.9      |       42.6 |      0.08 | steady →           | -0.4 | Neutral +5  |               |
| MSTR     | top 8    | put-skewed       |                6.3 | 5.3      |       86   |      0.07 | steady →           |  0.1 | Neutral +12 |               |
| IONQ     | bottom 8 | call-skewed      |               -2   | -1.5     |       94.9 |     -0.02 | steady →           |  0.8 | Neutral +6  |               |
| HIMS     | bottom 8 | call-skewed      |               -1.6 | -1.9     |       74.3 |     -0.02 | steady →           |  0.4 | Neutral +17 |               |
| TLT      | bottom 8 | call-skewed      |               -0.2 | N/A      |       11.4 |     -0.02 | hedging building ↑ |  1.1 | Bull +54    |               |
| OKLO     | bottom 8 | call-skewed      |               -0.5 | 0.1      |       80.5 |     -0.01 | steady →           |  0.1 | Neutral +5  |               |
| BABA     | bottom 8 | call-skewed      |               -0.2 | N/A      |       44.1 |     -0    | steady →           |  0.2 | Neutral -8  |               |
| NFLX     | bottom 8 | least put-skewed |                0.3 | 2.2      |       34.6 |      0.01 | steady →           | -0.5 | Neutral -13 |               |
| SNDK     | bottom 8 | least put-skewed |                1   | 4.8      |       95.2 |      0.01 | steady →           | -0.8 | Neutral -13 |               |
| INTC     | bottom 8 | least put-skewed |                1.1 | 0.7      |       65.5 |      0.02 | steady →           | -0.4 | Neutral +9  |               |

_34 of 52 tickers had a fittable smile. Skew25 = how much more an out-of-the-money put costs than the matching out-of-the-money call, in vol points, at a constant 30-day tenor, re-derived from bid/ask mids (Yahoo's own IV field is not used). Positive = puts richer, the normal state — so read the *ranking*, not the level. Tilt is by sign: call-skewed = Skew/IV below 0; least put-skewed = 0 to 0.02; put-skewed above. Hedging = tonight's Skew/IV against the name's own previous 20 sessions (z = standard deviations from that average), net of the typical name's move tonight (the Board-wide line above): building when z is at least +1, easing at −1 or below, else steady; n/a until 10 prior sessions exist. It describes protection demand, not a price forecast._

## Mega-Cap Tech Skew

| Ticker   |   Skew25 (vol pts) |   90-110 |   ATM IV % |   Skew/IV | Rank     | Read           | Hedging   |    z | Flow       | Positioning   |
|:---------|-------------------:|---------:|-----------:|----------:|:---------|:---------------|:----------|-----:|:-----------|:--------------|
| NVDA     |                2.2 |      2.7 |       52.8 |      0.04 | 24 of 34 | put-skewed     | steady →  | -0.6 | Neutral -7 |               |
| AAPL     |                3.7 |      8.1 |       21.4 |      0.17 | 3 of 34  | steep put skew | steady →  | -0.1 | Neutral +2 |               |
| AMZN     |                3.6 |      5.6 |       33.2 |      0.11 | 5 of 34  | steep put skew | steady →  |  0.1 | Neutral +0 |               |
| GOOGL    |                0.7 |      3.3 |       33.8 |      0.02 | 26 of 34 | put-skewed     | steady →  | -0.4 | Neutral -2 |               |
| TSLA     |                3.5 |      3.9 |       42.6 |      0.08 | 7 of 34  | steep put skew | steady →  | -0.4 | Neutral +5 |               |
| AVGO     |                2.5 |      2.2 |       53.8 |      0.05 | 20 of 34 | put-skewed     | steady →  | -0.5 | Neutral +5 |               |

_Mega-cap tech: 6 of 6 fitted · median Skew/IV 0.06 vs 0.05 for the other names · richer downside protection than the rest of the board · steepest: AAPL, AMZN, TSLA._

_Flow = premium-weighted flow score: 100 × (bought calls + sold puts − sold calls − bought puts) ÷ total out-of-the-money premium, sides estimated from the last trade against bid/ask (a last trade outside the closing quote is left unsigned); Bull at +20 or more, Bear at −20 or less. Positioning: defensive = hedging building with Bear flow; speculative = hedging easing with Bull flow; blank otherwise. Positioning describes what is being hedged and flowed tonight. It is not a price forecast._

## Stretch & Reversal Watch (experimental)

| Watch             | Tonight                                                                                 | Backtest (before live)                                       | Live since 2026-11-06                      |
|:------------------|:----------------------------------------------------------------------------------------|:-------------------------------------------------------------|:-------------------------------------------|
| hedging unwinding | none                                                                                    | 194 flags · +1.6% vs avg name · 59% beat it                  | 7 flags · -1.9% vs avg name · 43% beat it  |
| stretched up      | none                                                                                    | 595 flags · -1.5% vs avg name · 41% beat it                  | 65 flags · -2.1% vs avg name · 46% beat it |
| washed out        | none                                                                                    | 118 flags · -0.1% vs avg name · 57% beat it (no edge so far) | 17 flags · +2.0% vs avg name · 65% beat it |
| puts closing      | AAPL (nan% puts), AMZN (nan% puts), ARM (nan% puts), AVGO (nan% puts), BABA (nan% puts) | 819 flags · +0.7% vs avg name · 55% beat it (to 2026-11-16)  | none resolved yet (counts from 2026-11-16) |

_Experimental, not proven. Hedging unwinding = tonight's Skew/IV at z -1.5 or lower against the name's own norm, net of the board (as the Hedging column): protection being sold off. Stretched up = price up 5% or more over the last 5 sessions. Washed out = down 5% or more with hedging at z +2 or more on its own norm. Puts closing = the fifth of names where puts made up most of the out-of-the-money positions closed in the previous session (volume matched against the drop in open interest): protection taken off. The record columns score each past flag 5 sessions later against the average name that night (prices from the option chains' implied forwards). The backtest is in-sample: the thresholds were picked on that same history, so it flatters the flags; the live column counts only flags raised since this block was added and is the one that matters. If the live record does not hold up, the block goes. Not a price forecast._

---

# Flow Detail

## T4 — OTM Flow Summary (ranked by OTM Call/Put premium ratio)

|   Rank | Ticker   |   Premium Ratio |   Premium Ratio All |   Total Call Premium |   Total Put Premium |   Net Signed Premium |   Close Price | 1-Day Return   | 1-Week Return   | % Close to MA20   | % Close to MA50   | % Close to High   | % Close to Low   |   52 Week High |   52 Week Low |   MA20 |   MA50 |
|-------:|:---------|----------------:|--------------------:|---------------------:|--------------------:|---------------------:|--------------:|:---------------|:----------------|:------------------|:------------------|:------------------|:-----------------|---------------:|--------------:|-------:|-------:|
|      1 | RIOT     |            9.91 |               10.09 |           10,029,186 |           1,012,402 |            8,221,277 |         20.71 | 4.12%          | 27.60%          | 18.43%            | 21.60%            | -31.70%           | 80.09%           |          30.32 |         11.5  |  17.49 |  17.03 |
|      2 | RGTI     |            7.7  |                4.47 |              877,108 |             113,837 |               61,235 |         10.36 | 4.44%          | 44.69%          | 8.30%             | -12.76%           | -65.70%           | 50.80%           |          30.2  |          6.87 |   9.57 |  11.87 |
|      3 | CLSK     |            5.86 |                3.51 |              627,482 |             107,086 |               37,577 |          5.81 | 7.79%          | 18.81%          | -2.50%            | -32.26%           | -69.69%           | 31.30%           |          19.17 |          4.43 |   5.96 |   8.58 |
|      4 | TLT      |            5.64 |                1.44 |            5,106,434 |             905,582 |            3,253,086 |         79.8  | -0.10%         | -2.03%          | -1.32%            | -0.31%            | -12.17%           | 4.41%            |          90.86 |         76.43 |  80.86 |  80.05 |
|      5 | IONQ     |            4.74 |                4.29 |            2,109,430 |             444,981 |              157,375 |         28.79 | 3.23%          | 38.95%          | 5.05%             | -12.71%           | -60.91%           | 41.96%           |          73.65 |         20.28 |  27.41 |  32.98 |
|      6 | AMZN     |            3.37 |                3.7  |           55,347,502 |          16,418,128 |              305,908 |        262.47 | -0.00%         | 6.34%           | 0.93%             | 2.73%             | -8.61%            | 33.91%           |         287.2  |        196    | 260.05 | 255.51 |
|      7 | GOOGL    |            3.16 |                1.37 |           33,355,811 |          10,567,341 |             -884,650 |        291.63 | -2.78%         | 9.93%           | 2.33%             | -6.95%            | -28.63%           | 11.00%           |         408.61 |        262.73 | 285    | 313.42 |
|      8 | QCOM     |            3.09 |               51.09 |            3,599,017 |           1,165,376 |              381,715 |        166.6  | -2.38%         | 11.11%          | -0.83%            | -4.69%            | -35.90%           | 36.57%           |         259.92 |        121.99 | 167.99 | 174.8  |
|      9 | GLD      |            2.65 |                0.14 |           19,630,537 |           7,410,567 |              -53,643 |        335.41 | 1.45%          | 3.88%           | -3.73%            | -8.29%            | -34.19%           | 6.83%            |         509.7  |        313.96 | 348.4  | 365.74 |
|     10 | GOOG     |            2.45 |                1.42 |           14,460,008 |           5,890,151 |              415,911 |        288.49 | -2.73%         | 9.28%           | 2.09%             | -7.10%            | -28.67%           | 10.66%           |         404.47 |        260.69 | 282.59 | 310.54 |
|     11 | TSLA     |            2.42 |                3.17 |          134,146,774 |          55,372,796 |            9,018,888 |        424.59 | 0.03%          | 22.78%          | 10.28%            | 11.52%            | -14.88%           | 42.78%           |         498.83 |        297.38 | 385.01 | 380.73 |
|     12 | SNDK     |            2.23 |                0.44 |           43,324,249 |          19,431,146 |           -8,227,949 |         90.07 | -4.05%         | 13.67%          | -8.70%            | -40.35%           | -69.40%           | 283.89%          |         294.3  |         23.46 |  98.65 | 151    |
|     13 | INTC     |            2.22 |                2.09 |           20,408,707 |           9,207,618 |            2,653,555 |         60.5  | -3.26%         | 17.98%          | 5.35%             | -27.31%           | -57.50%           | 73.10%           |         142.35 |         34.95 |  57.43 |  83.23 |
|     14 | NVDA     |            2.09 |                1.12 |          178,274,698 |          85,333,538 |          -19,751,771 |        151.72 | -3.16%         | 20.86%          | -6.17%            | -23.35%           | -37.66%           | 21.86%           |         243.37 |        124.5  | 161.7  | 197.93 |
|     15 | RKLB     |            1.99 |                2.52 |            4,022,814 |           2,018,851 |              579,200 |         58.56 | 0.64%          | 28.93%          | 7.33%             | -1.34%            | -61.22%           | 41.11%           |         151    |         41.5  |  54.56 |  59.35 |
|     16 | AVGO     |            1.88 |                1.33 |           25,615,901 |          13,634,917 |            1,899,656 |        340.36 | -0.44%         | 11.81%          | 4.19%             | 0.61%             | -31.24%           | 22.43%           |         495    |        278    | 326.66 | 338.29 |
|     16 | ARM      |            1.88 |                0.11 |            6,485,792 |           3,445,040 |              999,887 |        173.82 | -3.15%         | 14.21%          | -2.38%            | -22.78%           | -61.60%           | 73.79%           |         452.7  |        100.02 | 178.05 | 225.11 |
|     18 | BABA     |            1.75 |                1.22 |            1,624,387 |             925,622 |             -192,164 |         88.24 | -0.35%         | 8.83%           | -5.06%            | -12.61%           | -51.28%           | 8.99%            |         181.1  |         80.96 |  92.94 | 100.97 |
|     19 | MRVL     |            1.71 |                2.4  |           38,288,775 |          22,442,280 |            5,492,545 |        153.92 | 0.16%          | 25.88%          | 4.91%             | -25.56%           | -53.34%           | 117.74%          |         329.88 |         70.69 | 146.71 | 206.78 |
|     20 | NFLX     |            1.65 |                1.17 |            3,222,119 |           1,951,535 |             -656,953 |         60.2  | -1.34%         | 6.12%           | -1.91%            | -7.76%            | -44.75%           | 6.44%            |         108.95 |         56.56 |  61.37 |  65.26 |
|     21 | SLV      |            1.56 |                1.73 |            4,502,758 |           2,888,417 |              941,690 |         40.25 | 3.15%          | 8.87%           | -4.64%            | -16.49%           | -63.35%           | 16.73%           |         109.83 |         34.48 |  42.21 |  48.2  |
|     22 | IBIT     |            1.31 |                1.88 |            6,246,157 |           4,757,833 |           -1,957,332 |         33.72 | -1.37%         | 2.12%           | -10.12%           | -21.49%           | -39.35%           | 4.23%            |          55.6  |         32.35 |  37.52 |  42.95 |
|     23 | MSTR     |            1.28 |                1.47 |           15,187,417 |          11,886,189 |            3,186,630 |         83.97 | -1.66%         | 7.93%           | -16.94%           | -35.44%           | -57.68%           | 19.33%           |         198.4  |         70.37 | 101.1  | 130.06 |
|     24 | COIN     |            1.25 |                0.02 |            4,730,777 |           3,794,142 |             -489,546 |        108.1  | -1.36%         | 6.01%           | -9.37%            | -29.21%           | -62.04%           | 13.93%           |         284.74 |         94.88 | 119.28 | 152.69 |
|     24 | WULF     |            1.25 |                0.86 |            2,089,412 |           1,674,652 |             -337,201 |         13.06 | 2.43%          | 32.59%          | 11.85%            | 2.54%             | -56.23%           | 44.31%           |          29.84 |          9.05 |  11.68 |  12.74 |
|     26 | IREN     |            1.21 |                1.16 |            3,350,710 |           2,766,345 |             -106,586 |         16.26 | 3.04%          | 37.56%          | -3.11%            | -39.29%           | -77.00%           | 43.35%           |          70.71 |         11.34 |  16.78 |  26.79 |
|     27 | TSM      |            1.13 |                4.16 |            9,160,317 |           8,113,848 |            1,612,307 |        370.61 | -2.04%         | 16.28%          | -0.06%            | -10.13%           | -23.97%           | 34.73%           |         487.47 |        275.08 | 370.82 | 412.37 |
|     28 | UNH      |            0.99 |                0.91 |            7,345,156 |           7,421,697 |              921,449 |        359.25 | 2.47%          | 5.71%           | -3.94%            | -6.63%            | -22.18%           | 40.35%           |         461.62 |        255.97 | 374    | 384.76 |
|     29 | AAPL     |            0.93 |                1.4  |           19,629,398 |          21,126,932 |              752,568 |        350.95 | -0.07%         | 2.45%           | -0.08%            | 1.93%             | -2.74%            | 44.17%           |         360.83 |        243.42 | 351.22 | 344.3  |
|     30 | SPY      |            0.89 |                0.17 |          127,000,880 |         142,183,211 |           23,562,969 |        738.86 | -0.03%         | 7.11%           | 0.43%             | -2.17%            | -5.47%            | 17.41%           |         781.62 |        629.28 | 735.71 | 755.25 |
|     31 | CRWV     |            0.86 |                0.77 |           16,050,538 |          18,727,583 |           -3,935,929 |         52.11 | 2.12%          | 31.89%          | 7.72%             | -17.22%           | -62.31%           | 39.33%           |         138.25 |         37.4  |  48.37 |  62.95 |
|     32 | QQQ      |            0.76 |                0.28 |          170,355,979 |         223,447,958 |           40,179,540 |        666.26 | -0.56%         | 9.50%           | 0.89%             | -5.01%            | -12.66%           | 19.92%           |         762.86 |        555.6  | 660.39 | 701.41 |
|     33 | SMH      |            0.68 |                1.13 |           14,353,116 |          21,110,984 |            6,849,640 |        455.42 | -2.51%         | 13.84%          | -1.35%            | -14.17%           | -32.21%           | 34.72%           |         671.83 |        338.06 | 461.64 | 530.61 |
|     34 | ^VIX     |            0.27 |                0.51 |           24,764,747 |           6,626,385 |                    0 |         18.38 | -4.57%         | -30.95%         | -23.00%           | -6.86%            | -54.08%           | 37.37%           |          40.03 |         13.38 |  23.87 |  19.73 |
|     35 | XLF      |            0.26 |                0.42 |              257,227 |             971,938 |              135,154 |         57.21 | 0.65%          | 4.84%           | 0.03%             | 2.25%             | -4.71%            | 20.01%           |          60.04 |         47.67 |  57.19 |  55.95 |

## T2 — Premium Ratio Leaderboard (all strikes, call subtotal ≥ $1,000,000)

|   Rank | Ticker   |   Premium Ratio |   Call Volume |   Call Premium |   Put Volume |   Put Premium |
|-------:|:---------|----------------:|--------------:|---------------:|-------------:|--------------:|
|      1 | QCOM     |           51.09 |         5,400 |     27,945,000 |        1,518 |       546,979 |
|      2 | RIOT     |           10.09 |       123,846 |      7,588,710 |       12,098 |       752,390 |
|      3 | IONQ     |            4.29 |         5,941 |      1,192,690 |          923 |       277,740 |
|      4 | TSM      |            4.16 |         2,462 |     12,011,200 |        2,929 |     2,889,178 |
|      5 | AMZN     |            3.7  |        41,885 |     29,054,154 |       13,298 |     7,857,106 |
|      6 | TSLA     |            3.17 |       174,432 |     70,163,642 |      127,960 |    22,147,766 |
|      7 | RKLB     |            2.52 |         8,902 |      1,823,505 |        1,825 |       723,634 |
|      8 | MRVL     |            2.4  |        52,643 |     25,595,178 |       21,629 |    10,676,627 |
|      9 | INTC     |            2.09 |        65,473 |     10,292,027 |       37,555 |     4,913,783 |
|     10 | SMCI     |            2.05 |         5,171 |      1,011,614 |        1,516 |       493,686 |
|     11 | IBIT     |            1.88 |        25,749 |      4,210,362 |       26,114 |     2,235,805 |
|     12 | SLV      |            1.73 |        16,427 |      2,352,724 |        8,288 |     1,359,044 |
|     13 | MSTR     |            1.47 |        25,213 |      7,048,076 |       28,884 |     4,806,462 |
|     14 | TLT      |            1.44 |        53,635 |      4,074,969 |       18,940 |     2,836,801 |
|     15 | GOOG     |            1.42 |         9,176 |      6,790,024 |       14,361 |     4,793,158 |
|     16 | AAPL     |            1.4  |         3,397 |     15,396,154 |       48,478 |    10,963,897 |
|     17 | GOOGL    |            1.37 |        22,989 |     14,145,664 |       46,638 |    10,321,502 |
|     18 | AVGO     |            1.33 |         4,769 |      9,587,890 |        2,643 |     7,224,212 |
|     19 | NFLX     |            1.17 |         8,736 |      1,542,311 |       12,197 |     1,315,698 |
|     20 | IREN     |            1.16 |        11,851 |      1,668,548 |       16,705 |     1,436,902 |
|     21 | SMH      |            1.13 |         4,116 |      7,435,796 |        4,388 |     6,554,423 |
|     22 | NVDA     |            1.12 |       208,847 |     60,762,263 |      212,917 |    54,475,922 |
|     23 | UNH      |            0.91 |         8,151 |      3,952,770 |        5,444 |     4,353,098 |
|     24 | WULF     |            0.86 |        25,981 |      1,385,049 |       26,412 |     1,615,640 |
|     25 | CRWV     |            0.77 |        44,224 |     10,452,691 |       37,102 |    13,526,154 |
|     26 | ^VIX     |            0.51 |       128,859 |     11,956,377 |      111,112 |    23,426,936 |
|     27 | SNDK     |            0.44 |        33,337 |     19,739,723 |        3,484 |    44,566,455 |
|     28 | QQQ      |            0.28 |       277,339 |     64,019,220 |      847,423 |   225,238,821 |
|     29 | SPY      |            0.17 |       460,661 |     46,086,991 |    1,770,644 |   274,525,860 |
|     30 | GLD      |            0.14 |        26,179 |     10,924,565 |        8,910 |    77,729,310 |
|     31 | ARM      |            0.11 |         2,298 |      5,328,970 |        2,612 |    48,984,120 |
|     32 | COIN     |            0.02 |        12,667 |      2,265,861 |        7,575 |    92,630,410 |

## T1 — Top 4 Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL261202C00310000  |         1,038 |      4,255,800 | AAPL261202P00352500  |       22,330 |     3,103,870 |
| AAPL     | AAPL270115C00330000  |         1,490 |      3,985,750 | AAPL261204P00350000  |       15,135 |     3,102,675 |
| AAPL     | AAPL261218C00280000  |           547 |      3,845,410 | AAPL270115P00355000  |        2,121 |     2,400,972 |
| AAPL     | AAPL270115C00250000  |           322 |      3,309,194 | AAPL261211P00345000  |        8,892 |     2,356,380 |
| AMZN     | AMZN270115C00260000  |         6,860 |      9,775,500 | AMZN270115P00260000  |        2,489 |     2,513,890 |
| AMZN     | AMZN270115C00265000  |         6,756 |      7,803,180 | AMZN270115P00265000  |        1,479 |     1,915,305 |
| AMZN     | AMZN270115C00270000  |         7,504 |      6,948,704 | AMZN261202P00265000  |        7,377 |     1,881,135 |
| AMZN     | AMZN261204C00265000  |        20,765 |      4,526,770 | AMZN261218P00262500  |        1,953 |     1,546,776 |
| ARM      | ARM270115C00165000   |         1,013 |      2,248,860 | ARM270115P00360000   |        1,306 |    23,899,800 |
| ARM      | ARM261204C00130000   |           241 |      1,058,713 | ARM270115P00420000   |          690 |    16,753,200 |
| ARM      | ARM261204C00131000   |           239 |      1,027,222 | ARM261218P00310000   |          490 |     6,526,800 |
| ARM      | ARM261231C00180000   |           805 |        994,175 | ARM261218P00320000   |          126 |     1,804,320 |
| AVGO     | AVGO261211C00350000  |         2,277 |      2,869,020 | AVGO270115P00450000  |          251 |     2,761,000 |
| AVGO     | AVGO261204C00310000  |           703 |      2,312,870 | AVGO261218P00340000  |          868 |     1,578,892 |
| AVGO     | AVGO261211C00310000  |           605 |      2,274,800 | AVGO261218P00360000  |          534 |     1,537,920 |
| AVGO     | AVGO261211C00340000  |         1,184 |      2,131,200 | AVGO261218P00330000  |          990 |     1,346,400 |
| BABA     | BABA261218C00085000  |           538 |        280,298 | BABA261218P00085000  |        1,570 |       262,190 |
| BABA     | BABA270115C00100000  |         1,544 |        254,760 | BABA261218P00125000  |           48 |       176,736 |
| CIFR     | CIFR261218C00007000  |         5,510 |        435,290 | CIFR270115P00012000  |        1,148 |       591,220 |
| CLSK     | CLSK261211C00006000  |         9,245 |        323,575 | CLSK270108P00006000  |        1,049 |        92,312 |
| COIN     | COIN261218C00130000  |        10,928 |      1,169,296 | COIN270115P00250000  |        2,950 |    41,420,950 |
| COIN     | COIN261204C00040000  |            84 |        570,276 | COIN270115P00230000  |        3,182 |    39,234,060 |
| COIN     | COIN261231C00110000  |           348 |        281,880 | COIN261218P00190000  |          861 |     6,836,340 |
| COIN     | COIN261204C00110000  |         1,307 |        244,409 | COIN261218P00195000  |          582 |     5,139,060 |
| CRWV     | CRWV261204C00048500  |         6,497 |      3,151,045 | CRWV270115P00047500  |       21,879 |     9,561,123 |
| CRWV     | CRWV261204C00053000  |        20,982 |      3,147,300 | CRWV261204P00052000  |       11,832 |     2,200,752 |
| CRWV     | CRWV261204C00049000  |         5,452 |      2,099,020 | CRWV270115P00055000  |        1,125 |       928,125 |
| CRWV     | CRWV270115C00070000  |        11,293 |      2,055,326 | CRWV261204P00055000  |        2,266 |       836,154 |
| GLD      | GLD270115C00360000   |        10,681 |      4,229,676 | GLD270115P00425000   |        5,529 |    50,065,095 |
| GLD      | GLD270115C00350000   |         4,119 |      2,677,350 | GLD261231P00400000   |        2,285 |    14,831,935 |
| GLD      | GLD270115C00325000   |         1,115 |      2,159,755 | GLD261218P00430000   |          750 |     7,147,500 |
| GLD      | GLD270115C00375000   |        10,264 |      1,857,784 | GLD270115P00500000   |          346 |     5,684,780 |
| GOOG     | GOOG261218C00250000  |           619 |      2,434,527 | GOOG261204P00290000  |        6,497 |     2,598,800 |
| GOOG     | GOOG261204C00290000  |         5,982 |      1,657,014 | GOOG261204P00287500  |        3,584 |     1,010,688 |
| GOOG     | GOOG270115C00300000  |         1,787 |      1,631,531 | GOOG261204P00285000  |        3,754 |       694,490 |
| GOOG     | GOOG270115C00290000  |           788 |      1,066,952 | GOOG261218P00290000  |          526 |       489,180 |
| GOOGL    | GOOGL270115C00300000 |         7,390 |      7,833,400 | GOOGL261202P00295000 |       14,221 |     4,280,521 |
| GOOGL    | GOOGL261218C00300000 |         5,582 |      3,031,026 | GOOGL270115P00300000 |        1,400 |     2,459,800 |
| GOOGL    | GOOGL261204C00295000 |         8,042 |      1,720,988 | GOOGL261202P00292500 |       25,855 |     2,249,385 |
| GOOGL    | GOOGL261231C00300000 |         1,975 |      1,560,250 | GOOGL261204P00290000 |        5,162 |     1,331,796 |
| IBIT     | IBIT270115C00035000  |        17,162 |      2,814,568 | IBIT261218P00033000  |        8,719 |       941,652 |
| IBIT     | IBIT270115C00037000  |         7,127 |        712,700 | IBIT261218P00031000  |       10,285 |       524,535 |
| IBIT     | IBIT270115C00033000  |         1,282 |        346,140 | IBIT261204P00036000  |        2,081 |       457,820 |
| IBIT     | IBIT270115C00015000  |           178 |        336,954 | IBIT261231P00030000  |        5,029 |       311,798 |
| INTC     | INTC261204C00061000  |        23,614 |      3,093,434 | INTC261204P00061000  |        8,028 |     1,372,788 |
| INTC     | INTC261204C00060000  |        14,509 |      2,626,129 | INTC261204P00059000  |       16,111 |     1,304,991 |
| INTC     | INTC261204C00062000  |        26,847 |      2,469,924 | INTC261211P00060000  |        4,582 |     1,131,754 |
| INTC     | INTC261218C00018000  |           503 |      2,102,540 | INTC261204P00060000  |        8,834 |     1,104,250 |
| IONQ     | IONQ261211C00022500  |           609 |        420,210 | IONQ261218P00028000  |          820 |       137,760 |
| IONQ     | IONQ261211C00029000  |         2,432 |        401,280 | IONQ270115P00045000  |           46 |        77,280 |
| IONQ     | IONQ261211C00030000  |         2,900 |        371,200 | IONQ261218P00040000  |           57 |        62,700 |
| IREN     | IREN261204C00016000  |         6,225 |        485,550 | IREN261204P00016000  |        9,467 |       492,284 |
| IREN     | IREN261204C00013500  |         1,568 |        443,744 | IREN261211P00016500  |        2,814 |       385,518 |
| IREN     | IREN261211C00016000  |         2,732 |        385,212 | IREN270115P00016000  |        1,207 |       282,438 |
| IREN     | IREN270115C00016000  |         1,326 |        354,042 | IREN261211P00015500  |        3,217 |       276,662 |
| MRVL     | MRVL261204C00150000  |        11,221 |      7,495,628 | MRVL270115P00145000  |        5,217 |     5,107,443 |
| MRVL     | MRVL261204C00155000  |        18,218 |      7,378,290 | MRVL261204P00150000  |        9,529 |     2,630,004 |
| MRVL     | MRVL261218C00150000  |         5,620 |      6,940,700 | MRVL261204P00152500  |        4,368 |     1,681,680 |
| MRVL     | MRVL261204C00160000  |        17,584 |      3,780,560 | MRVL261204P00155000  |        2,515 |     1,257,500 |
| MSTR     | MSTR261204C00085000  |        11,875 |      2,660,000 | MSTR261204P00085000  |        4,341 |     1,380,438 |
| MSTR     | MSTR261204C00084000  |         5,859 |      1,576,071 | MSTR261218P00080000  |        2,962 |     1,347,710 |
| MSTR     | MSTR270115C00100000  |         3,258 |      1,482,390 | MSTR261231P00050000  |       17,654 |     1,041,586 |
| MSTR     | MSTR261204C00083000  |         4,221 |      1,329,615 | MSTR261204P00084000  |        3,927 |     1,036,728 |
| NFLX     | NFLX270115C00043000  |           301 |        532,770 | NFLX261204P00060000  |        7,369 |       442,140 |
| NFLX     | NFLX261204C00060000  |         5,104 |        418,528 | NFLX270115P00055000  |        3,774 |       388,722 |
| NFLX     | NFLX261231C00060000  |         1,168 |        299,008 | NFLX270115P00069000  |          304 |       276,336 |
| NFLX     | NFLX270115C00065000  |         2,163 |        292,005 | NFLX270115P00060000  |          750 |       208,500 |
| NVDA     | NVDA261202C00150000  |       115,789 |     19,684,130 | NVDA270115P00155000  |       12,993 |    15,695,544 |
| NVDA     | NVDA270115C00170000  |        36,061 |     16,948,670 | NVDA261204P00190000  |        3,742 |    14,039,984 |
| NVDA     | NVDA261204C00155000  |        50,683 |     12,315,969 | NVDA261204P00150000  |       45,878 |    13,166,986 |
| NVDA     | NVDA261204C00134000  |         6,314 |     11,813,494 | NVDA261202P00152500  |      150,304 |    11,573,408 |
| OKLO     | OKLO270115C00022500  |           938 |        266,392 | OKLO270115P00040000  |           83 |       144,005 |
| QCOM     | QCOM261218C00130000  |         3,000 |     11,700,000 | QCOM261204P00165000  |          844 |       220,284 |
| QCOM     | QCOM261218C00120000  |         1,200 |      5,880,000 | QCOM270115P00170000  |          122 |       142,984 |
| QCOM     | QCOM270115C00080000  |           600 |      5,328,000 | QCOM261218P00150000  |          501 |        93,186 |
| QCOM     | QCOM270115C00085000  |           600 |      5,037,000 | QCOM270115P00180000  |           51 |        90,525 |
| QQQ      | QQQ261231C00715000   |        90,837 |     16,714,008 | QQQ261202P00668000   |      366,327 |    91,948,077 |
| QQQ      | QQQ270115C00700000   |        22,378 |     16,693,988 | QQQ261202P00669000   |      160,482 |    55,526,772 |
| QQQ      | QQQ261202C00664000   |       105,839 |     15,981,689 | QQQ261202P00667000   |      315,942 |    47,391,300 |
| QQQ      | QQQ261202C00663000   |        58,285 |     14,629,535 | QQQ261218P00735000   |        4,672 |    30,372,672 |
| RGTI     | RGTI270115C00012000  |         5,210 |        390,750 | RGTI261204P00011500  |        1,004 |       117,468 |
| RGTI     | RGTI261231C00010000  |         2,576 |        324,576 | RGTI261204P00012000  |          201 |        42,612 |
| RIOT     | RIOT261218C00022000  |        36,463 |      3,536,911 | RIOT270115P00018000  |        4,035 |       415,605 |
| RIOT     | RIOT261218C00025000  |        72,557 |      2,249,267 | RIOT261204P00020500  |        2,635 |       123,845 |
| RIOT     | RIOT270115C00018000  |         3,093 |      1,051,620 | RIOT261211P00020000  |        1,381 |       107,718 |
| RIOT     | RIOT261211C00022000  |        11,733 |        750,912 | RIOT261218P00017000  |        4,047 |       105,222 |
| RKLB     | RKLB270115C00060000  |         1,167 |        652,353 | RKLB270115P00055000  |          539 |       226,380 |
| RKLB     | RKLB261211C00060000  |         1,702 |        425,500 | RKLB270115P00060000  |          257 |       170,134 |
| RKLB     | RKLB261204C00059000  |         2,609 |        386,132 | RKLB261211P00056000  |          936 |       165,672 |
| RKLB     | RKLB261204C00060000  |         3,424 |        359,520 | RKLB270115P00075000  |           93 |       161,448 |
| SLV      | SLV270115C00040000   |         2,661 |        723,792 | SLV270115P00045000   |          883 |       485,650 |
| SLV      | SLV261218C00040000   |         3,376 |        597,552 | SLV261218P00048000   |          408 |       317,832 |
| SLV      | SLV261204C00040000   |         6,835 |        519,460 | SLV270115P00036000   |        3,132 |       285,012 |
| SLV      | SLV261211C00040000   |         3,555 |        511,920 | SLV270115P00035000   |        3,865 |       270,550 |
| SMCI     | SMCI261204C00024000  |         3,968 |        730,112 | SMCI261218P00038000  |          237 |       290,325 |
| SMCI     | SMCI261204C00023500  |         1,203 |        281,502 | SMCI261218P00025500  |        1,279 |       203,361 |
| SMH      | SMH270115C00480000   |         1,208 |      2,341,104 | SMH270115P00450000   |          861 |     2,234,295 |
| SMH      | SMH270115C00245000   |            84 |      1,766,520 | SMH261218P00450000   |          934 |     1,541,100 |
| SMH      | SMH270115C00515000   |         1,997 |      1,677,480 | SMH270115P00400000   |        1,516 |     1,422,008 |
| SMH      | SMH261218C00455000   |           827 |      1,650,692 | SMH261218P00440000   |        1,077 |     1,357,020 |
| SNDK     | SNDK261204C00090000  |        23,919 |      7,965,027 | SNDK261218P00225000  |        1,523 |    20,811,795 |
| SNDK     | SNDK261218C00010000  |           585 |      4,741,425 | SNDK261218P00212500  |        1,523 |    18,915,660 |
| SNDK     | SNDK261218C00015000  |           480 |      3,633,600 | SNDK261218P00220000  |          206 |     2,632,680 |
| SNDK     | SNDK261211C00095000  |         8,353 |      3,399,671 | SNDK261218P00181250  |          232 |     2,206,320 |
| SPY      | SPY261203C00740000   |        91,841 |     13,867,991 | SPY261202P00740000   |      745,312 |   125,212,416 |
| SPY      | SPY261202C00737000   |        89,150 |     11,589,500 | SPY261202P00741000   |      250,162 |    67,793,902 |
| SPY      | SPY261202C00738000   |       275,524 |     10,745,436 | SPY261202P00739000   |      697,478 |    53,705,806 |
| SPY      | SPY261204C00715000   |         4,146 |      9,884,064 | SPY261202P00742000   |       77,692 |    27,813,736 |
| TLT      | TLT270115C00082000   |        38,508 |      2,156,448 | TLT270115P00084000   |        3,598 |     1,583,120 |
| TLT      | TLT270115C00080000   |         5,520 |        690,000 | TLT261218P00080000   |        6,588 |       665,388 |
| TLT      | TLT261218C00080000   |         9,059 |        679,425 | TLT261204P00081500   |        1,765 |       294,755 |
| TLT      | TLT261218C00070000   |           548 |        549,096 | TLT261204P00080000   |        6,989 |       293,538 |
| TSLA     | TSLA261202C00420000  |        60,337 |     30,047,826 | TSLA261204P00420000  |       14,087 |     6,902,630 |
| TSLA     | TSLA261202C00422500  |        85,252 |     16,368,384 | TSLA261202P00425000  |       99,931 |     6,095,791 |
| TSLA     | TSLA261202C00417500  |        16,527 |     11,899,440 | TSLA261204P00425000  |        8,031 |     5,661,855 |
| TSLA     | TSLA261204C00420000  |        12,316 |     11,847,992 | TSLA261204P00422500  |        5,911 |     3,487,490 |
| TSLL     | TSLL261204C00012000  |         8,444 |        303,984 | TSLL261204P00012000  |        1,385 |        59,555 |
| TSM      | TSM261204C00250000   |           650 |      8,070,400 | TSM261218P00370000   |          734 |       928,510 |
| TSM      | TSM270115C00360000   |           694 |      2,071,590 | TSM270115P00360000   |          546 |       850,668 |
| TSM      | TSM270115C00370000   |           430 |      1,012,650 | TSM261218P00360000   |          655 |       563,300 |
| TSM      | TSM261218C00375000   |           688 |        856,560 | TSM261204P00370000   |          994 |       546,700 |
| UNH      | UNH261204C00360000   |         3,659 |      1,353,830 | UNH270115P00350000   |        1,997 |     2,626,055 |
| UNH      | UNH270115C00400000   |         2,370 |        981,180 | UNH261218P00355000   |          722 |       701,784 |
| UNH      | UNH261218C00360000   |           860 |        885,800 | UNH270115P00310000   |        2,052 |       603,288 |
| UNH      | UNH261211C00362500   |         1,262 |        731,960 | UNH261211P00355000   |          673 |       421,971 |
| WULF     | WULF270115C00018000  |        15,523 |        574,351 | WULF261218P00013000  |        5,147 |       524,994 |
| WULF     | WULF270115C00016000  |         7,087 |        517,351 | WULF270115P00010000  |        9,000 |       441,000 |
| WULF     | WULF261231C00014000  |         1,477 |        155,085 | WULF261218P00011000  |       10,224 |       327,168 |
| WULF     | WULF261218C00014000  |         1,894 |        138,262 | WULF261218P00014000  |        2,041 |       322,478 |
| XLF      | XLF270115C00058000   |         1,269 |        121,824 | XLF270115P00057000   |        2,529 |       293,364 |
| ^VIX     | VIX270120C00035000   |        72,541 |      4,860,247 | VIX261216P00020000   |       43,444 |     8,558,468 |
| ^VIX     | VIX261216C00019500   |        27,229 |      3,131,335 | VIX261216P00022000   |       14,765 |     5,315,400 |
| ^VIX     | VIX261216C00020000   |        19,951 |      2,054,953 | VIX261216P00021000   |       17,364 |     4,861,920 |
| ^VIX     | VIX270120C00020000   |         9,138 |      1,909,842 | VIX261216P00019000   |       35,539 |     4,691,148 |

## T3 — Top 3 OTM Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL270115C00365000  |         5,485 |      2,797,350 | AAPL261204P00350000  |       15,135 |     3,102,675 |
| AAPL     | AAPL261204C00352500  |        12,318 |      2,389,692 | AAPL261211P00345000  |        8,892 |     2,356,380 |
| AAPL     | AAPL270115C00355000  |         2,050 |      1,955,700 | AAPL270115P00350000  |        2,109 |     1,912,863 |
| AMZN     | AMZN270115C00265000  |         6,756 |      7,803,180 | AMZN270115P00260000  |        2,489 |     2,513,890 |
| AMZN     | AMZN270115C00270000  |         7,504 |      6,948,704 | AMZN270115P00240000  |        3,078 |     1,185,030 |
| AMZN     | AMZN261204C00265000  |        20,765 |      4,526,770 | AMZN261204P00260000  |        5,151 |     1,071,408 |
| ARM      | ARM261231C00180000   |           805 |        994,175 | ARM261218P00160000   |        2,024 |     1,022,120 |
| ARM      | ARM270115C00200000   |         1,168 |        969,440 | ARM261218P00170000   |          330 |       297,000 |
| ARM      | ARM261224C00185000   |           804 |        727,620 | ARM261211P00155000   |        1,110 |       271,950 |
| AVGO     | AVGO261211C00350000  |         2,277 |      2,869,020 | AVGO261218P00340000  |          868 |     1,578,892 |
| AVGO     | AVGO261211C00360000  |         2,179 |      1,993,785 | AVGO261218P00330000  |          990 |     1,346,400 |
| AVGO     | AVGO261218C00360000  |         1,244 |      1,399,500 | AVGO261218P00310000  |        1,320 |       881,760 |
| BABA     | BABA270115C00100000  |         1,544 |        254,760 | BABA261218P00085000  |        1,570 |       262,190 |
| CLSK     | CLSK261211C00006000  |         9,245 |        323,575 | CLSK261218P00005500  |        1,711 |        73,573 |
| COIN     | COIN261218C00130000  |        10,928 |      1,169,296 | COIN261231P00100000  |        1,572 |       762,420 |
| COIN     | COIN261231C00110000  |           348 |        281,880 | COIN261231P00075000  |       10,921 |       644,339 |
| COIN     | COIN261204C00110000  |         1,307 |        244,409 | COIN270115P00090000  |        1,065 |       345,060 |
| CRWV     | CRWV261204C00053000  |        20,982 |      3,147,300 | CRWV270115P00047500  |       21,879 |     9,561,123 |
| CRWV     | CRWV270115C00070000  |        11,293 |      2,055,326 | CRWV261204P00052000  |       11,832 |     2,200,752 |
| CRWV     | CRWV261211C00053000  |         6,526 |      2,036,112 | CRWV261204P00051000  |        5,553 |       749,655 |
| GLD      | GLD270115C00360000   |        10,681 |      4,229,676 | GLD261218P00315000   |       10,198 |     1,611,284 |
| GLD      | GLD270115C00350000   |         4,119 |      2,677,350 | GLD270115P00310000   |        1,739 |       556,480 |
| GLD      | GLD270115C00375000   |        10,264 |      1,857,784 | GLD261224P00330000   |          527 |       311,457 |
| GOOG     | GOOG261204C00290000  |         5,982 |      1,657,014 | GOOG261204P00287500  |        3,584 |     1,010,688 |
| GOOG     | GOOG270115C00300000  |         1,787 |      1,631,531 | GOOG261204P00285000  |        3,754 |       694,490 |
| GOOG     | GOOG270115C00290000  |           788 |      1,066,952 | GOOG261204P00282500  |        2,988 |       349,596 |
| GOOGL    | GOOGL270115C00300000 |         7,390 |      7,833,400 | GOOGL261204P00290000 |        5,162 |     1,331,796 |
| GOOGL    | GOOGL261218C00300000 |         5,582 |      3,031,026 | GOOGL270115P00280000 |          831 |       656,490 |
| GOOGL    | GOOGL261204C00295000 |         8,042 |      1,720,988 | GOOGL270115P00270000 |        1,301 |       655,704 |
| IBIT     | IBIT270115C00035000  |        17,162 |      2,814,568 | IBIT261218P00033000  |        8,719 |       941,652 |
| IBIT     | IBIT270115C00037000  |         7,127 |        712,700 | IBIT261218P00031000  |       10,285 |       524,535 |
| IBIT     | IBIT261224C00035000  |         3,284 |        325,116 | IBIT261231P00030000  |        5,029 |       311,798 |
| INTC     | INTC261204C00061000  |        23,614 |      3,093,434 | INTC261204P00059000  |       16,111 |     1,304,991 |
| INTC     | INTC261204C00062000  |        26,847 |      2,469,924 | INTC261211P00060000  |        4,582 |     1,131,754 |
| INTC     | INTC270115C00070000  |         8,862 |      2,064,846 | INTC261204P00060000  |        8,834 |     1,104,250 |
| IONQ     | IONQ261211C00029000  |         2,432 |        401,280 | IONQ261218P00028000  |          820 |       137,760 |
| IONQ     | IONQ261211C00030000  |         2,900 |        371,200 | IONQ261218P00020000  |        3,584 |        39,424 |
| IREN     | IREN270115C00020000  |         2,371 |        308,230 | IREN261204P00016000  |        9,467 |       492,284 |
| IREN     | IREN261204C00016500  |         4,734 |        250,902 | IREN270115P00016000  |        1,207 |       282,438 |
| IREN     | IREN261218C00022000  |         8,723 |        244,244 | IREN261211P00015500  |        3,217 |       276,662 |
| MRVL     | MRVL261204C00155000  |        18,218 |      7,378,290 | MRVL270115P00145000  |        5,217 |     5,107,443 |
| MRVL     | MRVL261204C00160000  |        17,584 |      3,780,560 | MRVL261204P00150000  |        9,529 |     2,630,004 |
| MRVL     | MRVL261211C00155000  |         4,582 |      3,537,304 | MRVL261204P00152500  |        4,368 |     1,681,680 |
| MSTR     | MSTR261204C00085000  |        11,875 |      2,660,000 | MSTR261218P00080000  |        2,962 |     1,347,710 |
| MSTR     | MSTR261204C00084000  |         5,859 |      1,576,071 | MSTR261231P00050000  |       17,654 |     1,041,586 |
| MSTR     | MSTR270115C00100000  |         3,258 |      1,482,390 | MSTR261204P00080000  |        5,081 |       604,639 |
| NFLX     | NFLX270115C00065000  |         2,163 |        292,005 | NFLX261204P00060000  |        7,369 |       442,140 |
| NFLX     | NFLX261204C00061000  |         6,941 |        263,758 | NFLX270115P00055000  |        3,774 |       388,722 |
| NVDA     | NVDA270115C00170000  |        36,061 |     16,948,670 | NVDA261204P00150000  |       45,878 |    13,166,986 |
| NVDA     | NVDA261204C00155000  |        50,683 |     12,315,969 | NVDA261218P00150000  |       10,579 |     6,982,140 |
| NVDA     | NVDA261204C00152500  |        34,619 |     11,770,460 | NVDA270115P00150000  |        6,021 |     5,780,160 |
| QCOM     | QCOM261211C00175000  |         2,329 |        593,895 | QCOM261204P00165000  |          844 |       220,284 |
| QCOM     | QCOM261218C00170000  |           895 |        483,300 | QCOM261218P00150000  |          501 |        93,186 |
| QCOM     | QCOM270115C00175000  |           568 |        423,160 | QCOM261218P00165000  |          135 |        81,540 |
| QQQ      | QQQ261231C00715000   |        90,837 |     16,714,008 | QQQ261202P00666000   |      283,794 |    18,446,610 |
| QQQ      | QQQ270115C00700000   |        22,378 |     16,693,988 | QQQ270115P00665000   |        8,202 |    16,404,000 |
| QQQ      | QQQ270115C00690000   |         8,741 |      9,431,539 | QQQ261218P00650000   |       17,053 |    12,875,015 |
| RGTI     | RGTI270115C00012000  |         5,210 |        390,750 | RGTI270115P00010000  |          204 |        21,420 |
| RIOT     | RIOT261218C00022000  |        36,463 |      3,536,911 | RIOT270115P00018000  |        4,035 |       415,605 |
| RIOT     | RIOT261218C00025000  |        72,557 |      2,249,267 | RIOT261204P00020500  |        2,635 |       123,845 |
| RIOT     | RIOT261211C00022000  |        11,733 |        750,912 | RIOT261211P00020000  |        1,381 |       107,718 |
| RKLB     | RKLB270115C00060000  |         1,167 |        652,353 | RKLB270115P00055000  |          539 |       226,380 |
| RKLB     | RKLB261211C00060000  |         1,702 |        425,500 | RKLB261211P00056000  |          936 |       165,672 |
| RKLB     | RKLB261204C00059000  |         2,609 |        386,132 | RKLB261204P00057000  |        1,642 |       152,706 |
| SLV      | SLV270115C00043000   |         3,143 |        480,879 | SLV270115P00036000   |        3,132 |       285,012 |
| SLV      | SLV270115C00041000   |         1,193 |        267,232 | SLV270115P00035000   |        3,865 |       270,550 |
| SLV      | SLV261231C00041000   |         1,487 |        263,199 | SLV261218P00039000   |        2,302 |       253,220 |
| SMH      | SMH270115C00480000   |         1,208 |      2,341,104 | SMH270115P00450000   |          861 |     2,234,295 |
| SMH      | SMH270115C00515000   |         1,997 |      1,677,480 | SMH261218P00450000   |          934 |     1,541,100 |
| SMH      | SMH261204C00460000   |         1,460 |        803,000 | SMH270115P00400000   |        1,516 |     1,422,008 |
| SNDK     | SNDK261211C00095000  |         8,353 |      3,399,671 | SNDK261218P00085000  |        3,796 |     2,087,800 |
| SNDK     | SNDK270115C00100000  |         3,992 |      3,165,656 | SNDK261211P00085000  |        4,044 |     1,496,280 |
| SNDK     | SNDK261211C00100000  |        11,091 |      2,939,115 | SNDK261204P00085000  |        9,995 |     1,349,325 |
| SPY      | SPY261203C00740000   |        91,841 |     13,867,991 | SPY261203P00738000   |       65,829 |    14,021,577 |
| SPY      | SPY261231C00775000   |       102,522 |      9,432,024 | SPY261203P00737000   |       38,777 |     6,669,644 |
| SPY      | SPY261203C00739000   |        46,226 |      9,060,296 | SPY261202P00738000   |      590,817 |     6,498,987 |
| TLT      | TLT270115C00082000   |        38,508 |      2,156,448 | TLT261218P00079000   |        3,961 |       205,972 |
| TLT      | TLT270115C00080000   |         5,520 |        690,000 | TLT261218P00079500   |        2,320 |       169,360 |
| TLT      | TLT261218C00080000   |         9,059 |        679,425 | TLT261204P00079500   |        7,642 |       145,198 |
| TSLA     | TSLA261204C00425000  |        16,566 |     11,281,446 | TSLA261204P00420000  |       14,087 |     6,902,630 |
| TSLA     | TSLA261204C00430000  |        22,660 |     10,197,000 | TSLA261204P00422500  |        5,911 |     3,487,490 |
| TSLA     | TSLA270115C00500000  |        21,327 |      9,597,150 | TSLA270115P00420000  |        1,364 |     2,939,420 |
| TSLL     | TSLL261204C00012000  |         8,444 |        303,984 | TSLL261204P00011500  |        2,490 |        52,290 |
| TSM      | TSM261218C00375000   |           688 |        856,560 | TSM261218P00370000   |          734 |       928,510 |
| TSM      | TSM261204C00377500   |         1,800 |        675,000 | TSM270115P00360000   |          546 |       850,668 |
| TSM      | TSM270115C00380000   |           362 |        665,718 | TSM261218P00360000   |          655 |       563,300 |
| UNH      | UNH261204C00360000   |         3,659 |      1,353,830 | UNH270115P00350000   |        1,997 |     2,626,055 |
| UNH      | UNH270115C00400000   |         2,370 |        981,180 | UNH261218P00355000   |          722 |       701,784 |
| UNH      | UNH261218C00360000   |           860 |        885,800 | UNH270115P00310000   |        2,052 |       603,288 |
| WULF     | WULF270115C00018000  |        15,523 |        574,351 | WULF261218P00013000  |        5,147 |       524,994 |
| WULF     | WULF270115C00016000  |         7,087 |        517,351 | WULF270115P00010000  |        9,000 |       441,000 |
| WULF     | WULF261231C00014000  |         1,477 |        155,085 | WULF261218P00011000  |       10,224 |       327,168 |
| XLF      | XLF270115C00058000   |         1,269 |        121,824 | XLF270115P00057000   |        2,529 |       293,364 |
| ^VIX     | VIX270120C00035000   |        72,541 |      4,860,247 | VIX261216P00018000   |       51,724 |     3,672,404 |
| ^VIX     | VIX261216C00019500   |        27,229 |      3,131,335 | VIX261216P00017000   |       56,336 |     1,746,416 |
| ^VIX     | VIX261216C00020000   |        19,951 |      2,054,953 | VIX270120P00017500   |        5,500 |       341,000 |

*premium = volume × lastPrice × 100 · OTM = calls strike>spot, puts strike<spot · T4 uses the cleaned chain: ≥2 DTE, OTM only, leveraged ETFs folded into their underlying, ^VIX ratio inverted · Net Signed Premium = bought calls/sold puts minus sold calls/bought puts, side from lastPrice vs bid/ask (prints outside the closing quote are not signed) · generated by options-flow-pipeline*

---

**Data quality:** requested: 52 · fetched: 52 · failed: 0 · gated: 9 · stale volume: 23,004 contracts (47% of premium) dropped

_Signal check (next-day rank correlation, last 20 sessions): composite IC +0.064 (t +1.1, n=20) · flow_pct IC +0.002 (t +0.1, n=20) · trend_pct IC +0.055 (t +0.7, n=20)_

_Signal check, next 5 sessions (rank correlation, last 20 resolved sessions; windows overlap, so t is overstated): composite IC +0.103 (t +2.2, n=20) · flow_pct IC -0.125 (t -3.3, n=20) · trend_pct IC +0.171 (t +2.9, n=20)_