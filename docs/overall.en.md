[한국어](overall.md) · English

# Overall rankings (cloud included)

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · **Overall rankings (cloud included)** · [Coding rankings](coding.en.md) · [Reasoning rankings](reasoning.en.md) · [Summary rankings](summary.en.md) · [Classification rankings](classification.en.md) · [Model details](models.en.md) · [Difficulty, speed and memory](performance.en.md) · [v4.2 scores by round](../ROUND_RESULTS.en.md) · [Benchmark and method](method.en.md)

All configurations, including the cloud models used for comparison. Memory and settings of local configurations are in [Open-weight rankings](open-weight.en.md).

Ranked by **majority passes → correct answers in the wrong format → shorter time → higher tok/s**. `(+10)` means ten more questions would pass if answers with the right content but the wrong format were accepted; they do not count as passed.

## Overall ranking

| Rank | Configuration | Coding<br>60 | Reasoning<br>50 | Summary<br>30 | Classification<br>30 | Overall<br>170 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | 60 | 50 | 30 | 30 | **170** | 1 h 26 min | 94.9 ‡ | — |
| 🥈 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | 60 | 50 | 30 | 30 | **170** | 2 h 29 min | 26.6 ‡ | — |
| 🥉 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md) | 59 (+1) | 50 | 30 | 30 | **169** (+1) | 2 h 8 min | 133.2 ‡ | — |
| 4 | [Claude Opus 5.6 (high)](models/opus56-high.en.md) | 60 | 50 | 30 | 29 | **169** | 1 h 10 min | 85.4 ‡ | — |
| 5 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | 60 | 49 | 30 | 30 | **169** | 1 h 56 min | 26.9 ‡ | — |
| 6 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | 60 | 49 | 30 | 30 | **169** | 3 h 0 min | 19.6 ‡ | — |
| 7 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md) | 60 | 48 | 30 | 30 | **168** | 1 h 30 min | 26.2 ‡ | — |
| 8 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | 60 | 49 | 30 | 28 | **167** | 1 h 4 min | 77.4 ‡ | — |
| 9 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | 60 | 47 | 30 | 30 | **167** | 2 h 8 min | 18.9 ‡ | — |
| 10 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md) | 56 (+4) | 50 | 30 | 30 | **166** (+4) | 1 h 29 min | 119.6 ‡ | — |
| 11 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 60 | 49 | 29 | 28 | **166** | 21 h 12 min | 77.1 ‡ | 19.6 GiB<br>(3.8%) |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md) | 60 | 44 | 30 | 30 | **164** | 2 h 5 min | 29.2 ‡ | — |
| 13 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md) | 60 | 45 (+3) | 29 | 29 | **163** (+3) | 4 h 37 min | 218.6 ‡ | — |
| 14 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | 60 | 44 | 30 | 29 | **163** | 1 h 18 min | 19.8 ‡ | — |
| 15 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md) | 60 | 45 (+2) | 28 (+1) | 29 | **162** (+3) | 6 h 18 min | 214.3 ‡ | — |
| 16 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md) | 51 (+9) | 49 | 30 | 30 | **160** (+9) | 1 h 7 min | 107.6 ‡ | — |
| 17 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md) | 60 | 43 (+3) | 28 (+1) | 28 | **159** (+4) | 4 h 2 min | 203.8 ‡ | — |
| 18 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md) | 60 | 37 | 29 (+1) | 29 | **155** (+1) | 1 h 28 min | 26.6 ‡ | — |
| 19 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md) | 60 | 37 | 29 (+1) | 27 | **153** (+1) | 1 h 9 min | 24.7 ‡ | — |
| 20 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md) | 57 | 34 | 27 | 22 (+2) | **140** (+2) | 7 h 52 min | 41.9 ‡ | — |
| 21 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 52 (+1) | 28 (+8) | 29 | 26 (+1) | **135** (+10) | 10 h 24 min | 275.9 | 38.5 GiB<br>(7.5%) |
| 22 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | 52 (+1) | 33 (+5) | 26 (+4) | 23 (+1) | **134** (+11) | 32 h 0 min | 95.3 | 51.7 GiB<br>(10.1%) |
| 23 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | 57 | 27 | 25 | 20 (+2) | **129** (+2) | 2 h 53 min | 39.1 ‡ | — |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | 50 | 25 | 29 | 16 (+3) | **120** (+3) | 1 h 55 min | 38.2 ‡ | — |

### Scores

