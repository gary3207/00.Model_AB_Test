[한국어](summary.md) · English

# Summary rankings

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · [Overall rankings (cloud included)](overall.en.md) · [Coding rankings](coding.en.md) · [Reasoning rankings](reasoning.en.md) · **Summary rankings** · [Classification rankings](classification.en.md) · [Model details](models.en.md) · [Difficulty, speed and memory](performance.en.md) · [v4.3 scores by round](../ROUND_RESULTS.en.md) · [Benchmark and method](method.en.md)

Scores are **the average number of questions passed over 3 rounds**, ranked by **average passes → average correct answers in the wrong format → shorter time → higher tok/s**. `(+1.3)` means an average of 1.3 answers per round had the right content but the wrong format; they do not count as passed.

Configurations marked **v4.3** re-answered the 59 questions reworded in v4.3 and keep their v4.2 results for the 111 unchanged questions. Unmarked configurations show v4.2 scores, so conditions differ slightly. Scores, times, and tokens on this page cover only this area.

## Open-weight rankings

### Scores

| Rank | Configuration | Effort | Avg. passed / 30 | R1 | R2 | R3 | Majority | Unanimous (3/3) | Format only | Wrong | Unfinished |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **29.3** | 30 | 29 | 29 | 29 | 29 | 0 | 2 | 0 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | xhigh | **26.7** (+1.3) | 24 | 27 | 29 | 29 | 21 | 4 | 6 | 0 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | xhigh | **25.7** (+2.3) | 27 | 27 | 23 | 26 | 21 | 7 | 6 | 0 |

Format only, wrong, and unfinished are totals over the 3 rounds.

### Time and speed

| Rank | Configuration | 3 rounds | R1 | R2 | R3 | Mean / question | Median / question | Longest question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 54 min | 17 min | 18 min | 19 min | 36.2 s | 25.1 s | 2 min 24 s<br>(L6-20) | 74.3 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 51 min | 17 min | 18 min | 16 min | 33.9 s | 24.3 s | 2 min 0 s<br>(L6-20) | 86.3 ‡ |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 26 min | 6 min | 9 min | 10 min | 17.2 s | 10.4 s | 1 min 33 s<br>(L6-14) | 266.9 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 1 h 12 min | 21 min | 24 min | 27 min | 47.9 s | 30.6 s | 5 min 20 s<br>(L6-20) | 95.9 |

### Output tokens

| Rank | Configuration | 3 rounds | Mean / question | Median / question | Maximum |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 228,567 | 2,540 | 1,883 | 9,161 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 228,970 | 2,544 | 1,946 | 7,091 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 387,561 | 4,306 | 2,796 | 23,994 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 411,277 | 4,570 | 2,922 | 30,243 |

Reasoning tokens are included. Tokenizers differ, so token counts do not map directly to text length.

### Memory

| Configuration | Peak server RSS | R1 RSS | R2 RSS | R3 RSS | Peak system wired |
| --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 41.2 GiB (8.1%) | 41.0 | 41.2 | 41.2 | 43.2 GiB (8.4%) |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 19.6 GiB (3.8%) | 19.6 | 19.6 | 19.6 | 27.6 GiB (5.4%) |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 38.5 GiB (7.5%) | 36.5 | 38.5 | 37.1 | 71.9 GiB (14.0%) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 51.7 GiB (10.1%) | 51.4 | 51.7 | 51.6 | 42.5 GiB (8.3%) |

In GiB, with the share of 512 GiB in parentheses. Peaks of 30-second samples over the full 170-question run, because memory cannot be split by area. Wired is system-wide, so do not add it to RSS.

### Run settings

| Configuration | Quantization | Engine | Effort | Context | Output cap | KV cache | LoRA | DFlash | Memory limit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | UD-Q4_K_XL | llama.cpp b13494 | xhigh | 1,000,192 | 393,216 | engine default | — | on | — |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | INT4 | muse‑inference 0.1.0rc7 | xhigh | 1,000,000 | 393,216 | q4_gs32_zpf16 | — | on | — |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | Q4_K_M | Splash 1.8.1 | xhigh | 1,000,000 | 393,216 | int8 | on | on | 72G |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | Q4_K_M | llama.cpp b13146 | xhigh | 524,288 | 393,216 | engine default | on | — | — |

