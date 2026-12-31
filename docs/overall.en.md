[한국어](overall.md) · English

# Overall rankings (cloud included)

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · **Overall rankings (cloud included)** · [Coding rankings](coding.en.md) · [Reasoning rankings](reasoning.en.md) · [Summary rankings](summary.en.md) · [Classification rankings](classification.en.md) · [Model details](models.en.md) · [Difficulty, speed and memory](performance.en.md) · [v4.3 scores by round](../ROUND_RESULTS.en.md) · [Benchmark and method](method.en.md)

All configurations, including the cloud models used for comparison. Memory and settings of local configurations are in [Open-weight rankings](open-weight.en.md).

Ranked by **majority passes → correct answers in the wrong format → shorter time → higher tok/s**. `(+10)` means ten more questions would pass if answers with the right content but the wrong format were accepted; they do not count as passed.

Configurations marked **v4.3** re-answered the 59 questions reworded in v4.3 and keep their v4.2 results for the 111 unchanged questions. Unmarked configurations show v4.2 scores, so conditions differ slightly.

## Overall ranking

| Rank | Configuration | Coding<br>60 | Reasoning<br>50 | Summary<br>30 | Classification<br>30 | Overall<br>170 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | 60 | 50 | 30 | 30 | **170** | 1 h 26 min | 94.9 ‡ | — |
| 🥈 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 60 | 50 | 30 | 30 | **170** | 1 h 28 min | 26.7 ‡ | — |
| 🥉 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | 60 | 50 | 30 | 30 | **170** | 2 h 29 min | 26.6 ‡ | — |
| 4 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 59 (+1) | 50 | 30 | 30 | **169** (+1) | 2 h 9 min | 135.5 ‡ | — |
| 5 | [Claude Opus 5.6 (high)](models/opus56-high.en.md) | 60 | 50 | 30 | 29 | **169** | 1 h 10 min | 85.4 ‡ | — |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | 60 | 49 | 30 | 30 | **169** | 1 h 56 min | 26.9 ‡ | — |
| 7 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | 60 | 49 | 30 | 30 | **169** | 3 h 0 min | 19.6 ‡ | — |
| 8 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | 60 | 49 | 30 | 28 | **167** | 1 h 4 min | 77.4 ‡ | — |
| 9 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | 60 | 47 | 30 | 30 | **167** | 2 h 8 min | 18.9 ‡ | — |
| 10 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 60 | 49 | 29 | 29 | **167** | 21 h 12 min | 77.1 ‡ | 19.6 GiB<br>(3.8%) |
| 11 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 56 (+4) | 50 | 30 | 30 | **166** (+4) | 1 h 32 min | 116.9 ‡ | — |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 60 | 46 | 30 | 30 | **166** | 2 h 8 min | 30.1 ‡ | — |
| 13 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 60 | 48 | 28 (+1) | 29 | **165** (+1) | 4 h 3 min | 205.1 ‡ | — |
| 14 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 60 | 47 | 28 (+1) | 30 | **165** (+1) | 6 h 7 min | 217.1 ‡ | — |
| 15 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 60 | 46 | 29 | 30 | **165** | 4 h 42 min | 216.2 ‡ | — |
| 16 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | 60 | 44 | 30 | 29 | **163** | 1 h 18 min | 19.8 ‡ | — |
| 17 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 51 (+9) | 49 | 30 | 30 | **160** (+9) | 1 h 7 min | 105.7 ‡ | — |
| 18 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 60 | 37 | 29 (+1) | 30 | **156** (+1) | 1 h 27 min | 26.1 ‡ | — |
| 19 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 60 | 37 | 29 (+1) | 27 | **153** (+1) | 1 h 8 min | 25.6 ‡ | — |
| 20 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 52 (+1) | 37 (+1) | 29 | 26 (+1) | **144** (+3) | 10 h 54 min | 278.7 | 38.5 GiB<br>(7.5%) |
| 21 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 52 (+1) | 36 (+1) | 26 (+4) | 26 | **140** (+6) | 32 h 14 min | 95.3 | 51.7 GiB<br>(10.1%) |
| 22 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 57 | 33 | 27 | 22 (+3) | **139** (+3) | 7 h 35 min | 41.6 ‡ | — |
| 23 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 57 | 28 | 25 | 22 (+2) | **132** (+2) | 2 h 54 min | 39.0 ‡ | — |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 50 | 27 | 29 | 16 (+2) | **122** (+2) | 1 h 55 min | 37.5 ‡ | — |