| Rank | Configuration | Effort | Passed / 170 | R1 | R2 | R3 | Passed 3/3 | Format only | Wrong | Unfinished |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | xhigh | **170** | 170 | 170 | 169 | 169 | 0 | 1 | 0 |
| 🥈 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | xhigh | **170** | 170 | 169 | 169 | 168 | 0 | 2 | 0 |
| 🥉 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md) | xhigh | **169** (+1) | 168 | 168 | 166 | 164 | 7 | 1 | 0 |
| 4 | [Claude Opus 5.6 (high)](models/opus56-high.en.md) | high | **169** | 169 | 168 | 169 | 167 | 0 | 4 | 0 |
| 5 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | high | **169** | 169 | 168 | 168 | 166 | 0 | 5 | 0 |
| 6 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | xhigh | **169** | 169 | 170 | 169 | 169 | 0 | 2 | 0 |
| 7 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md) | medium | **168** | 164 | 168 | 164 | 159 | 0 | 14 | 0 |
| 8 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | medium | **167** | 167 | 165 | 166 | 163 | 2 | 10 | 0 |
| 9 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | high | **167** | 169 | 167 | 168 | 167 | 0 | 6 | 0 |
| 10 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md) | high | **166** (+4) | 164 | 165 | 167 | 161 | 13 | 1 | 0 |
| 11 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | xhigh | **166** | 160 | 161 | 163 | 150 | 1 | 22 | 3 |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md) | xhigh | **164** | 162 | 160 | 161 | 154 | 0 | 27 | 0 |
| 13 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md) | high | **163** (+3) | 160 | 160 | 162 | 152 | 9 | 12 | 7 |
| 14 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | medium | **163** | 161 | 166 | 164 | 160 | 0 | 19 | 0 |
| 15 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md) | xhigh | **162** (+3) | 162 | 160 | 164 | 158 | 8 | 7 | 9 |
| 16 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md) | medium | **160** (+9) | 156 | 159 | 159 | 147 | 28 | 8 | 0 |
| 17 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md) | medium | **159** (+4) | 153 | 161 | 158 | 146 | 9 | 24 | 5 |
| 18 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md) | high | **155** (+1) | 156 | 149 | 153 | 144 | 3 | 49 | 0 |
| 19 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md) | medium | **153** (+1) | 149 | 149 | 153 | 141 | 2 | 57 | 0 |
| 20 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md) | xhigh | **140** (+2) | 140 | 145 | 138 | 123 | 6 | 81 | 0 |
| 21 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | xhigh | **135** (+10) | 128 | 130 | 130 | 94 | 25 | 96 | 1 |
| 22 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | xhigh | **134** (+11) | 132 | 125 | 126 | 88 | 29 | 97 | 1 |
| 23 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | high | **129** (+2) | 122 | 120 | 131 | 99 | 7 | 130 | 0 |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | medium | **120** (+3) | 113 | 117 | 115 | 86 | 8 | 157 | 0 |

Format only, wrong, and unfinished are totals over the 3 rounds.

### Time and speed

