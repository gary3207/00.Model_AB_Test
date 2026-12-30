[한국어](classification.md) · English

# Classification rankings

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · [Overall rankings (cloud included)](overall.en.md) · [Coding rankings](coding.en.md) · [Reasoning rankings](reasoning.en.md) · [Summary rankings](summary.en.md) · **Classification rankings** · [Model details](models.en.md) · [Difficulty, speed and memory](performance.en.md) · [v4.2 scores by round](../ROUND_RESULTS.en.md) · [Benchmark and method](method.en.md)

Ranked by **majority passes → correct answers in the wrong format → shorter time → higher tok/s**. `(+10)` means ten more questions would pass if answers with the right content but the wrong format were accepted; they do not count as passed. Scores, times, and tokens on this page cover only this area.

## Open-weight rankings

### Scores

| Rank | Configuration | Effort | Passed / 30 | R1 | R2 | R3 | Passed 3/3 | Format only | Wrong | Unfinished |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | xhigh | **28** | 27 | 28 | 28 | 26 | 1 | 6 | 0 |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | xhigh | **26** (+1) | 26 | 23 | 22 | 17 | 4 | 15 | 0 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | xhigh | **23** (+1) | 24 | 18 | 25 | 15 | 3 | 20 | 0 |

Format only, wrong, and unfinished are totals over the 3 rounds.

### Time and speed

| Rank | Configuration | 3 rounds | R1 | R2 | R3 | Mean / question | Median / question | Longest question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 2 h 4 min | 38 min | 45 min | 41 min | 1 min 23 s | 30.0 s | 16 min 30 s<br>(L6-27) | 84.0 ‡ |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 52 min | 17 min | 17 min | 18 min | 34.5 s | 11.2 s | 6 min 15 s<br>(L6-27) | 253.2 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | 2 h 34 min | 52 min | 56 min | 46 min | 1 min 43 s | 35.3 s | 19 min 14 s<br>(L6-27) | 95.9 |

### Output tokens

| Rank | Configuration | 3 rounds | Mean / question | Median / question | Maximum |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 621,176 | 6,902 | 2,586 | 103,652 |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 812,354 | 9,026 | 3,118 | 114,613 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | 847,886 | 9,421 | 3,384 | 101,744 |

Reasoning tokens are included. Tokenizers differ, so token counts do not map directly to text length.

### Memory

| Configuration | Peak server RSS | R1 RSS | R2 RSS | R3 RSS | Peak system wired |
| --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 19.6 GiB (3.8%) | 19.6 | 19.6 | 19.6 | 26.1 GiB (5.1%) |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 38.5 GiB (7.5%) | 36.5 | 38.5 | 37.1 | 71.9 GiB (14.0%) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | 51.7 GiB (10.1%) | 51.4 | 51.7 | 51.3 | 42.5 GiB (8.3%) |

In GiB, with the share of 512 GiB in parentheses. Peaks of 30-second samples over the full 170-question run, because memory cannot be split by area. Wired is system-wide, so do not add it to RSS.

### Run settings

| Configuration | Quantization | Engine | Effort | Context | Output cap | KV cache | LoRA | DFlash | Memory limit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | INT4 | muse‑inference 0.1.0rc7 | xhigh | 1,000,000 | 393,216 | q4_gs32_zpf16 | — | on | — |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | Q4_K_M | Splash 1.8.1 | xhigh | 1,000,000 | 393,216 | int8 | on | on | 72G |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | Q4_K_M | llama.cpp b13146 | xhigh | 524,288 | 393,216 | engine default | on | — | — |

### Sampling

| Configuration | temperature | top_p | top_k | min_p | presence_penalty | repeat_penalty | seed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 1.0 | 0.95 | 64 | 0 | 0 | 1.0 | 42/43/44 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 1.0 | 0.95 | 20 | 0 | 0 | 1.0 | 42/43/44 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | 1.0 | 0.95 | 20 | 0 | 0 | 1.0 | 42/43/44 |

