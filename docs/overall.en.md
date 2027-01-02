[한국어](overall.md) · English

# Overall rankings (cloud included)

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · **Overall rankings (cloud included)** · [Coding rankings](coding.en.md) · [Reasoning rankings](reasoning.en.md) · [Summary rankings](summary.en.md) · [Classification rankings](classification.en.md) · [Model details](models.en.md) · [Difficulty, speed and memory](performance.en.md) · [v4.3 scores by round](../ROUND_RESULTS.en.md) · [Benchmark and method](method.en.md)

All configurations, including the cloud models used for comparison. Memory and settings of local configurations are in [Open-weight rankings](open-weight.en.md).

Scores are **the average number of questions passed over 3 rounds**, ranked by **average passes → average correct answers in the wrong format → shorter time → higher tok/s**. `(+1.3)` means an average of 1.3 answers per round had the right content but the wrong format; they do not count as passed.

Configurations marked **v4.3** re-answered the 59 questions reworded in v4.3 and keep their v4.2 results for the 111 unchanged questions. Unmarked configurations show v4.2 scores, so conditions differ slightly.

## Overall ranking

| Rank | Configuration | Coding<br>60 | Reasoning<br>50 | Summary<br>30 | Classification<br>30 | Overall<br>170 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 60.0 | 50.0 | 30.0 | 30.0 | **170.0** | 2 h 47 min | 21.1 ‡ | — |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 60.0 | 49.7 | 30.0 | 30.0 | **169.7** | 1 h 28 min | 89.5 ‡ | — |
| 🥉 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 59.7 | 49.7 | 30.0 | 29.7 | **169.0** | 2 h 29 min | 26.8 ‡ | — |
| 4 | [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 60.0 | 49.7 | 30.0 | 29.0 | **168.7** | 1 h 11 min | 82.3 ‡ | — |
| 5 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 60.0 | 49.0 | 29.3 | 30.0 | **168.3** | 1 h 28 min | 26.7 ‡ | — |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 60.0 | 48.3 | 30.0 | 30.0 | **168.3** | 1 h 55 min | 27.4 ‡ | — |
| 7 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 60.0 | 48.0 | 30.0 | 30.0 | **168.0** | 1 h 58 min | 19.2 ‡ | — |
| 8 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 57.3 (+2.7) | 50.0 | 30.0 | 30.0 | **167.3** (+2.7) | 2 h 9 min | 135.5 ‡ | — |
| 9 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 58.7 | 47.7 | 30.0 | 29.7 (+0.3) | **166.0** (+0.3) | 20 h 24 min | 72.2 | 41.2 GiB<br>(8.1%) |
| 10 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 55.7 (+4.3) | 49.7 | 30.0 | 30.0 | **165.3** (+4.3) | 1 h 32 min | 116.9 ‡ | — |
| 11 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 59.3 (+0.7) | 47.7 (+1.0) | 30.0 | 27.3 (+0.3) | **164.3** (+2.0) | 1 h 3 min | 75.1 ‡ | — |
| 12 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 59.7 | 46.7 (+0.3) | 28.3 (+0.7) | 29.3 | **164.0** (+1.0) | 6 h 7 min | 217.1 ‡ | — |
| 13 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 59.3 | 45.3 (+0.7) | 29.0 (+0.3) | 29.7 | **163.3** (+1.0) | 4 h 42 min | 216.2 ‡ | — |
| 14 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 58.0 | 47.3 | 29.3 | 28.7 | **163.3** | 21 h 0 min | 79.7 ‡ | 19.6 GiB<br>(3.8%) |
| 15 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 59.7 | 44.0 | 30.0 | 29.3 | **163.0** | 2 h 8 min | 30.1 ‡ | — |
| 16 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 60.0 | 43.7 | 30.0 | 29.0 | **162.7** | 1 h 11 min | 20.8 ‡ | — |
| 17 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 59.7 | 45.7 (+0.3) | 28.3 (+0.3) | 27.3 | **161.0** (+0.7) | 4 h 3 min | 205.1 ‡ | — |
| 18 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 50.0 (+9.3) | 48.0 | 29.3 | 29.7 | **157.0** (+9.3) | 1 h 7 min | 105.7 ‡ | — |
| 19 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 59.3 | 36.3 | 29.0 (+1.0) | 28.7 | **153.3** (+1.0) | 1 h 27 min | 26.1 ‡ | — |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 59.7 | 35.7 | 29.0 (+0.7) | 26.7 | **151.0** (+0.7) | 1 h 8 min | 25.6 ‡ | — |
| 21 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 57.7 | 34.3 | 27.7 | 21.7 (+2.3) | **141.3** (+2.3) | 7 h 35 min | 41.6 ‡ | — |
| 22 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 49.3 (+0.3) | 35.3 (+0.3) | 26.7 (+1.3) | 23.7 (+0.7) | **135.0** (+2.7) | 10 h 54 min | 278.7 | 38.5 GiB<br>(7.5%) |
| 23 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 47.7 (+0.7) | 34.7 (+1.3) | 25.7 (+2.3) | 23.7 | **131.7** (+4.3) | 32 h 14 min | 95.3 | 51.7 GiB<br>(10.1%) |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 53.7 | 27.7 | 25.0 | 20.0 (+1.7) | **126.3** (+1.7) | 2 h 54 min | 39.0 ‡ | — |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 48.3 | 24.7 | 27.3 | 16.7 (+1.3) | **117.0** (+1.3) | 1 h 55 min | 37.5 ‡ | — |

### Scores

| Rank | Configuration | Effort | Avg. passed / 170 | R1 | R2 | R3 | Majority | Unanimous (3/3) | Format only | Wrong | Unfinished |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **170.0** | 170 | 170 | 170 | 170 | 170 | 0 | 0 | 0 |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **169.7** | 170 | 170 | 169 | 170 | 169 | 0 | 1 | 0 |
| 🥉 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **169.0** | 168 | 170 | 169 | 170 | 167 | 0 | 3 | 0 |
| 4 | [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | high | **168.7** | 169 | 167 | 170 | 169 | 167 | 0 | 4 | 0 |
| 5 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | medium | **168.3** | 169 | 169 | 167 | 170 | 165 | 0 | 5 | 0 |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | high | **168.3** | 169 | 169 | 167 | 170 | 165 | 0 | 5 | 0 |
| 7 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | high | **168.0** | 167 | 167 | 170 | 170 | 164 | 0 | 6 | 0 |
| 8 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **167.3** (+2.7) | 168 | 168 | 166 | 169 | 164 | 8 | 0 | 0 |
| 9 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | xhigh | **166.0** (+0.3) | 163 | 169 | 166 | 169 | 159 | 1 | 11 | 0 |
| 10 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | high | **165.3** (+4.3) | 164 | 165 | 167 | 166 | 161 | 13 | 1 | 0 |
| 11 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | medium | **164.3** (+2.0) | 164 | 164 | 165 | 165 | 160 | 6 | 11 | 0 |
| 12 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **164.0** (+1.0) | 164 | 164 | 164 | 165 | 159 | 3 | 6 | 9 |
| 13 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | high | **163.3** (+1.0) | 163 | 162 | 165 | 165 | 158 | 3 | 8 | 9 |
| 14 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **163.3** | 163 | 163 | 164 | 167 | 155 | 0 | 17 | 3 |
| 15 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **163.0** | 166 | 163 | 160 | 166 | 156 | 0 | 21 | 0 |
| 16 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | medium | **162.7** | 164 | 163 | 161 | 163 | 157 | 0 | 22 | 0 |
| 17 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | medium | **161.0** (+0.7) | 162 | 163 | 158 | 165 | 149 | 2 | 22 | 3 |
| 18 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | medium | **157.0** (+9.3) | 156 | 159 | 156 | 160 | 145 | 28 | 11 | 0 |
| 19 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | high | **153.3** (+1.0) | 155 | 151 | 154 | 156 | 144 | 3 | 47 | 0 |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | medium | **151.0** (+0.7) | 150 | 150 | 153 | 153 | 144 | 2 | 55 | 0 |
| 21 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **141.3** (+2.3) | 139 | 143 | 142 | 140 | 123 | 7 | 79 | 0 |
| 22 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | xhigh | **135.0** (+2.7) | 128 | 139 | 138 | 145 | 99 | 8 | 96 | 1 |
| 23 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | xhigh | **131.7** (+4.3) | 134 | 129 | 132 | 140 | 92 | 13 | 102 | 0 |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | high | **126.3** (+1.7) | 124 | 123 | 132 | 132 | 102 | 5 | 126 | 0 |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | medium | **117.0** (+1.3) | 114 | 119 | 118 | 123 | 87 | 4 | 155 | 0 |

Format only, wrong, and unfinished are totals over the 3 rounds.

### Time and speed

| Rank | Configuration | 3 rounds | R1 | R2 | R3 | Mean / question | Median / question | Longest question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 2 h 47 min | 52 min | 57 min | 58 min | 19.6 s | 9.6 s | 4 min 56 s<br>(L5-01) | 21.1 ‡ |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 1 h 28 min | 29 min | 30 min | 29 min | 10.4 s | 4.8 s | 2 min 12 s<br>(L6-08) | 89.5 ‡ |
| 🥉 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 2 h 29 min | 48 min | 49 min | 52 min | 17.5 s | 8.4 s | 2 min 53 s<br>(L6-08) | 26.8 ‡ |
| 4 | [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 1 h 11 min | 23 min | 24 min | 24 min | 8.4 s | 4.5 s | 1 min 42 s<br>(L6-08) | 82.3 ‡ |
| 5 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 1 h 28 min | 29 min | 30 min | 29 min | 10.4 s | 5.6 s | 2 min 14 s<br>(L6-08) | 26.7 ‡ |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 1 h 55 min | 39 min | 37 min | 38 min | 13.5 s | 6.9 s | 2 min 38 s<br>(L6-08) | 27.4 ‡ |
| 7 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 1 h 58 min | 38 min | 39 min | 41 min | 13.9 s | 8.2 s | 3 min 3 s<br>(L5-28) | 19.2 ‡ |
| 8 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 2 h 9 min | 44 min | 42 min | 43 min | 15.1 s | 6.9 s | 3 min 45 s<br>(L6-12) | 135.5 ‡ |
| 9 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 20 h 24 min | 6 h 30 min | 6 h 52 min | 7 h 2 min | 2 min 24 s | 43.1 s | 31 min 27 s<br>(L6-12) | 72.2 |
| 10 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 1 h 32 min | 31 min | 30 min | 30 min | 10.8 s | 5.0 s | 2 min 49 s<br>(L6-08) | 116.9 ‡ |
| 11 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 1 h 3 min | 20 min | 21 min | 21 min | 7.4 s | 3.5 s | 1 min 24 s<br>(L6-08) | 75.1 ‡ |
| 12 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 6 h 7 min | 2 h 4 min | 2 h 7 min | 1 h 56 min | 43.1 s | 12.8 s | 9 min 22 s<br>(L6-08) | 217.1 ‡ |
| 13 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 4 h 42 min | 1 h 34 min | 1 h 32 min | 1 h 36 min | 33.2 s | 9.1 s | 9 min 4 s<br>(L5-33) | 216.2 ‡ |
| 14 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 21 h 0 min | 6 h 47 min | 6 h 51 min | 7 h 22 min | 2 min 28 s | 41.5 s | 68 min 23 s<br>(L6-12) | 79.7 ‡ |
| 15 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 2 h 8 min | 42 min | 44 min | 42 min | 15.1 s | 7.9 s | 4 min 7 s<br>(L6-08) | 30.1 ‡ |
| 16 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 1 h 11 min | 23 min | 24 min | 23 min | 8.3 s | 6.0 s | 1 min 0 s<br>(L6-08) | 20.8 ‡ |
| 17 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 4 h 3 min | 1 h 19 min | 1 h 18 min | 1 h 26 min | 28.5 s | 7.9 s | 9 min 21 s<br>(L6-08) | 205.1 ‡ |
| 18 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 1 h 7 min | 21 min | 22 min | 24 min | 7.9 s | 4.0 s | 2 min 25 s<br>(L6-12) | 105.7 ‡ |
| 19 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 1 h 27 min | 29 min | 30 min | 28 min | 10.3 s | 7.2 s | 1 min 0 s<br>(L6-27) | 26.1 ‡ |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 1 h 8 min | 23 min | 22 min | 23 min | 8.0 s | 6.3 s | 55.9 s<br>(L6-27) | 25.6 ‡ |
| 21 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 7 h 35 min | 2 h 27 min | 2 h 35 min | 2 h 33 min | 53.5 s | 15.4 s | 13 min 38 s<br>(L5-33) | 41.6 ‡ |
| 22 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 10 h 54 min | 3 h 24 min | 3 h 45 min | 3 h 45 min | 1 min 17 s | 15.7 s | 18 min 6 s<br>(L5-26) | 278.7 |
| 23 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 32 h 14 min | 10 h 0 min | 11 h 19 min | 10 h 55 min | 3 min 48 s | 45.1 s | 69 min 46 s<br>(L5-26) | 95.3 |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 2 h 54 min | 59 min | 58 min | 56 min | 20.4 s | 12.5 s | 2 min 27 s<br>(L6-27) | 39.0 ‡ |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 1 h 55 min | 38 min | 38 min | 39 min | 13.5 s | 10.8 s | 50.0 s<br>(L6-04) | 37.5 ‡ |

### Output tokens

| Rank | Configuration | 3 rounds | Mean / question | Median / question | Maximum |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 315,970 | 620 | 170 | 7,663 |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 565,170 | 1,108 | 381 | 16,093 |
| 🥉 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 358,825 | 704 | 178 | 8,475 |
| 4 | [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 432,489 | 848 | 323 | 11,286 |
| 5 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 201,675 | 395 | 135 | 6,344 |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 269,120 | 528 | 152 | 7,607 |
| 7 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 206,551 | 405 | 134 | 4,314 |
| 8 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 1,191,209 | 2,336 | 944 | 37,714 |
| 9 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 4,744,350 | 9,303 | 3,068 | 120,931 |
| 10 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 747,789 | 1,466 | 609 | 23,859 |
| 11 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 369,106 | 724 | 280 | 9,329 |
| 12 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 5,279,802 | 10,353 | 2,922 | 128,000 |
| 13 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 3,987,344 | 7,818 | 1,932 | 128,000 |
| 14 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 5,121,225 | 10,042 | 3,208 | 226,350 |
| 15 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 321,080 | 630 | 202 | 13,483 |
| 16 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 128,491 | 252 | 112 | 2,744 |
| 17 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 3,346,892 | 6,563 | 1,590 | 128,000 |
| 18 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 491,122 | 963 | 428 | 18,395 |
| 19 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 189,264 | 371 | 162 | 3,020 |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 143,967 | 282 | 132 | 2,870 |
| 21 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 1,386,144 | 2,718 | 617 | 45,270 |
| 22 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 10,521,321 | 20,630 | 3,924 | 393,216 |
| 23 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 10,259,861 | 20,117 | 4,286 | 308,616 |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 468,457 | 919 | 452 | 7,938 |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 288,971 | 567 | 372 | 2,724 |

Reasoning tokens are included. Tokenizers differ, so token counts do not map directly to text length.

## Average passes by level

Questions passed, averaged over 3 rounds. The number under each level is its question count; L1 is the easiest and L6 the hardest.

| Configuration | L1<br>18 | L2<br>20 | L3<br>24 | L4<br>33 | L5<br>48 | L6<br>27 | Total<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 33.0 | 48.0 | 27.0 | 170.0 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 18.0 | 19.7 | 24.0 | 33.0 | 48.0 | 27.0 | 169.7 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 33.0 | 47.7 | 26.3 | 169.0 |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 18.0 | 19.7 | 24.0 | 32.3 | 48.0 | 26.7 | 168.7 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 33.0 | 48.0 | 25.3 | 168.3 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 32.7 | 47.7 | 26.0 | 168.3 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 32.7 | 47.3 | 26.0 | 168.0 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 33.0 | 46.3 (+1.7) | 26.0 (+1.0) | 167.3 (+2.7) |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 32.3 (+0.3) | 45.7 | 26.0 | 166.0 (+0.3) |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 31.7 (+1.3) | 45.7 (+2.0) | 26.0 (+1.0) | 165.3 (+4.3) |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 18.0 | 19.3 | 22.0 (+0.7) | 31.3 (+0.7) | 46.7 (+0.7) | 27.0 | 164.3 (+2.0) |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 32.7 (+0.3) | 46.3 | 23.0 (+0.7) | 164.0 (+1.0) |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 18.0 | 19.7 (+0.3) | 24.0 | 32.0 (+0.3) | 45.7 | 24.0 (+0.3) | 163.3 (+1.0) |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 18.0 | 20.0 | 23.3 | 33.0 | 44.7 | 24.3 | 163.3 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 23.7 | 32.0 | 45.7 | 23.7 | 163.0 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 33.0 | 46.0 | 21.7 | 162.7 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 18.0 | 19.7 | 23.7 | 29.7 (+0.3) | 45.7 | 24.3 (+0.3) | 161.0 (+0.7) |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 18.0 | 19.7 | 24.0 | 30.0 (+3.0) | 42.3 (+3.7) | 23.0 (+2.7) | 157.0 (+9.3) |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 22.7 | 30.7 | 42.0 | 20.0 (+1.0) | 153.3 (+1.0) |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 31.3 | 40.7 | 17.0 (+0.7) | 151.0 (+0.7) |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 18.0 | 19.7 | 22.0 | 29.3 (+1.3) | 35.7 (+1.0) | 16.7 | 141.3 (+2.3) |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 17.7 | 18.7 | 19.7 (+0.3) | 27.0 (+1.0) | 35.7 (+0.7) | 16.3 (+0.7) | 135.0 (+2.7) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 17.3 | 17.0 | 21.0 (+1.0) | 25.7 (+0.7) | 34.7 (+1.3) | 16.0 (+1.3) | 131.7 (+4.3) |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 20.7 | 26.7 (+0.7) | 29.3 (+1.0) | 11.7 | 126.3 (+1.7) |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 18.0 | 18.0 | 21.0 | 25.3 (+0.7) | 24.3 (+0.7) | 10.3 | 117.0 (+1.3) |

## Majority passes by level

Questions passed in at least 2 of 3 rounds.

| Configuration | L1<br>18 | L2<br>20 | L3<br>24 | L4<br>33 | L5<br>48 | L6<br>27 | Total<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 48 | 27 | 169 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 47 | 27 | 169 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 47 | 27 | 169 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 46 | 26 | 166 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 18 | 19 | 22 | 32 | 47 | 27 | 165 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 47 | 23 | 165 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 47 | 24 | 165 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 18 | 20 | 24 | 33 | 46 | 26 | 167 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 46 | 25 | 166 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 47 | 21 | 163 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 31 | 48 | 24 | 165 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 30 | 43 | 25 | 160 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 32 | 42 | 21 | 156 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 42 | 17 | 153 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 28 | 35 | 16 | 140 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 29 | 37 | 18 | 145 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 17 | 19 | 22 | 27 | 38 | 17 | 140 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 22 | 28 | 30 | 14 | 132 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 18 | 18 | 22 | 27 | 28 | 10 | 123 |

## Unanimous passes by level (3/3)

Questions passed in all 3 rounds. A large gap from the average means results vary between rounds.

| Configuration | L1<br>18 | L2<br>20 | L3<br>24 | L4<br>33 | L5<br>48 | L6<br>27 | Total<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 19 | 24 | 33 | 48 | 27 | 169 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 47 | 25 | 167 |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 18 | 19 | 24 | 32 | 48 | 26 | 167 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 22 | 165 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 47 | 24 | 165 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 46 | 24 | 164 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 45 | 24 | 164 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 31 | 42 | 24 | 159 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 31 | 43 | 25 | 161 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 18 | 19 | 21 | 30 | 45 | 27 | 160 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 44 | 21 | 159 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 18 | 19 | 24 | 31 | 43 | 23 | 158 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 18 | 20 | 22 | 33 | 41 | 21 | 155 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 30 | 44 | 21 | 156 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 43 | 19 | 157 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 18 | 19 | 23 | 25 | 41 | 23 | 149 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 18 | 19 | 24 | 28 | 37 | 19 | 145 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 21 | 28 | 40 | 17 | 144 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 29 | 38 | 15 | 144 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 18 | 19 | 19 | 28 | 27 | 12 | 123 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 17 | 16 | 12 | 20 | 26 | 8 | 99 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 17 | 13 | 18 | 17 | 19 | 8 | 92 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 18 | 20 | 16 | 21 | 21 | 6 | 102 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 18 | 16 | 17 | 20 | 10 | 6 | 87 |

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