| Rank | Configuration | 3 rounds | R1 | R2 | R3 | Mean / question | Median / question | Longest question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | 1 h 26 min | 29 min | 29 min | 28 min | 10.2 s | 4.4 s | 2 min 28 s<br>(L6-08) | 94.9 ‡ |
| 🥈 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | 2 h 29 min | 50 min | 48 min | 50 min | 17.5 s | 8.1 s | 4 min 24 s<br>(L6-08) | 26.6 ‡ |
| 🥉 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md) | 2 h 8 min | 42 min | 42 min | 44 min | 15.0 s | 7.3 s | 3 min 29 s<br>(L6-08) | 133.2 ‡ |
| 4 | [Claude Opus 5.6 (high)](models/opus56-high.en.md) | 1 h 10 min | 24 min | 23 min | 23 min | 8.3 s | 4.1 s | 1 min 53 s<br>(L6-08) | 85.4 ‡ |
| 5 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | 1 h 56 min | 40 min | 38 min | 38 min | 13.7 s | 7.1 s | 2 min 49 s<br>(L6-08) | 26.9 ‡ |
| 6 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | 3 h 0 min | 56 min | 1 h 1 min | 1 h 3 min | 21.2 s | 10.1 s | 4 min 56 s<br>(L5-01) | 19.6 ‡ |
| 7 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md) | 1 h 30 min | 30 min | 30 min | 30 min | 10.6 s | 5.7 s | 2 min 0 s<br>(L6-08) | 26.2 ‡ |
| 8 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | 1 h 4 min | 21 min | 21 min | 21 min | 7.5 s | 3.5 s | 1 min 49 s<br>(L6-08) | 77.4 ‡ |
| 9 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | 2 h 8 min | 41 min | 42 min | 45 min | 15.0 s | 8.5 s | 3 min 3 s<br>(L5-28) | 18.9 ‡ |
| 10 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md) | 1 h 29 min | 29 min | 29 min | 31 min | 10.4 s | 5.0 s | 2 min 39 s<br>(L6-08) | 119.6 ‡ |
| 11 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 21 h 12 min | 6 h 48 min | 7 h 10 min | 7 h 15 min | 2 min 30 s | 46.4 s | 28 min 53 s<br>(L6-12) | 77.1 ‡ |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md) | 2 h 5 min | 42 min | 41 min | 42 min | 14.6 s | 8.0 s | 2 min 16 s<br>(L6-08) | 29.2 ‡ |
| 13 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md) | 4 h 37 min | 1 h 31 min | 1 h 38 min | 1 h 28 min | 32.6 s | 9.0 s | 9 min 0 s<br>(L6-12) | 218.6 ‡ |
| 14 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | 1 h 18 min | 25 min | 26 min | 26 min | 9.1 s | 6.0 s | 1 min 52 s<br>(L6-12) | 19.8 ‡ |
| 15 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md) | 6 h 18 min | 2 h 0 min | 2 h 12 min | 2 h 6 min | 44.5 s | 13.7 s | 9 min 1 s<br>(L5-33) | 214.3 ‡ |
| 16 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md) | 1 h 7 min | 22 min | 22 min | 23 min | 7.9 s | 3.9 s | 2 min 10 s<br>(L6-12) | 107.6 ‡ |
| 17 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md) | 4 h 2 min | 1 h 19 min | 1 h 24 min | 1 h 19 min | 28.4 s | 8.1 s | 9 min 19 s<br>(L6-12) | 203.8 ‡ |
| 18 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md) | 1 h 28 min | 30 min | 30 min | 28 min | 10.3 s | 7.0 s | 1 min 18 s<br>(L5-39) | 26.6 ‡ |
| 19 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md) | 1 h 9 min | 23 min | 22 min | 24 min | 8.2 s | 6.5 s | 50.3 s<br>(L6-27) | 24.7 ‡ |
| 20 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md) | 7 h 52 min | 2 h 34 min | 2 h 56 min | 2 h 21 min | 55.5 s | 15.6 s | 14 min 10 s<br>(L5-33) | 41.9 ‡ |
| 21 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 10 h 24 min | 3 h 21 min | 3 h 33 min | 3 h 30 min | 1 min 13 s | 14.8 s | 18 min 6 s<br>(L5-26) | 275.9 |
| 22 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | 32 h 0 min | 9 h 57 min | 11 h 21 min | 10 h 43 min | 3 min 46 s | 48.2 s | 69 min 46 s<br>(L5-26) | 95.3 |
| 23 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | 2 h 53 min | 57 min | 57 min | 59 min | 20.3 s | 12.4 s | 2 min 13 s<br>(L6-09) | 39.1 ‡ |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | 1 h 55 min | 38 min | 37 min | 40 min | 13.5 s | 11.1 s | 50.0 s<br>(L6-04) | 38.2 ‡ |

### Output tokens

| Rank | Configuration | 3 rounds | Mean / question | Median / question | Maximum |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | 563,262 | 1,104 | 380 | 17,084 |
| 🥈 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | 359,844 | 706 | 176 | 13,058 |
| 🥉 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md) | 1,148,479 | 2,252 | 971 | 34,006 |
| 4 | [Claude Opus 5.6 (high)](models/opus56-high.en.md) | 435,681 | 854 | 323 | 12,445 |
| 5 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | 272,662 | 535 | 155 | 8,259 |
| 6 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | 313,678 | 615 | 167 | 7,663 |
| 7 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md) | 202,084 | 396 | 135 | 5,547 |
| 8 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | 380,933 | 747 | 278 | 11,556 |
| 9 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | 211,469 | 415 | 138 | 4,263 |
| 10 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md) | 749,948 | 1,470 | 606 | 24,438 |
| 11 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 5,113,926 | 10,027 | 3,435 | 110,472 |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md) | 305,451 | 599 | 204 | 6,128 |
| 13 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md) | 3,976,568 | 7,797 | 1,966 | 128,000 |
| 14 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | 130,544 | 256 | 110 | 4,035 |
| 15 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md) | 5,338,788 | 10,468 | 2,962 | 128,000 |
| 16 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md) | 523,049 | 1,026 | 441 | 19,782 |
| 17 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md) | 3,327,789 | 6,525 | 1,640 | 128,000 |
| 18 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md) | 194,855 | 382 | 161 | 3,779 |
| 19 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md) | 144,675 | 284 | 132 | 2,625 |
| 20 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md) | 1,463,072 | 2,869 | 617 | 47,059 |
| 21 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 10,005,058 | 19,618 | 3,845 | 393,216 |
| 22 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | 10,169,947 | 19,941 | 4,532 | 308,616 |
| 23 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | 466,404 | 915 | 452 | 7,161 |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | 290,315 | 569 | 382 | 2,724 |