Open a configuration for its model files, revisions, and server arguments.

### Majority passes by level

Questions passed in at least 2 of 3 rounds. The number under each level is its question count; L1 is the easiest and L6 the hardest.

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 | Total<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 3 | 3 | 3 | 6 | 6 | 7 | 28 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 3 | 2 | 3 | 5 (+1) | 6 | 7 | 26 (+1) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | 2 (+1) | 1 | 2 | 6 | 7 | 5 | 23 (+1) |

### Unanimous passes by level (3/3)

Questions passed in all 3 rounds. A large gap from the majority count means results vary between rounds.

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 | Total<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 3 | 3 | 3 | 5 | 6 | 6 | 26 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 2 | 2 | 3 | 2 | 4 | 4 | 17 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | 2 | 1 | 1 | 5 | 4 | 2 | 15 |

## Overall rankings (cloud included)

### Scores

| Rank | Configuration | Effort | Passed / 30 | R1 | R2 | R3 | Passed 3/3 | Format only | Wrong | Unfinished |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md) | medium | **30** | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | xhigh | **30** | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 🥉 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md) | medium | **30** | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 4 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md) | high | **30** | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 5 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | high | **30** | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 6 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md) | xhigh | **30** | 29 | 29 | 29 | 27 | 0 | 3 | 0 |
| 7 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | xhigh | **30** | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 8 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | high | **30** | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 9 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md) | xhigh | **30** | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 10 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | xhigh | **30** | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 11 | [Claude Opus 5.6 (high)](models/opus56-high.en.md) | high | **29** | 29 | 29 | 29 | 28 | 0 | 3 | 0 |
| 12 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | medium | **29** | 29 | 29 | 29 | 28 | 0 | 3 | 0 |
| 13 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md) | high | **29** | 29 | 26 | 28 | 25 | 0 | 7 | 0 |
| 14 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md) | high | **29** | 26 | 28 | 29 | 24 | 0 | 7 | 0 |
| 15 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md) | xhigh | **29** | 29 | 28 | 30 | 28 | 0 | 3 | 0 |
| 16 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | medium | **28** | 28 | 28 | 27 | 27 | 0 | 7 | 0 |
| 17 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md) | medium | **28** | 28 | 29 | 27 | 26 | 0 | 6 | 0 |
| 18 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | xhigh | **28** | 27 | 28 | 28 | 26 | 1 | 6 | 0 |
| 19 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md) | medium | **27** | 24 | 26 | 28 | 23 | 0 | 12 | 0 |
| 20 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | xhigh | **26** (+1) | 26 | 23 | 22 | 17 | 4 | 15 | 0 |
| 21 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | xhigh | **23** (+1) | 24 | 18 | 25 | 15 | 3 | 20 | 0 |
| 22 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md) | xhigh | **22** (+2) | 24 | 23 | 21 | 17 | 5 | 17 | 0 |
| 23 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | high | **20** (+2) | 20 | 17 | 21 | 12 | 6 | 26 | 0 |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | medium | **16** (+3) | 17 | 16 | 17 | 12 | 6 | 34 | 0 |

Format only, wrong, and unfinished are totals over the 3 rounds.

### Time and speed