### Scores

| Rank | Configuration | Effort | Passed / 170 | R1 | R2 | R3 | Passed 3/3 | Format only | Wrong | Unfinished |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | xhigh | **170** | 170 | 170 | 169 | 169 | 0 | 1 | 0 |
| 🥈 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | medium | **170** | 169 | 169 | 167 | 165 | 0 | 5 | 0 |
| 🥉 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | xhigh | **170** | 170 | 169 | 169 | 168 | 0 | 2 | 0 |
| 4 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **169** (+1) | 168 | 168 | 166 | 164 | 8 | 0 | 0 |
| 5 | [Claude Opus 5.6 (high)](models/opus56-high.en.md) | high | **169** | 169 | 168 | 169 | 167 | 0 | 4 | 0 |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | high | **169** | 169 | 168 | 168 | 166 | 0 | 5 | 0 |
| 7 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | xhigh | **169** | 169 | 170 | 169 | 169 | 0 | 2 | 0 |
| 8 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | medium | **167** | 167 | 165 | 166 | 163 | 2 | 10 | 0 |
| 9 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | high | **167** | 169 | 167 | 168 | 167 | 0 | 6 | 0 |
| 10 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | xhigh | **167** | 161 | 162 | 163 | 151 | 1 | 20 | 3 |
| 11 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | high | **166** (+4) | 164 | 165 | 167 | 161 | 13 | 1 | 0 |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **166** | 166 | 163 | 160 | 156 | 0 | 21 | 0 |
| 13 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | medium | **165** (+1) | 162 | 163 | 158 | 149 | 2 | 22 | 3 |
| 14 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **165** (+1) | 164 | 164 | 164 | 159 | 3 | 6 | 9 |
| 15 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | high | **165** | 163 | 162 | 165 | 158 | 3 | 8 | 9 |
| 16 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | medium | **163** | 161 | 166 | 164 | 160 | 0 | 19 | 0 |
| 17 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | medium | **160** (+9) | 156 | 159 | 156 | 145 | 28 | 11 | 0 |
| 18 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | high | **156** (+1) | 155 | 151 | 154 | 144 | 3 | 47 | 0 |
| 19 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | medium | **153** (+1) | 150 | 150 | 153 | 144 | 2 | 55 | 0 |
| 20 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | xhigh | **144** (+3) | 128 | 139 | 137 | 99 | 8 | 97 | 1 |
| 21 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | xhigh | **140** (+6) | 134 | 129 | 132 | 92 | 13 | 102 | 0 |
| 22 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **139** (+3) | 138 | 142 | 141 | 122 | 7 | 82 | 0 |
| 23 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | high | **132** (+2) | 124 | 122 | 132 | 102 | 5 | 127 | 0 |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | medium | **122** (+2) | 113 | 118 | 118 | 87 | 4 | 157 | 0 |

Format only, wrong, and unfinished are totals over the 3 rounds.

### Time and speed