Reasoning tokens are included. Tokenizers differ, so token counts do not map directly to text length.

## Majority passes by level

Questions passed in at least 2 of 3 rounds. The number under each level is its question count; L1 is the easiest and L6 the hardest.

| Configuration | L1<br>18 | L2<br>20 | L3<br>24 | L4<br>33 | L5<br>48 | L6<br>27 | Total<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md) | 18 | 20 | 24 | 33 | 47 (+1) | 27 | 169 (+1) |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md) | 18 | 20 | 24 | 32 | 48 | 27 | 169 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | 18 | 20 | 24 | 33 | 47 | 27 | 169 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | 18 | 20 | 24 | 33 | 48 | 26 | 169 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md) | 18 | 20 | 24 | 33 | 47 | 26 | 168 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | 18 | 19 | 24 | 32 | 47 | 27 | 167 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | 18 | 20 | 24 | 33 | 48 | 24 | 167 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md) | 18 | 20 | 24 | 32 (+1) | 46 (+2) | 26 (+1) | 166 (+4) |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 18 | 20 | 24 | 32 | 46 | 26 | 166 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md) | 18 | 20 | 24 | 32 | 47 | 23 | 164 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md) | 18 | 20 | 24 | 30 (+2) | 47 (+1) | 24 | 163 (+3) |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | 18 | 20 | 24 | 32 | 47 | 22 | 163 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md) | 18 | 20 | 24 | 30 (+2) | 47 | 23 (+1) | 162 (+3) |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md) | 18 | 20 | 24 | 30 (+3) | 43 (+4) | 25 (+2) | 160 (+9) |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md) | 18 | 20 | 24 | 29 (+2) | 45 (+1) | 23 (+1) | 159 (+4) |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md) | 18 | 20 | 23 | 32 | 42 | 20 (+1) | 155 (+1) |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md) | 18 | 20 | 24 | 32 | 42 | 17 (+1) | 153 (+1) |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md) | 18 | 20 | 23 | 30 | 31 (+2) | 18 | 140 (+2) |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 18 | 18 (+1) | 22 (+1) | 25 (+5) | 33 (+2) | 19 (+1) | 135 (+10) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | 17 (+1) | 18 | 22 (+1) | 26 (+4) | 36 (+2) | 15 (+3) | 134 (+11) |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | 18 | 20 | 21 | 29 | 27 (+2) | 14 | 129 (+2) |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | 18 | 18 | 22 | 26 (+2) | 27 (+1) | 9 | 120 (+3) |

## Unanimous passes by level (3/3)

Questions passed in all 3 rounds. A large gap from the majority count means results vary between rounds.

| Configuration | L1<br>18 | L2<br>20 | L3<br>24 | L4<br>33 | L5<br>48 | L6<br>27 | Total<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | 18 | 19 | 24 | 33 | 48 | 27 | 169 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | 18 | 20 | 24 | 33 | 47 | 26 | 168 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md) | 18 | 20 | 24 | 33 | 45 | 24 | 164 |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md) | 18 | 19 | 24 | 32 | 48 | 26 | 167 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | 18 | 20 | 24 | 32 | 46 | 26 | 166 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | 18 | 20 | 24 | 33 | 48 | 26 | 169 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md) | 18 | 20 | 24 | 31 | 44 | 22 | 159 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | 18 | 19 | 23 | 32 | 45 | 26 | 163 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | 18 | 20 | 24 | 33 | 48 | 24 | 167 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md) | 18 | 20 | 24 | 31 | 43 | 25 | 161 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 18 | 20 | 22 | 31 | 39 | 20 | 150 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md) | 18 | 20 | 24 | 30 | 42 | 20 | 154 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md) | 18 | 19 | 24 | 29 | 41 | 21 | 152 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | 18 | 20 | 24 | 32 | 46 | 20 | 160 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md) | 18 | 20 | 24 | 30 | 45 | 21 | 158 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md) | 18 | 20 | 24 | 28 | 37 | 20 | 147 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md) | 18 | 20 | 24 | 25 | 39 | 20 | 146 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md) | 18 | 20 | 22 | 27 | 40 | 17 | 144 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md) | 18 | 20 | 24 | 29 | 36 | 14 | 141 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md) | 17 | 19 | 20 | 26 | 27 | 14 | 123 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 16 | 16 | 12 | 17 | 23 | 10 | 94 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | 16 | 13 | 17 | 18 | 19 | 5 | 88 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | 17 | 20 | 16 | 21 | 19 | 6 | 99 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | 18 | 17 | 17 | 17 | 11 | 6 | 86 |

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
