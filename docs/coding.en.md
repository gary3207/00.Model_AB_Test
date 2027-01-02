[한국어](coding.md) · English

# Coding rankings

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · [Overall rankings (cloud included)](overall.en.md) · **Coding rankings** · [Reasoning rankings](reasoning.en.md) · [Summary rankings](summary.en.md) · [Classification rankings](classification.en.md) · [Model details](models.en.md) · [Difficulty, speed and memory](performance.en.md) · [v4.3 scores by round](../ROUND_RESULTS.en.md) · [Benchmark and method](method.en.md)

Scores are **the average number of questions passed over 3 rounds**, ranked by **average passes → average correct answers in the wrong format → shorter time → higher tok/s**. `(+1.3)` means an average of 1.3 answers per round had the right content but the wrong format; they do not count as passed.

Configurations marked **v4.3** re-answered the 59 questions reworded in v4.3 and keep their v4.2 results for the 111 unchanged questions. Unmarked configurations show v4.2 scores, so conditions differ slightly. Scores, times, and tokens on this page cover only this area.

## Open-weight rankings

### Scores

| Rank | Configuration | Effort | Avg. passed / 60 | R1 | R2 | R3 | Majority | Unanimous (3/3) | Format only | Wrong | Unfinished |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | xhigh | **58.7** | 58 | 60 | 58 | 60 | 56 | 0 | 4 | 0 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **58.0** | 58 | 58 | 58 | 60 | 54 | 0 | 3 | 3 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | xhigh | **49.3** (+0.3) | 48 | 51 | 49 | 53 | 36 | 1 | 30 | 1 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | xhigh | **47.7** (+0.7) | 49 | 47 | 47 | 52 | 32 | 2 | 35 | 0 |

Format only, wrong, and unfinished are totals over the 3 rounds.

### Time and speed

| Rank | Configuration | 3 rounds | R1 | R2 | R3 | Mean / question | Median / question | Longest question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 8 h 4 min | 2 h 39 min | 2 h 41 min | 2 h 44 min | 2 min 41 s | 1 min 19 s | 12 min 42 s<br>(L6-06) | 64.3 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 8 h 52 min | 2 h 52 min | 2 h 56 min | 3 h 4 min | 2 min 57 s | 1 min 23 s | 16 min 8 s<br>(L6-03) | 65.0 ‡ |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 4 h 50 min | 1 h 27 min | 1 h 39 min | 1 h 44 min | 1 min 37 s | 17.2 s | 18 min 6 s<br>(L5-26) | 308.3 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 15 h 6 min | 4 h 54 min | 5 h 15 min | 4 h 57 min | 5 min 2 s | 1 min 9 s | 69 min 46 s<br>(L5-26) | 94.6 |

### Output tokens

| Rank | Configuration | 3 rounds | Mean / question | Median / question | Maximum |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 1,775,019 | 9,861 | 5,140 | 47,672 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 1,922,084 | 10,678 | 5,457 | 56,001 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 5,020,791 | 27,893 | 4,952 | 393,216 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 4,737,399 | 26,319 | 6,552 | 308,616 |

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

| Configuration | L1<br>7 | L2<br>8 | L3<br>10 | L4<br>9 | L5<br>19 | L6<br>7 | Total<br>60 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 18.0 | 6.7 | 58.7 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 7.0 | 8.0 | 9.3 | 9.0 | 18.3 | 6.3 | 58.0 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 7.0 | 7.7 | 8.3 | 7.7 | 13.7 (+0.3) | 5.0 | 49.3 (+0.3) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 7.0 | 7.3 | 10.0 | 7.0 | 13.0 | 3.3 (+0.7) | 47.7 (+0.7) |

### Majority passes by level

Questions passed in at least 2 of 3 rounds.

| Configuration | L1<br>7 | L2<br>8 | L3<br>10 | L4<br>9 | L5<br>19 | L6<br>7 | Total<br>60 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 14 | 5 | 53 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 8 | 15 | 4 | 52 |

### Unanimous passes by level (3/3)

Questions passed in all 3 rounds. A large gap from the average means results vary between rounds.

| Configuration | L1<br>7 | L2<br>8 | L3<br>10 | L4<br>9 | L5<br>19 | L6<br>7 | Total<br>60 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 16 | 6 | 56 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 7 | 8 | 8 | 9 | 17 | 5 | 54 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 7 | 7 | 5 | 5 | 9 | 3 | 36 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 7 | 6 | 10 | 4 | 5 | 0 | 32 |