### Sampling

| Configuration | temperature | top_p | top_k | min_p | presence_penalty | repeat_penalty | seed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 1.0 | 0.95 | 64 | 0 | 0 | 1.0 | 42/43/44 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 1.0 | 0.95 | 64 | 0 | 0 | 1.0 | 42/43/44 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 1.0 | 0.95 | 20 | 0 | 0 | 1.0 | 42/43/44 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 1.0 | 0.95 | 20 | 0 | 0 | 1.0 | 42/43/44 |

Open a configuration for its model files, revisions, and server arguments.

### Average passes by level

Questions passed, averaged over 3 rounds. The number under each level is its question count; L1 is the easiest and L6 the hardest.

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 | Total<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.3 | 7.0 | 29.3 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 2.3 (+0.3) | 7.0 | 6.3 (+0.3) | 5.0 (+0.7) | 26.7 (+1.3) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 3.0 | 2.7 | 2.3 (+0.7) | 6.3 (+0.7) | 6.0 (+0.3) | 5.3 (+0.7) | 25.7 (+2.3) |

### Majority passes by level

Questions passed in at least 2 of 3 rounds.

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 | Total<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3 | 3 | 3 | 7 | 6 | 7 | 29 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 6 | 6 | 6 | 26 |

### Unanimous passes by level (3/3)

Questions passed in all 3 rounds. A large gap from the average means results vary between rounds.

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 | Total<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3 | 3 | 3 | 7 | 6 | 7 | 29 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 3 | 3 | 1 | 7 | 5 | 2 | 21 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 3 | 2 | 2 | 6 | 5 | 3 | 21 |

## Overall rankings (cloud included)

### Scores

