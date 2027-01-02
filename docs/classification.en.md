[한국어](classification.md) · English

# Classification rankings

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · [Overall rankings (cloud included)](overall.en.md) · [Coding rankings](coding.en.md) · [Reasoning rankings](reasoning.en.md) · [Summary rankings](summary.en.md) · **Classification rankings** · [Model details](models.en.md) · [Difficulty, speed and memory](performance.en.md) · [v4.3 scores by round](../ROUND_RESULTS.en.md) · [Benchmark and method](method.en.md)

Scores are **the average number of questions passed over 3 rounds**, ranked by **average passes → average correct answers in the wrong format → shorter time → higher tok/s**. `(+1.3)` means an average of 1.3 answers per round had the right content but the wrong format; they do not count as passed.

Configurations marked **v4.3** re-answered the 59 questions reworded in v4.3 and keep their v4.2 results for the 111 unchanged questions. Unmarked configurations show v4.2 scores, so conditions differ slightly. Scores, times, and tokens on this page cover only this area.

## Open-weight rankings

### Scores

| Rank | Configuration | Effort | Avg. passed / 30 | R1 | R2 | R3 | Majority | Unanimous (3/3) | Format only | Wrong | Unfinished |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | xhigh | **29.7** (+0.3) | 29 | 30 | 30 | 30 | 29 | 1 | 0 | 0 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **28.7** | 28 | 29 | 29 | 29 | 28 | 0 | 4 | 0 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | xhigh | **23.7** (+0.7) | 21 | 27 | 23 | 26 | 17 | 2 | 17 | 0 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | xhigh | **23.7** | 25 | 23 | 23 | 26 | 17 | 0 | 19 | 0 |

Format only, wrong, and unfinished are totals over the 3 rounds.

### Time and speed

| Rank | Configuration | 3 rounds | R1 | R2 | R3 | Mean / question | Median / question | Longest question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 1 h 48 min | 30 min | 36 min | 42 min | 1 min 12 s | 32.4 s | 16 min 51 s<br>(L6-27) | 77.4 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 1 h 43 min | 39 min | 33 min | 32 min | 1 min 9 s | 29.0 s | 16 min 18 s<br>(L6-27) | 88.6 ‡ |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 48 min | 14 min | 16 min | 17 min | 31.8 s | 14.3 s | 7 min 27 s<br>(L6-27) | 252.1 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 2 h 36 min | 50 min | 44 min | 1 h 2 min | 1 min 44 s | 35.6 s | 27 min 41 s<br>(L6-27) | 95.9 |

### Output tokens

| Rank | Configuration | 3 rounds | Mean / question | Median / question | Maximum |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 478,429 | 5,316 | 2,374 | 78,636 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 553,283 | 6,148 | 2,505 | 104,047 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 777,545 | 8,639 | 3,438 | 161,012 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 854,925 | 9,499 | 3,397 | 141,174 |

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
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 6.7 (+0.3) | 7.0 | 7.0 | 29.7 (+0.3) |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.0 | 6.7 | 28.7 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 2.7 | 2.7 | 3.0 | 4.7 (+0.7) | 6.3 | 4.3 | 23.7 (+0.7) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 3.0 | 1.7 | 2.7 | 5.7 | 5.7 | 5.0 | 23.7 |

### Majority passes by level

Questions passed in at least 2 of 3 rounds.

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 | Total<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3 | 3 | 3 | 7 | 6 | 7 | 29 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 5 | 7 | 5 | 26 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 3 | 2 | 3 | 6 | 7 | 5 | 26 |

### Unanimous passes by level (3/3)

Questions passed in all 3 rounds. A large gap from the average means results vary between rounds.

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 | Total<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 6 | 7 | 7 | 29 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3 | 3 | 3 | 7 | 6 | 6 | 28 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 2 | 2 | 3 | 3 | 5 | 2 | 17 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 3 | 1 | 2 | 4 | 3 | 4 | 17 |