## Overall rankings (cloud included)

### Scores

| Rank | Configuration | Effort | Avg. passed / 60 | R1 | R2 | R3 | Majority | Unanimous (3/3) | Format only | Wrong | Unfinished |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | high | **60.0** | 60 | 60 | 60 | 60 | 60 | 0 | 0 | 0 |
| 🥈 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | medium | **60.0** | 60 | 60 | 60 | 60 | 60 | 0 | 0 | 0 |
| 🥉 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **60.0** | 60 | 60 | 60 | 60 | 60 | 0 | 0 | 0 |
| 4 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | medium | **60.0** | 60 | 60 | 60 | 60 | 60 | 0 | 0 | 0 |
| 5 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | high | **60.0** | 60 | 60 | 60 | 60 | 60 | 0 | 0 | 0 |
| 6 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | high | **60.0** | 60 | 60 | 60 | 60 | 60 | 0 | 0 | 0 |
| 7 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **60.0** | 60 | 60 | 60 | 60 | 60 | 0 | 0 | 0 |
| 8 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | medium | **59.7** | 60 | 60 | 59 | 60 | 59 | 0 | 1 | 0 |
| 9 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | medium | **59.7** | 59 | 60 | 60 | 60 | 59 | 0 | 1 | 0 |
| 10 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **59.7** | 60 | 60 | 59 | 60 | 59 | 0 | 1 | 0 |
| 11 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **59.7** | 60 | 60 | 59 | 60 | 59 | 0 | 1 | 0 |
| 12 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **59.7** | 59 | 60 | 60 | 60 | 59 | 0 | 1 | 0 |
| 13 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | medium | **59.3** (+0.7) | 59 | 59 | 60 | 60 | 58 | 2 | 0 | 0 |
| 14 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | high | **59.3** | 59 | 59 | 60 | 60 | 58 | 0 | 2 | 0 |
| 15 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | high | **59.3** | 60 | 58 | 60 | 60 | 58 | 0 | 2 | 0 |
| 16 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | xhigh | **58.7** | 58 | 60 | 58 | 60 | 56 | 0 | 4 | 0 |
| 17 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **58.0** | 58 | 58 | 58 | 60 | 54 | 0 | 3 | 3 |
| 18 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **57.7** | 57 | 58 | 58 | 58 | 56 | 0 | 7 | 0 |
| 19 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **57.3** (+2.7) | 58 | 58 | 56 | 59 | 54 | 8 | 0 | 0 |
| 20 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | high | **55.7** (+4.3) | 55 | 55 | 57 | 56 | 52 | 13 | 0 | 0 |
| 21 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | high | **53.7** | 51 | 54 | 56 | 57 | 45 | 0 | 19 | 0 |
| 22 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | medium | **50.0** (+9.3) | 48 | 52 | 50 | 51 | 42 | 28 | 2 | 0 |
| 23 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | xhigh | **49.3** (+0.3) | 48 | 51 | 49 | 53 | 36 | 1 | 30 | 1 |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | medium | **48.3** | 48 | 51 | 46 | 51 | 38 | 0 | 35 | 0 |
| 25 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | xhigh | **47.7** (+0.7) | 49 | 47 | 47 | 52 | 32 | 2 | 35 | 0 |

Format only, wrong, and unfinished are totals over the 3 rounds.

### Time and speed