| Rank | Configuration | 3 rounds | R1 | R2 | R3 | Mean / question | Median / question | Longest question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md) | 10 min | 3 min | 3 min | 3 min | 6.6 s | 3.7 s | 48.0 s<br>(L6-26) | 90.5 ‡ |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | 10 min | 3 min | 3 min | 3 min | 6.8 s | 3.9 s | 56.7 s<br>(L6-27) | 78.8 ‡ |
| 🥉 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md) | 11 min | 4 min | 4 min | 3 min | 7.2 s | 3.4 s | 43.5 s<br>(L6-27) | 19.3 ‡ |
| 4 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md) | 13 min | 4 min | 4 min | 5 min | 8.7 s | 4.5 s | 1 min 42 s<br>(L6-27) | 106.1 ‡ |
| 5 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | 14 min | 5 min | 5 min | 5 min | 9.5 s | 7.1 s | 51.9 s<br>(L6-27) | 18.2 ‡ |
| 6 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md) | 18 min | 6 min | 6 min | 6 min | 11.7 s | 8.1 s | 1 min 9 s<br>(L6-26) | 20.3 ‡ |
| 7 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | 18 min | 6 min | 6 min | 6 min | 11.9 s | 7.8 s | 1 min 50 s<br>(L6-27) | 19.4 ‡ |
| 8 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | 18 min | 6 min | 6 min | 6 min | 12.1 s | 9.4 s | 55.2 s<br>(L6-27) | 11.1 ‡ |
| 9 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md) | 19 min | 7 min | 7 min | 6 min | 12.9 s | 6.7 s | 2 min 29 s<br>(L6-27) | 121.6 ‡ |
| 10 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | 21 min | 7 min | 7 min | 8 min | 13.8 s | 10.0 s | 1 min 22 s<br>(L6-27) | 12.9 ‡ |
| 11 | [Claude Opus 5.6 (high)](models/opus56-high.en.md) | 9 min | 3 min | 3 min | 3 min | 5.7 s | 3.7 s | 1 min 2 s<br>(L6-27) | 67.0 ‡ |
| 12 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | 11 min | 4 min | 3 min | 4 min | 7.3 s | 4.0 s | 42.6 s<br>(L6-26) | 13.8 ‡ |
| 13 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md) | 15 min | 5 min | 6 min | 5 min | 10.2 s | 7.0 s | 1 min 6 s<br>(L6-27) | 18.1 ‡ |
| 14 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md) | 31 min | 9 min | 12 min | 9 min | 20.7 s | 7.1 s | 4 min 38 s<br>(L6-26) | 207.3 ‡ |
| 15 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md) | 52 min | 15 min | 20 min | 18 min | 34.8 s | 10.5 s | 6 min 5 s<br>(L6-27) | 208.6 ‡ |
| 16 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | 7 min | 2 min | 3 min | 3 min | 5.0 s | 1.8 s | 36.9 s<br>(L6-27) | 51.2 ‡ |
| 17 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md) | 30 min | 10 min | 11 min | 9 min | 19.8 s | 7.3 s | 4 min 52 s<br>(L6-26) | 188.1 ‡ |
| 18 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 2 h 4 min | 38 min | 45 min | 41 min | 1 min 23 s | 30.0 s | 16 min 30 s<br>(L6-27) | 84.0 ‡ |
| 19 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md) | 12 min | 4 min | 3 min | 5 min | 7.7 s | 7.0 s | 50.3 s<br>(L6-27) | 17.7 ‡ |
| 20 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 52 min | 17 min | 17 min | 18 min | 34.5 s | 11.2 s | 6 min 15 s<br>(L6-27) | 253.2 |
| 21 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | 2 h 34 min | 52 min | 56 min | 46 min | 1 min 43 s | 35.3 s | 19 min 14 s<br>(L6-27) | 95.9 |
| 22 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md) | 53 min | 18 min | 19 min | 16 min | 35.4 s | 14.1 s | 8 min 26 s<br>(L6-27) | 35.4 ‡ |
| 23 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | 26 min | 9 min | 9 min | 8 min | 17.4 s | 11.5 s | 1 min 33 s<br>(L6-27) | 29.9 ‡ |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | 19 min | 6 min | 6 min | 6 min | 12.6 s | 11.1 s | 38.0 s<br>(L6-26) | 29.6 ‡ |

### Output tokens