## Overall rankings (cloud included)

### Scores

| Rank | Configuration | Effort | Avg. passed / 30 | R1 | R2 | R3 | Majority | Unanimous (3/3) | Format only | Wrong | Unfinished |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | medium | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 🥉 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | high | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 4 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | high | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 5 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | high | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 6 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 7 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 8 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | xhigh | **29.7** (+0.3) | 29 | 30 | 30 | 30 | 29 | 1 | 0 | 0 |
| 9 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | medium | **29.7** | 29 | 30 | 30 | 30 | 29 | 0 | 1 | 0 |
| 10 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **29.7** | 29 | 30 | 30 | 30 | 29 | 0 | 1 | 0 |
| 11 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | high | **29.7** | 30 | 29 | 30 | 30 | 29 | 0 | 1 | 0 |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **29.3** | 30 | 30 | 28 | 30 | 28 | 0 | 2 | 0 |
| 13 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **29.3** | 30 | 29 | 29 | 30 | 28 | 0 | 2 | 0 |
| 14 | [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | high | **29.0** | 29 | 28 | 30 | 29 | 28 | 0 | 3 | 0 |
| 15 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | medium | **29.0** | 30 | 29 | 28 | 29 | 28 | 0 | 3 | 0 |
| 16 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | high | **28.7** | 29 | 29 | 28 | 30 | 26 | 0 | 4 | 0 |
| 17 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **28.7** | 28 | 29 | 29 | 29 | 28 | 0 | 4 | 0 |
| 18 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | medium | **27.3** (+0.3) | 27 | 27 | 28 | 27 | 27 | 1 | 7 | 0 |
| 19 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | medium | **27.3** | 29 | 28 | 25 | 29 | 23 | 0 | 8 | 0 |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | medium | **26.7** | 27 | 26 | 27 | 27 | 25 | 0 | 10 | 0 |
| 21 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | xhigh | **23.7** (+0.7) | 21 | 27 | 23 | 26 | 17 | 2 | 17 | 0 |
| 22 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | xhigh | **23.7** | 25 | 23 | 23 | 26 | 17 | 0 | 19 | 0 |
| 23 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **21.7** (+2.3) | 21 | 21 | 23 | 22 | 16 | 7 | 18 | 0 |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | high | **20.0** (+1.7) | 20 | 19 | 21 | 22 | 13 | 5 | 25 | 0 |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | medium | **16.7** (+1.3) | 17 | 15 | 18 | 16 | 11 | 4 | 36 | 0 |

Format only, wrong, and unfinished are totals over the 3 rounds.

### Time and speed

| Rank | Configuration | 3 rounds | R1 | R2 | R3 | Mean / question | Median / question | Longest question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 11 min | 3 min | 4 min | 4 min | 7.1 s | 3.3 s | 43.3 s<br>(L6-27) | 22.0 ‡ |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 11 min | 4 min | 4 min | 4 min | 7.3 s | 4.8 s | 50.4 s<br>(L6-27) | 61.9 ‡ |
| 🥉 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 13 min | 5 min | 4 min | 4 min | 8.5 s | 4.6 s | 1 min 15 s<br>(L6-27) | 100.4 ‡ |
| 4 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 14 min | 5 min | 5 min | 5 min | 9.5 s | 6.6 s | 1 min 2 s<br>(L6-27) | 18.5 ‡ |
| 5 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 15 min | 5 min | 5 min | 5 min | 10.1 s | 8.2 s | 44.7 s<br>(L6-27) | 13.7 ‡ |
| 6 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 17 min | 5 min | 6 min | 6 min | 11.5 s | 9.0 s | 1 min 7 s<br>(L6-27) | 16.8 ‡ |
| 7 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 18 min | 6 min | 5 min | 6 min | 11.9 s | 6.0 s | 2 min 12 s<br>(L6-27) | 131.1 ‡ |
| 8 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 1 h 48 min | 30 min | 36 min | 42 min | 1 min 12 s | 32.4 s | 16 min 51 s<br>(L6-27) | 77.4 |
| 9 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 10 min | 4 min | 3 min | 3 min | 6.6 s | 3.9 s | 49.0 s<br>(L6-27) | 87.6 ‡ |
| 10 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 18 min | 6 min | 6 min | 6 min | 12.1 s | 9.3 s | 1 min 41 s<br>(L6-27) | 18.2 ‡ |
| 11 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 31 min | 10 min | 11 min | 11 min | 20.5 s | 7.8 s | 3 min 41 s<br>(L6-26) | 199.1 ‡ |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 17 min | 6 min | 6 min | 6 min | 11.2 s | 7.8 s | 1 min 5 s<br>(L6-26) | 18.7 ‡ |
| 13 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 45 min | 15 min | 15 min | 14 min | 29.8 s | 9.1 s | 5 min 16 s<br>(L6-27) | 221.1 ‡ |
| 14 | [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 9 min | 3 min | 3 min | 3 min | 6.3 s | 4.7 s | 41.8 s<br>(L6-27) | 52.0 ‡ |
| 15 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 9 min | 3 min | 3 min | 3 min | 6.3 s | 3.8 s | 32.0 s<br>(L6-27) | 16.7 ‡ |
| 16 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 16 min | 5 min | 6 min | 5 min | 10.5 s | 7.7 s | 1 min 0 s<br>(L6-27) | 19.5 ‡ |
| 17 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 1 h 43 min | 39 min | 33 min | 32 min | 1 min 9 s | 29.0 s | 16 min 18 s<br>(L6-27) | 88.6 ‡ |
| 18 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 8 min | 3 min | 3 min | 3 min | 5.5 s | 2.2 s | 38.8 s<br>(L6-27) | 37.3 ‡ |
| 19 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 29 min | 9 min | 9 min | 11 min | 19.2 s | 6.7 s | 3 min 51 s<br>(L6-26) | 193.9 ‡ |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 12 min | 5 min | 3 min | 4 min | 7.8 s | 6.5 s | 55.9 s<br>(L6-27) | 19.9 ‡ |
| 21 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 48 min | 14 min | 16 min | 17 min | 31.8 s | 14.3 s | 7 min 27 s<br>(L6-27) | 252.1 |
| 22 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 2 h 36 min | 50 min | 44 min | 1 h 2 min | 1 min 44 s | 35.6 s | 27 min 41 s<br>(L6-27) | 95.9 |
| 23 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 52 min | 14 min | 17 min | 21 min | 34.8 s | 14.5 s | 6 min 38 s<br>(L6-26) | 31.5 ‡ |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 28 min | 10 min | 9 min | 9 min | 18.4 s | 12.0 s | 2 min 27 s<br>(L6-27) | 31.0 ‡ |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 18 min | 6 min | 6 min | 6 min | 11.9 s | 10.2 s | 31.1 s<br>(L6-23) | 30.0 ‡ |

### Output tokens

| Rank | Configuration | 3 rounds | Mean / question | Median / question | Maximum |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 17,987 | 200 | 80 | 2,103 |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 60,766 | 675 | 302 | 7,352 |
| 🥉 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 98,221 | 1,091 | 446 | 11,652 |
| 4 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 23,707 | 263 | 96 | 2,968 |
| 5 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 17,680 | 196 | 94 | 1,934 |
| 6 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 24,703 | 274 | 123 | 2,964 |
| 7 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 172,579 | 1,918 | 792 | 27,174 |
| 8 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 478,429 | 5,316 | 2,374 | 78,636 |
| 9 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 65,588 | 729 | 330 | 7,569 |
| 10 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 30,744 | 342 | 126 | 4,896 |
| 11 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 439,800 | 4,887 | 1,615 | 56,685 |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 31,263 | 347 | 140 | 3,408 |
| 13 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 686,599 | 7,629 | 1,862 | 98,266 |
| 14 | [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 47,633 | 529 | 258 | 5,851 |
| 15 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 11,780 | 131 | 69 | 1,162 |
| 16 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 24,842 | 276 | 112 | 2,884 |
| 17 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 553,283 | 6,148 | 2,505 | 104,047 |
| 18 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 40,094 | 445 | 80 | 5,208 |
| 19 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 398,669 | 4,430 | 1,280 | 59,856 |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 19,744 | 219 | 90 | 2,870 |
| 21 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 777,545 | 8,639 | 3,438 | 161,012 |
| 22 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 854,925 | 9,499 | 3,397 | 141,174 |
| 23 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 140,821 | 1,565 | 460 | 21,935 |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 64,086 | 712 | 362 | 7,938 |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 37,418 | 416 | 306 | 1,413 |

Reasoning tokens are included. Tokenizers differ, so token counts do not map directly to text length.

### Average passes by level

Questions passed, averaged over 3 rounds. The number under each level is its question count; L1 is the easiest and L6 the hardest.

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 | Total<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 6.7 (+0.3) | 7.0 | 7.0 | 29.7 (+0.3) |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 3.0 | 2.7 | 3.0 | 7.0 | 7.0 | 7.0 | 29.7 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 6.7 | 29.7 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.7 | 7.0 | 29.7 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 2.7 | 7.0 | 7.0 | 6.7 | 29.3 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.3 | 7.0 | 29.3 |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 6.3 | 7.0 | 6.7 | 29.0 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 6.0 | 29.0 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.7 | 6.0 | 28.7 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.0 | 6.7 | 28.7 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 2.0 (+0.3) | 6.0 | 6.3 | 7.0 | 27.3 (+0.3) |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 3.0 | 2.7 | 2.7 | 5.7 | 6.3 | 7.0 | 27.3 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.7 | 4.0 | 26.7 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 2.7 | 2.7 | 3.0 | 4.7 (+0.7) | 6.3 | 4.3 | 23.7 (+0.7) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 3.0 | 1.7 | 2.7 | 5.7 | 5.7 | 5.0 | 23.7 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 2.7 | 4.7 (+1.3) | 4.7 (+1.0) | 3.7 | 21.7 (+2.3) |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 2.7 | 4.7 (+0.7) | 4.7 (+1.0) | 2.0 | 20.0 (+1.7) |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 2.3 | 3.3 (+0.7) | 3.3 (+0.7) | 1.7 | 16.7 (+1.3) |

### Majority passes by level

Questions passed in at least 2 of 3 rounds.

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 | Total<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 6 | 7 | 7 | 29 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3 | 3 | 3 | 7 | 6 | 7 | 29 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 6 | 6 | 7 | 27 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 6 | 7 | 7 | 29 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 4 | 27 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 5 | 7 | 5 | 26 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 3 | 2 | 3 | 6 | 7 | 5 | 26 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 4 | 5 | 4 | 22 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 5 | 5 | 3 | 22 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 3 | 4 | 1 | 16 |

### Unanimous passes by level (3/3)

Questions passed in all 3 rounds. A large gap from the average means results vary between rounds.

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 | Total<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 6 | 7 | 7 | 29 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 3 | 2 | 3 | 7 | 7 | 7 | 29 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 6 | 7 | 29 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 7 | 7 | 6 | 28 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 5 | 7 | 28 |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 6 | 7 | 6 | 28 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 6 | 4 | 26 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3 | 3 | 3 | 7 | 6 | 6 | 28 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 6 | 6 | 7 | 27 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 3 | 2 | 2 | 4 | 5 | 7 | 23 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 6 | 3 | 25 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 2 | 2 | 3 | 3 | 5 | 2 | 17 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 3 | 1 | 2 | 4 | 3 | 4 | 17 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 4 | 3 | 1 | 16 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 3 | 2 | 0 | 13 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 2 | 1 | 0 | 11 |

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