| Rank | Configuration | 3 rounds | R1 | R2 | R3 | Mean / question | Median / question | Longest question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 23 min | 8 min | 8 min | 8 min | 7.8 s | 4.2 s | 46.5 s<br>(L5-28) | 108.8 ‡ |
| 🥈 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 27 min | 9 min | 9 min | 9 min | 9.0 s | 7.2 s | 24.8 s<br>(L6-06) | 34.4 ‡ |
| 🥉 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 29 min | 10 min | 10 min | 10 min | 9.7 s | 5.6 s | 1 min 6 s<br>(L5-01) | 112.9 ‡ |
| 4 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 31 min | 10 min | 10 min | 10 min | 10.2 s | 6.4 s | 41.9 s<br>(L6-06) | 39.9 ‡ |
| 5 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 43 min | 15 min | 14 min | 14 min | 14.3 s | 7.1 s | 59.3 s<br>(L6-07) | 41.0 ‡ |
| 6 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 52 min | 17 min | 17 min | 18 min | 17.3 s | 9.2 s | 3 min 3 s<br>(L5-28) | 31.3 ‡ |
| 7 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 1 h 23 min | 26 min | 28 min | 29 min | 27.7 s | 13.0 s | 4 min 56 s<br>(L5-01) | 33.6 ‡ |
| 8 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 27 min | 9 min | 9 min | 9 min | 9.0 s | 6.2 s | 31.3 s<br>(L6-06) | 44.6 ‡ |
| 9 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 35 min | 12 min | 11 min | 12 min | 11.8 s | 9.0 s | 1 min 17 s<br>(L6-06) | 219.8 ‡ |
| 10 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 42 min | 14 min | 14 min | 14 min | 14.1 s | 8.1 s | 1 min 2 s<br>(L5-01) | 46.0 ‡ |
| 11 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 1 h 1 min | 19 min | 20 min | 22 min | 20.3 s | 9.7 s | 1 min 48 s<br>(L6-04) | 43.4 ‡ |
| 12 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 1 h 21 min | 26 min | 29 min | 26 min | 27.1 s | 16.3 s | 4 min 50 s<br>(L6-06) | 222.9 ‡ |
| 13 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 20 min | 7 min | 7 min | 7 min | 6.7 s | 3.5 s | 29.6 s<br>(L5-28) | 107.3 ‡ |
| 14 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 31 min | 11 min | 10 min | 10 min | 10.5 s | 6.7 s | 37.0 s<br>(L6-06) | 44.8 ‡ |
| 15 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 44 min | 14 min | 15 min | 15 min | 14.5 s | 11.1 s | 1 min 48 s<br>(L6-06) | 227.1 ‡ |
| 16 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 8 h 4 min | 2 h 39 min | 2 h 41 min | 2 h 44 min | 2 min 41 s | 1 min 19 s | 12 min 42 s<br>(L6-06) | 64.3 |
| 17 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 8 h 52 min | 2 h 52 min | 2 h 56 min | 3 h 4 min | 2 min 57 s | 1 min 23 s | 16 min 8 s<br>(L6-03) | 65.0 ‡ |
| 18 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 1 h 48 min | 32 min | 38 min | 38 min | 36.0 s | 15.1 s | 4 min 58 s<br>(L5-26) | 51.6 ‡ |
| 19 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 32 min | 11 min | 10 min | 11 min | 10.7 s | 8.1 s | 42.0 s<br>(L6-06) | 146.3 ‡ |
| 20 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 20 min | 7 min | 7 min | 7 min | 6.7 s | 5.4 s | 22.7 s<br>(L6-06) | 135.2 ‡ |
| 21 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 56 min | 18 min | 19 min | 19 min | 18.6 s | 12.2 s | 1 min 8 s<br>(L5-26) | 51.3 ‡ |
| 22 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 16 min | 5 min | 5 min | 5 min | 5.2 s | 4.0 s | 16.9 s<br>(L6-06) | 128.8 ‡ |
| 23 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 4 h 50 min | 1 h 27 min | 1 h 39 min | 1 h 44 min | 1 min 37 s | 17.2 s | 18 min 6 s<br>(L5-26) | 308.3 |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 41 min | 14 min | 14 min | 14 min | 13.8 s | 9.5 s | 50.0 s<br>(L6-04) | 48.6 ‡ |
| 25 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 15 h 6 min | 4 h 54 min | 5 h 15 min | 4 h 57 min | 5 min 2 s | 1 min 9 s | 69 min 46 s<br>(L5-26) | 94.6 |

### Output tokens

| Rank | Configuration | 3 rounds | Mean / question | Median / question | Maximum |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 155,739 | 865 | 468 | 4,741 |
| 🥈 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 60,815 | 338 | 240 | 1,138 |
| 🥉 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 197,991 | 1,100 | 640 | 7,456 |
| 4 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 79,043 | 439 | 244 | 2,038 |
| 5 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 117,291 | 652 | 288 | 2,896 |
| 6 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 103,799 | 577 | 286 | 3,766 |
| 7 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 171,165 | 951 | 396 | 7,663 |
| 8 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 77,091 | 428 | 266 | 1,689 |
| 9 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 464,626 | 2,581 | 1,980 | 17,754 |
| 10 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 123,080 | 684 | 363 | 3,314 |
| 11 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 168,735 | 937 | 370 | 5,338 |
| 12 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 1,100,982 | 6,117 | 3,664 | 68,720 |
| 13 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 131,970 | 733 | 400 | 3,165 |
| 14 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 89,217 | 496 | 288 | 1,989 |
| 15 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 594,427 | 3,302 | 2,492 | 25,162 |
| 16 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 1,775,019 | 9,861 | 5,140 | 47,672 |
| 17 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 1,922,084 | 10,678 | 5,457 | 56,001 |
| 18 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 342,008 | 1,900 | 764 | 16,504 |
| 19 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 282,258 | 1,568 | 1,179 | 6,550 |
| 20 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 166,118 | 923 | 728 | 3,530 |
| 21 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 168,521 | 936 | 599 | 3,722 |
| 22 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 125,790 | 699 | 519 | 2,597 |
| 23 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 5,020,791 | 27,893 | 4,952 | 393,216 |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 123,350 | 685 | 393 | 2,724 |
| 25 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 4,737,399 | 26,319 | 6,552 | 308,616 |