| Rank | Configuration | 3 rounds | R1 | R2 | R3 | Mean / question | Median / question | Longest question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | 1 h 26 min | 29 min | 29 min | 28 min | 10.2 s | 4.4 s | 2 min 28 s<br>(L6-08) | 94.9 ‡ |
| 🥈 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 1 h 28 min | 29 min | 30 min | 29 min | 10.4 s | 5.6 s | 2 min 14 s<br>(L6-08) | 26.7 ‡ |
| 🥉 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | 2 h 29 min | 50 min | 48 min | 50 min | 17.5 s | 8.1 s | 4 min 24 s<br>(L6-08) | 26.6 ‡ |
| 4 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 2 h 9 min | 44 min | 42 min | 43 min | 15.1 s | 6.9 s | 3 min 45 s<br>(L6-12) | 135.5 ‡ |
| 5 | [Claude Opus 5.6 (high)](models/opus56-high.en.md) | 1 h 10 min | 24 min | 23 min | 23 min | 8.3 s | 4.1 s | 1 min 53 s<br>(L6-08) | 85.4 ‡ |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | 1 h 56 min | 40 min | 38 min | 38 min | 13.7 s | 7.1 s | 2 min 49 s<br>(L6-08) | 26.9 ‡ |
| 7 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | 3 h 0 min | 56 min | 1 h 1 min | 1 h 3 min | 21.2 s | 10.1 s | 4 min 56 s<br>(L5-01) | 19.6 ‡ |
| 8 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | 1 h 4 min | 21 min | 21 min | 21 min | 7.5 s | 3.5 s | 1 min 49 s<br>(L6-08) | 77.4 ‡ |
| 9 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | 2 h 8 min | 41 min | 42 min | 45 min | 15.0 s | 8.5 s | 3 min 3 s<br>(L5-28) | 18.9 ‡ |
| 10 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 21 h 12 min | 6 h 48 min | 7 h 10 min | 7 h 15 min | 2 min 30 s | 46.4 s | 28 min 53 s<br>(L6-12) | 77.1 ‡ |
| 11 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 1 h 32 min | 31 min | 30 min | 30 min | 10.8 s | 5.0 s | 2 min 49 s<br>(L6-08) | 116.9 ‡ |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 2 h 8 min | 42 min | 44 min | 42 min | 15.1 s | 7.9 s | 4 min 7 s<br>(L6-08) | 30.1 ‡ |
| 13 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 4 h 3 min | 1 h 19 min | 1 h 18 min | 1 h 26 min | 28.5 s | 7.9 s | 9 min 21 s<br>(L6-08) | 205.1 ‡ |
| 14 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 6 h 7 min | 2 h 4 min | 2 h 7 min | 1 h 56 min | 43.1 s | 12.8 s | 9 min 22 s<br>(L6-08) | 217.1 ‡ |
| 15 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 4 h 42 min | 1 h 34 min | 1 h 32 min | 1 h 36 min | 33.2 s | 9.1 s | 9 min 4 s<br>(L5-33) | 216.2 ‡ |
| 16 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | 1 h 18 min | 25 min | 26 min | 26 min | 9.1 s | 6.0 s | 1 min 52 s<br>(L6-12) | 19.8 ‡ |
| 17 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 1 h 7 min | 21 min | 22 min | 24 min | 7.9 s | 4.0 s | 2 min 25 s<br>(L6-12) | 105.7 ‡ |
| 18 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 1 h 27 min | 29 min | 30 min | 28 min | 10.3 s | 7.2 s | 1 min 0 s<br>(L6-27) | 26.1 ‡ |
| 19 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 1 h 8 min | 23 min | 22 min | 23 min | 8.0 s | 6.3 s | 55.9 s<br>(L6-27) | 25.6 ‡ |
| 20 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 10 h 54 min | 3 h 24 min | 3 h 45 min | 3 h 45 min | 1 min 17 s | 15.7 s | 18 min 6 s<br>(L5-26) | 278.7 |
| 21 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 32 h 14 min | 10 h 0 min | 11 h 19 min | 10 h 55 min | 3 min 48 s | 45.1 s | 69 min 46 s<br>(L5-26) | 95.3 |
| 22 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 7 h 35 min | 2 h 27 min | 2 h 35 min | 2 h 33 min | 53.5 s | 15.4 s | 13 min 38 s<br>(L5-33) | 41.6 ‡ |
| 23 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 2 h 54 min | 59 min | 58 min | 56 min | 20.4 s | 12.5 s | 2 min 27 s<br>(L6-27) | 39.0 ‡ |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 1 h 55 min | 38 min | 38 min | 39 min | 13.5 s | 10.8 s | 50.0 s<br>(L6-04) | 37.5 ‡ |

### Output tokens

| Rank | Configuration | 3 rounds | Mean / question | Median / question | Maximum |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | 563,262 | 1,104 | 380 | 17,084 |
| 🥈 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 201,675 | 395 | 135 | 6,344 |
| 🥉 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | 359,844 | 706 | 176 | 13,058 |
| 4 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 1,191,209 | 2,336 | 944 | 37,714 |
| 5 | [Claude Opus 5.6 (high)](models/opus56-high.en.md) | 435,681 | 854 | 323 | 12,445 |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | 272,662 | 535 | 155 | 8,259 |
| 7 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | 313,678 | 615 | 167 | 7,663 |
| 8 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | 380,933 | 747 | 278 | 11,556 |
| 9 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | 211,469 | 415 | 138 | 4,263 |
| 10 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 5,113,926 | 10,027 | 3,435 | 110,472 |
| 11 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 747,789 | 1,466 | 609 | 23,859 |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 321,080 | 630 | 202 | 13,483 |
| 13 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 3,346,892 | 6,563 | 1,590 | 128,000 |
| 14 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 5,279,802 | 10,353 | 2,922 | 128,000 |
| 15 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 3,987,344 | 7,818 | 1,932 | 128,000 |
| 16 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | 130,544 | 256 | 110 | 4,035 |
| 17 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 491,122 | 963 | 428 | 18,395 |
| 18 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 189,264 | 371 | 162 | 3,020 |
| 19 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 143,967 | 282 | 132 | 2,870 |
| 20 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 10,521,321 | 20,630 | 3,924 | 393,216 |
| 21 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 10,259,861 | 20,117 | 4,286 | 308,616 |
| 22 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 1,386,144 | 2,718 | 617 | 45,270 |
| 23 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 468,457 | 919 | 452 | 7,938 |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 288,971 | 567 | 372 | 2,724 |