| Rank | Configuration | Effort | Avg. passed / 30 | R1 | R2 | R3 | Majority | Unanimous (3/3) | Format only | Wrong | Unfinished |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | medium | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 🥈 | [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | high | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 🥉 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 4 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | high | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 5 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | medium | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | high | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 7 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 8 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 9 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 10 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | high | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 11 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 12 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 13 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | medium | **29.3** | 30 | 29 | 29 | 30 | 28 | 0 | 2 | 0 |
| 14 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | medium | **29.3** | 30 | 30 | 28 | 30 | 28 | 0 | 2 | 0 |
| 15 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **29.3** | 30 | 29 | 29 | 29 | 29 | 0 | 2 | 0 |
| 16 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | high | **29.0** (+1.0) | 29 | 29 | 29 | 29 | 29 | 3 | 0 | 0 |
| 17 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | medium | **29.0** (+0.7) | 29 | 29 | 29 | 29 | 28 | 2 | 1 | 0 |
| 18 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | high | **29.0** (+0.3) | 28 | 30 | 29 | 29 | 28 | 1 | 2 | 0 |
| 19 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **28.3** (+0.7) | 29 | 27 | 29 | 28 | 27 | 2 | 3 | 0 |
| 20 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | medium | **28.3** (+0.3) | 28 | 28 | 29 | 28 | 28 | 1 | 4 | 0 |
| 21 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **27.7** | 28 | 28 | 27 | 27 | 26 | 0 | 7 | 0 |
| 22 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | medium | **27.3** | 27 | 28 | 27 | 29 | 23 | 0 | 8 | 0 |
| 23 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | xhigh | **26.7** (+1.3) | 24 | 27 | 29 | 29 | 21 | 4 | 6 | 0 |
| 24 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | xhigh | **25.7** (+2.3) | 27 | 27 | 23 | 26 | 21 | 7 | 6 | 0 |
| 25 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | high | **25.0** | 26 | 24 | 25 | 25 | 23 | 0 | 15 | 0 |

Format only, wrong, and unfinished are totals over the 3 rounds.

### Time and speed

| Rank | Configuration | 3 rounds | R1 | R2 | R3 | Mean / question | Median / question | Longest question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 4 min | 1 min | 1 min | 1 min | 2.5 s | 1.8 s | 6.4 s<br>(L5-20) | 34.5 ‡ |
| 🥈 | [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 4 min | 1 min | 1 min | 1 min | 2.8 s | 1.8 s | 7.0 s<br>(L6-19) | 41.9 ‡ |
| 🥉 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 5 min | 2 min | 2 min | 2 min | 3.4 s | 3.2 s | 8.4 s<br>(L6-19) | 58.0 ‡ |
| 4 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 6 min | 2 min | 2 min | 2 min | 4.2 s | 3.8 s | 10.2 s<br>(L6-19) | 93.0 ‡ |
| 5 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 6 min | 2 min | 2 min | 2 min | 4.3 s | 3.5 s | 13.9 s<br>(L5-43) | 14.3 ‡ |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 7 min | 2 min | 2 min | 2 min | 4.8 s | 4.5 s | 13.7 s<br>(L6-17) | 20.5 ‡ |
| 7 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 9 min | 3 min | 3 min | 3 min | 6.2 s | 5.0 s | 15.4 s<br>(L6-19) | 113.7 ‡ |
| 8 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 10 min | 3 min | 3 min | 3 min | 6.8 s | 6.8 s | 15.0 s<br>(L5-43) | 16.4 ‡ |
| 9 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 11 min | 3 min | 3 min | 4 min | 7.1 s | 7.1 s | 13.0 s<br>(L6-19) | 14.9 ‡ |
| 10 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 11 min | 3 min | 4 min | 4 min | 7.6 s | 6.2 s | 32.4 s<br>(L4-20) | 10.7 ‡ |
| 11 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 14 min | 4 min | 4 min | 5 min | 9.2 s | 8.3 s | 32.5 s<br>(L4-29) | 11.8 ‡ |
| 12 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 54 min | 17 min | 18 min | 19 min | 36.2 s | 25.1 s | 2 min 24 s<br>(L6-20) | 74.3 |
| 13 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 5 min | 2 min | 2 min | 2 min | 3.3 s | 3.3 s | 7.6 s<br>(L6-19) | 79.9 ‡ |
| 14 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 6 min | 2 min | 2 min | 2 min | 3.7 s | 2.5 s | 13.9 s<br>(L6-14) | 23.0 ‡ |
| 15 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 51 min | 17 min | 18 min | 16 min | 33.9 s | 24.3 s | 2 min 0 s<br>(L6-20) | 86.3 ‡ |
| 16 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 8 min | 3 min | 3 min | 3 min | 5.5 s | 5.7 s | 10.3 s<br>(L6-19) | 16.5 ‡ |
| 17 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 7 min | 2 min | 2 min | 2 min | 4.9 s | 5.2 s | 10.9 s<br>(L6-14) | 18.5 ‡ |
| 18 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 11 min | 4 min | 4 min | 4 min | 7.7 s | 5.7 s | 21.4 s<br>(L6-14) | 190.4 ‡ |
| 19 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 18 min | 6 min | 6 min | 6 min | 12.2 s | 8.3 s | 38.0 s<br>(L6-20) | 189.7 ‡ |
| 20 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 10 min | 3 min | 3 min | 3 min | 6.7 s | 5.7 s | 17.0 s<br>(L6-19) | 166.8 ‡ |
| 21 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 22 min | 7 min | 7 min | 8 min | 14.4 s | 11.4 s | 48.7 s<br>(L6-20) | 27.1 ‡ |
| 22 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 15 min | 5 min | 5 min | 5 min | 9.9 s | 9.4 s | 28.6 s<br>(L6-19) | 24.7 ‡ |
| 23 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 26 min | 6 min | 9 min | 10 min | 17.2 s | 10.4 s | 1 min 33 s<br>(L6-14) | 266.9 |
| 24 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 1 h 12 min | 21 min | 24 min | 27 min | 47.9 s | 30.6 s | 5 min 20 s<br>(L6-20) | 95.9 |
| 25 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 17 min | 5 min | 6 min | 6 min | 11.4 s | 9.6 s | 38.9 s<br>(L6-19) | 25.3 ‡ |

### Output tokens

| Rank | Configuration | 3 rounds | Mean / question | Median / question | Maximum |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 12,016 | 134 | 60 | 623 |
| 🥈 | [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 15,828 | 176 | 67 | 749 |
| 🥉 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 21,061 | 234 | 176 | 866 |
| 4 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 40,327 | 448 | 339 | 1,377 |
| 5 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 5,727 | 64 | 49 | 160 |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 8,582 | 95 | 81 | 336 |
| 7 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 69,749 | 775 | 534 | 2,332 |
| 8 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 11,403 | 127 | 102 | 552 |
| 9 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 10,934 | 121 | 97 | 440 |
| 10 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 7,476 | 83 | 74 | 216 |
| 11 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 9,774 | 109 | 93 | 332 |
| 12 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 228,567 | 2,540 | 1,883 | 9,161 |
| 13 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 27,895 | 310 | 248 | 1,056 |
| 14 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 7,519 | 84 | 58 | 372 |
| 15 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 228,970 | 2,544 | 1,946 | 7,091 |
| 16 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 8,580 | 95 | 77 | 375 |
| 17 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 7,752 | 86 | 65 | 381 |
| 18 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 140,378 | 1,560 | 1,108 | 5,037 |
| 19 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 223,109 | 2,479 | 1,576 | 8,146 |
| 20 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 110,079 | 1,223 | 947 | 3,736 |
| 21 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 44,012 | 489 | 327 | 2,614 |
| 22 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 26,529 | 295 | 212 | 1,253 |
| 23 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 387,561 | 4,306 | 2,796 | 23,994 |
| 24 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 411,277 | 4,570 | 2,922 | 30,243 |
| 25 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 30,609 | 340 | 234 | 1,999 |

Reasoning tokens are included. Tokenizers differ, so token counts do not map directly to text length.

### Average passes by level

Questions passed, averaged over 3 rounds. The number under each level is its question count; L1 is the easiest and L6 the hardest.

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 | Total<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 6.3 | 29.3 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 6.3 | 29.3 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.3 | 7.0 | 29.3 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 6.0 (+1.0) | 29.0 (+1.0) |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 6.0 (+0.7) | 29.0 (+0.7) |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 6.0 (+0.3) | 29.0 (+0.3) |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 5.3 (+0.7) | 28.3 (+0.7) |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 5.3 (+0.3) | 28.3 (+0.3) |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.3 | 5.3 | 27.7 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 5.3 | 6.0 | 27.3 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 2.3 (+0.3) | 7.0 | 6.3 (+0.3) | 5.0 (+0.7) | 26.7 (+1.3) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 3.0 | 2.7 | 2.3 (+0.7) | 6.3 (+0.7) | 6.0 (+0.3) | 5.3 (+0.7) | 25.7 (+2.3) |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 5.0 | 4.0 | 25.0 |

### Majority passes by level

Questions passed in at least 2 of 3 rounds.

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 | Total<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3 | 3 | 3 | 7 | 6 | 7 | 29 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 6 | 5 | 27 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 6 | 7 | 29 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 6 | 6 | 6 | 26 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 5 | 4 | 25 |

### Unanimous passes by level (3/3)

Questions passed in all 3 rounds. A large gap from the average means results vary between rounds.

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 | Total<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3 | 3 | 3 | 7 | 6 | 7 | 29 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 4 | 27 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 6 | 4 | 26 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 3 | 4 | 23 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 3 | 3 | 1 | 7 | 5 | 2 | 21 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 3 | 2 | 2 | 6 | 5 | 3 | 21 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 4 | 3 | 23 |

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