| Rank | Configuration | 3 rounds | Mean / question | Median / question | Maximum |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md) | 72,117 | 801 | 332 | 8,075 |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | 62,927 | 699 | 295 | 7,971 |
| 🥉 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md) | 17,122 | 190 | 66 | 2,010 |
| 4 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md) | 109,437 | 1,216 | 482 | 20,289 |
| 5 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | 22,496 | 250 | 93 | 2,399 |
| 6 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md) | 31,780 | 353 | 150 | 3,344 |
| 7 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | 31,671 | 352 | 126 | 5,376 |
| 8 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | 17,779 | 198 | 92 | 1,825 |
| 9 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md) | 176,583 | 1,962 | 826 | 28,710 |
| 10 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | 25,427 | 283 | 124 | 3,608 |
| 11 | [Claude Opus 5.6 (high)](models/opus56-high.en.md) | 47,128 | 524 | 271 | 6,278 |
| 12 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | 11,758 | 131 | 70 | 1,294 |
| 13 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md) | 26,119 | 290 | 116 | 3,246 |
| 14 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md) | 453,633 | 5,040 | 1,440 | 66,068 |
| 15 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md) | 720,317 | 8,004 | 2,236 | 105,710 |
| 16 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | 39,720 | 441 | 84 | 4,979 |
| 17 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md) | 415,810 | 4,620 | 1,308 | 64,981 |
| 18 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 621,176 | 6,902 | 2,586 | 103,652 |
| 19 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md) | 16,675 | 185 | 93 | 2,625 |
| 20 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 812,354 | 9,026 | 3,118 | 114,613 |
| 21 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | 847,886 | 9,421 | 3,384 | 101,744 |
| 22 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md) | 150,121 | 1,668 | 430 | 27,662 |
| 23 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | 60,287 | 670 | 358 | 4,980 |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | 39,289 | 437 | 332 | 1,353 |

Reasoning tokens are included. Tokenizers differ, so token counts do not map directly to text length.

### Majority passes by level

Questions passed in at least 2 of 3 rounds. The number under each level is its question count; L1 is the easiest and L6 the hardest.

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 | Total<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md) | 3 | 3 | 3 | 6 | 7 | 7 | 29 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md) | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md) | 3 | 3 | 3 | 6 | 7 | 7 | 29 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md) | 3 | 3 | 3 | 6 | 7 | 7 | 29 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | 3 | 3 | 3 | 6 | 6 | 7 | 28 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md) | 3 | 3 | 3 | 6 | 6 | 7 | 28 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 3 | 3 | 3 | 6 | 6 | 7 | 28 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md) | 3 | 3 | 3 | 7 | 7 | 4 | 27 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 3 | 2 | 3 | 5 (+1) | 6 | 7 | 26 (+1) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | 2 (+1) | 1 | 2 | 6 | 7 | 5 | 23 (+1) |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md) | 3 | 3 | 3 | 6 | 3 (+2) | 4 | 22 (+2) |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | 3 | 3 | 3 | 6 | 2 (+2) | 3 | 20 (+2) |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | 3 | 3 | 2 | 3 (+2) | 5 (+1) | 0 | 16 (+3) |

### Unanimous passes by level (3/3)

Questions passed in all 3 rounds. A large gap from the majority count means results vary between rounds.

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 | Total<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md) | 3 | 3 | 3 | 6 | 7 | 5 | 27 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md) | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md) | 3 | 3 | 3 | 6 | 7 | 6 | 28 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md) | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md) | 3 | 3 | 3 | 5 | 7 | 4 | 25 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md) | 3 | 3 | 3 | 5 | 5 | 5 | 24 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md) | 3 | 3 | 3 | 6 | 6 | 7 | 28 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md) | 3 | 3 | 2 | 6 | 6 | 7 | 27 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md) | 3 | 3 | 3 | 5 | 6 | 6 | 26 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 3 | 3 | 3 | 5 | 6 | 6 | 26 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md) | 3 | 3 | 3 | 6 | 6 | 2 | 23 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 2 | 2 | 3 | 2 | 4 | 4 | 17 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md) | 2 | 1 | 1 | 5 | 4 | 2 | 15 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md) | 3 | 3 | 3 | 3 | 2 | 3 | 17 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | 3 | 3 | 3 | 3 | 0 | 0 | 12 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | 3 | 3 | 2 | 2 | 2 | 0 | 12 |

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