Reasoning tokens are included. Tokenizers differ, so token counts do not map directly to text length.

### Average passes by level

Questions passed, averaged over 3 rounds. The number under each level is its question count; L1 is the easiest and L6 the hardest.

| Configuration | L1<br>7 | L2<br>8 | L3<br>10 | L4<br>9 | L5<br>19 | L6<br>7 | Total<br>60 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 19.0 | 7.0 | 60.0 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 19.0 | 7.0 | 60.0 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 19.0 | 7.0 | 60.0 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 19.0 | 7.0 | 60.0 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 19.0 | 7.0 | 60.0 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 19.0 | 7.0 | 60.0 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 19.0 | 7.0 | 60.0 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 18.7 | 7.0 | 59.7 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 18.7 | 7.0 | 59.7 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 8.7 | 19.0 | 7.0 | 59.7 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 18.7 | 7.0 | 59.7 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 19.0 | 6.7 | 59.7 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 18.3 (+0.7) | 7.0 | 59.3 (+0.7) |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 8.3 | 19.0 | 7.0 | 59.3 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 18.3 | 7.0 | 59.3 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 18.0 | 6.7 | 58.7 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 7.0 | 8.0 | 9.3 | 9.0 | 18.3 | 6.3 | 58.0 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 9.7 | 9.0 | 17.0 | 7.0 | 57.7 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 17.3 (+1.7) | 6.0 (+1.0) | 57.3 (+2.7) |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 7.7 (+1.3) | 17.0 (+2.0) | 6.0 (+1.0) | 55.7 (+4.3) |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 9.0 | 8.0 | 16.0 | 5.7 | 53.7 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 6.0 (+3.0) | 14.7 (+3.7) | 4.3 (+2.7) | 50.0 (+9.3) |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 7.0 | 7.7 | 8.3 | 7.7 | 13.7 (+0.3) | 5.0 | 49.3 (+0.3) |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 7.0 | 7.3 | 9.7 | 8.3 | 13.3 | 2.7 | 48.3 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 7.0 | 7.3 | 10.0 | 7.0 | 13.0 | 3.3 (+0.7) | 47.7 (+0.7) |

### Majority passes by level

Questions passed in at least 2 of 3 rounds.

| Configuration | L1<br>7 | L2<br>8 | L3<br>10 | L4<br>9 | L5<br>19 | L6<br>7 | Total<br>60 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 17 | 7 | 58 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 18 | 7 | 59 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 8 | 17 | 6 | 56 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 7 | 8 | 9 | 9 | 17 | 7 | 57 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 6 | 15 | 5 | 51 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 14 | 5 | 53 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 7 | 7 | 10 | 9 | 16 | 2 | 51 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 8 | 15 | 4 | 52 |

### Unanimous passes by level (3/3)

Questions passed in all 3 rounds. A large gap from the average means results vary between rounds.

| Configuration | L1<br>7 | L2<br>8 | L3<br>10 | L4<br>9 | L5<br>19 | L6<br>7 | Total<br>60 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 18 | 7 | 59 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 18 | 7 | 59 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 8 | 19 | 7 | 59 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 18 | 7 | 59 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 6 | 59 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 17 | 7 | 58 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 7 | 19 | 7 | 58 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 17 | 7 | 58 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 16 | 6 | 56 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 7 | 8 | 8 | 9 | 17 | 5 | 54 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 7 | 8 | 9 | 9 | 16 | 7 | 56 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 16 | 4 | 54 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 7 | 15 | 5 | 52 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 7 | 8 | 8 | 6 | 13 | 3 | 45 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 4 | 10 | 3 | 42 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 7 | 7 | 5 | 5 | 9 | 3 | 36 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 7 | 7 | 9 | 7 | 6 | 2 | 38 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 7 | 6 | 10 | 4 | 5 | 0 | 32 |

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