Reasoning tokens are included. Tokenizers differ, so token counts do not map directly to text length.

## Majority passes by level

Questions passed in at least 2 of 3 rounds. The number under each level is its question count; L1 is the easiest and L6 the hardest.

| Configuration | L1<br>18 | L2<br>20 | L3<br>24 | L4<br>33 | L5<br>48 | L6<br>27 | Total<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 47 (+1) | 27 | 169 (+1) |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md) | 18 | 20 | 24 | 32 | 48 | 27 | 169 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | 18 | 20 | 24 | 33 | 47 | 27 | 169 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | 18 | 20 | 24 | 33 | 48 | 26 | 169 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | 18 | 19 | 24 | 32 | 47 | 27 | 167 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | 18 | 20 | 24 | 33 | 48 | 24 | 167 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 18 | 20 | 24 | 33 | 46 | 26 | 167 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 (+1) | 46 (+2) | 26 (+1) | 166 (+4) |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 46 | 25 | 166 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 31 | 48 | 24 (+1) | 165 (+1) |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 47 | 23 (+1) | 165 (+1) |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 47 | 24 | 165 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | 18 | 20 | 24 | 32 | 47 | 22 | 163 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 30 (+3) | 43 (+4) | 25 (+2) | 160 (+9) |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 32 | 42 | 21 (+1) | 156 (+1) |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 42 | 17 (+1) | 153 (+1) |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 29 (+2) | 36 (+1) | 18 | 144 (+3) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 17 | 19 | 22 (+1) | 27 (+1) | 38 (+2) | 17 (+2) | 140 (+6) |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 28 (+2) | 34 (+1) | 16 | 139 (+3) |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 22 | 28 (+1) | 30 (+1) | 14 | 132 (+2) |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 18 | 18 | 22 | 27 (+1) | 27 (+1) | 10 | 122 (+2) |

## Unanimous passes by level (3/3)

Questions passed in all 3 rounds. A large gap from the majority count means results vary between rounds.

| Configuration | L1<br>18 | L2<br>20 | L3<br>24 | L4<br>33 | L5<br>48 | L6<br>27 | Total<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | 18 | 19 | 24 | 33 | 48 | 27 | 169 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 22 | 165 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | 18 | 20 | 24 | 33 | 47 | 26 | 168 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 45 | 24 | 164 |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md) | 18 | 19 | 24 | 32 | 48 | 26 | 167 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | 18 | 20 | 24 | 32 | 46 | 26 | 166 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | 18 | 20 | 24 | 33 | 48 | 26 | 169 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | 18 | 19 | 23 | 32 | 45 | 26 | 163 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | 18 | 20 | 24 | 33 | 48 | 24 | 167 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 18 | 20 | 22 | 32 | 39 | 20 | 151 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 31 | 43 | 25 | 161 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 30 | 44 | 21 | 156 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 18 | 19 | 23 | 25 | 41 | 23 | 149 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 44 | 21 | 159 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 18 | 19 | 24 | 31 | 43 | 23 | 158 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | 18 | 20 | 24 | 32 | 46 | 20 | 160 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 18 | 19 | 24 | 28 | 37 | 19 | 145 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 21 | 28 | 40 | 17 | 144 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 29 | 38 | 15 | 144 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 17 | 16 | 12 | 20 | 26 | 8 | 99 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 17 | 13 | 18 | 17 | 19 | 8 | 92 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 19 | 19 | 28 | 26 | 12 | 122 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 16 | 21 | 21 | 6 | 102 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 18 | 16 | 17 | 20 | 10 | 6 | 87 |

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
