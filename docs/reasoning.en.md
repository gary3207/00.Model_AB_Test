[한국어](reasoning.md) · English

# Reasoning rankings

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · [Overall rankings (cloud included)](overall.en.md) · [Coding rankings](coding.en.md) · **Reasoning rankings** · [Summary rankings](summary.en.md) · [Classification rankings](classification.en.md) · [Model details](models.en.md) · [Difficulty, speed and memory](performance.en.md) · [v4.3 scores by round](../ROUND_RESULTS.en.md) · [Benchmark and method](method.en.md)

Scores are **the average number of questions passed over 3 rounds**, ranked by **average passes → average correct answers in the wrong format → shorter time → higher tok/s**. `(+1.3)` means an average of 1.3 answers per round had the right content but the wrong format; they do not count as passed.

Configurations marked **v4.3** re-answered the 59 questions reworded in v4.3 and keep their v4.2 results for the 111 unchanged questions. Unmarked configurations show v4.2 scores, so conditions differ slightly. Scores, times, and tokens on this page cover only this area.

## Open-weight rankings

### Scores

| Rank | Configuration | Effort | Avg. passed / 50 | R1 | R2 | R3 | Majority | Unanimous (3/3) | Format only | Wrong | Unfinished |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | xhigh | **47.7** | 46 | 49 | 48 | 49 | 44 | 0 | 7 | 0 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **47.3** | 47 | 47 | 48 | 49 | 44 | 0 | 8 | 0 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | xhigh | **35.3** (+0.3) | 35 | 34 | 37 | 37 | 25 | 1 | 43 | 0 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | xhigh | **34.7** (+1.3) | 33 | 32 | 39 | 36 | 22 | 4 | 42 | 0 |

Format only, wrong, and unfinished are totals over the 3 rounds.

### Time and speed

| Rank | Configuration | 3 rounds | R1 | R2 | R3 | Mean / question | Median / question | Longest question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 9 h 38 min | 3 h 4 min | 3 h 17 min | 3 h 17 min | 3 min 51 s | 53.4 s | 31 min 27 s<br>(L6-12) | 75.0 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 9 h 34 min | 3 h 0 min | 3 h 4 min | 3 h 30 min | 3 min 50 s | 49.6 s | 68 min 23 s<br>(L6-12) | 84.8 ‡ |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 4 h 50 min | 1 h 37 min | 1 h 40 min | 1 h 34 min | 1 min 56 s | 20.0 s | 15 min 1 s<br>(L6-12) | 254.3 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 13 h 21 min | 3 h 55 min | 4 h 57 min | 4 h 29 min | 5 min 20 s | 57.3 s | 38 min 35 s<br>(L6-10) | 95.0 |

### Output tokens

| Rank | Configuration | 3 rounds | Mean / question | Median / question | Maximum |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 2,262,335 | 15,082 | 3,886 | 120,931 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 2,416,888 | 16,113 | 4,168 | 226,350 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 4,335,424 | 28,903 | 5,345 | 209,143 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 4,256,260 | 28,375 | 5,410 | 188,833 |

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

| Configuration | L1<br>5 | L2<br>6 | L3<br>8 | L4<br>10 | L5<br>15 | L6<br>6 | Total<br>50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 9.7 | 13.7 | 5.3 | 47.7 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 14.0 | 4.3 | 47.3 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 5.0 | 5.3 | 6.0 | 7.7 (+0.3) | 9.3 | 2.0 | 35.3 (+0.3) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 4.3 | 5.3 | 6.0 (+0.3) | 6.7 | 10.0 (+1.0) | 2.3 | 34.7 (+1.3) |

### Majority passes by level

Questions passed in at least 2 of 3 rounds.

| Configuration | L1<br>5 | L2<br>6 | L3<br>8 | L4<br>10 | L5<br>15 | L6<br>6 | Total<br>50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 14 | 6 | 49 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 5 | 6 | 8 | 10 | 15 | 5 | 49 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 5 | 6 | 7 | 8 | 9 | 2 | 37 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 4 | 6 | 7 | 7 | 10 | 2 | 36 |

### Unanimous passes by level (3/3)

Questions passed in all 3 rounds. A large gap from the average means results vary between rounds.

| Configuration | L1<br>5 | L2<br>6 | L3<br>8 | L4<br>10 | L5<br>15 | L6<br>6 | Total<br>50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 9 | 12 | 4 | 44 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 5 | 6 | 8 | 10 | 12 | 3 | 44 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 5 | 4 | 3 | 5 | 7 | 1 | 25 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 4 | 4 | 4 | 3 | 6 | 1 | 22 |

## Overall rankings (cloud included)

### Scores

| Rank | Configuration | Effort | Avg. passed / 50 | R1 | R2 | R3 | Majority | Unanimous (3/3) | Format only | Wrong | Unfinished |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **50.0** | 50 | 50 | 50 | 50 | 50 | 0 | 0 | 0 |
| 🥈 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **50.0** | 50 | 50 | 50 | 50 | 50 | 0 | 0 | 0 |
| 🥉 | [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | high | **49.7** | 50 | 49 | 50 | 50 | 49 | 0 | 1 | 0 |
| 4 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **49.7** | 50 | 50 | 49 | 50 | 49 | 0 | 1 | 0 |
| 5 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | high | **49.7** | 49 | 50 | 50 | 50 | 49 | 0 | 1 | 0 |
| 6 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **49.7** | 49 | 50 | 50 | 50 | 49 | 0 | 1 | 0 |
| 7 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | medium | **49.0** | 49 | 49 | 49 | 50 | 47 | 0 | 3 | 0 |
| 8 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | high | **48.3** | 49 | 49 | 47 | 50 | 45 | 0 | 5 | 0 |
| 9 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | medium | **48.0** | 49 | 48 | 47 | 49 | 46 | 0 | 6 | 0 |
| 10 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | high | **48.0** | 47 | 47 | 50 | 50 | 44 | 0 | 6 | 0 |
| 11 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | medium | **47.7** (+1.0) | 48 | 48 | 47 | 48 | 45 | 3 | 4 | 0 |
| 12 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | xhigh | **47.7** | 46 | 49 | 48 | 49 | 44 | 0 | 7 | 0 |
| 13 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **47.3** | 47 | 47 | 48 | 49 | 44 | 0 | 8 | 0 |
| 14 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **46.7** (+0.3) | 46 | 48 | 46 | 47 | 45 | 1 | 0 | 9 |
| 15 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | medium | **45.7** (+0.3) | 46 | 47 | 44 | 48 | 39 | 1 | 9 | 3 |
| 16 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | high | **45.3** (+0.7) | 45 | 45 | 46 | 46 | 43 | 2 | 3 | 9 |
| 17 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **44.0** | 46 | 43 | 43 | 46 | 39 | 0 | 18 | 0 |
| 18 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | medium | **43.7** | 44 | 44 | 43 | 44 | 39 | 0 | 19 | 0 |
| 19 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | high | **36.3** | 38 | 34 | 37 | 37 | 31 | 0 | 41 | 0 |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | medium | **35.7** | 34 | 35 | 38 | 37 | 32 | 0 | 43 | 0 |
| 21 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | xhigh | **35.3** (+0.3) | 35 | 34 | 37 | 37 | 25 | 1 | 43 | 0 |
| 22 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | xhigh | **34.7** (+1.3) | 33 | 32 | 39 | 36 | 22 | 4 | 42 | 0 |
| 23 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | xhigh | **34.3** | 33 | 36 | 34 | 33 | 25 | 0 | 47 | 0 |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | high | **27.7** | 27 | 26 | 30 | 28 | 21 | 0 | 67 | 0 |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | medium | **24.7** | 22 | 25 | 27 | 27 | 15 | 0 | 76 | 0 |

Format only, wrong, and unfinished are totals over the 3 rounds.

### Time and speed

| Rank | Configuration | 3 rounds | R1 | R2 | R3 | Mean / question | Median / question | Longest question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 53 min | 17 min | 18 min | 18 min | 21.1 s | 10.8 s | 2 min 27 s<br>(L6-12) | 21.8 ‡ |
| 🥈 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 1 h 9 min | 24 min | 23 min | 23 min | 27.7 s | 8.5 s | 3 min 45 s<br>(L6-12) | 136.3 ‡ |
| 🥉 | [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 34 min | 11 min | 11 min | 12 min | 13.7 s | 5.6 s | 1 min 42 s<br>(L6-08) | 86.8 ‡ |
| 4 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 43 min | 14 min | 15 min | 14 min | 17.1 s | 5.6 s | 2 min 12 s<br>(L6-08) | 95.7 ‡ |
| 5 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 53 min | 18 min | 17 min | 18 min | 21.1 s | 6.6 s | 2 min 49 s<br>(L6-08) | 120.3 ‡ |
| 6 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 1 h 0 min | 19 min | 20 min | 20 min | 24.0 s | 9.6 s | 2 min 53 s<br>(L6-08) | 27.6 ‡ |
| 7 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 41 min | 13 min | 14 min | 14 min | 16.6 s | 7.9 s | 2 min 14 s<br>(L6-08) | 23.7 ‡ |
| 8 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 50 min | 17 min | 16 min | 17 min | 20.0 s | 8.7 s | 2 min 38 s<br>(L6-08) | 25.4 ‡ |
| 9 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 37 min | 11 min | 12 min | 14 min | 14.6 s | 5.5 s | 2 min 25 s<br>(L6-12) | 107.6 ‡ |
| 10 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 39 min | 13 min | 13 min | 13 min | 15.7 s | 8.5 s | 1 min 45 s<br>(L6-12) | 20.3 ‡ |
| 11 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 31 min | 10 min | 10 min | 10 min | 12.3 s | 5.5 s | 1 min 24 s<br>(L6-08) | 80.9 ‡ |
| 12 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 9 h 38 min | 3 h 4 min | 3 h 17 min | 3 h 17 min | 3 min 51 s | 53.4 s | 31 min 27 s<br>(L6-12) | 75.0 |
| 13 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 9 h 34 min | 3 h 0 min | 3 h 4 min | 3 h 30 min | 3 min 50 s | 49.6 s | 68 min 23 s<br>(L6-12) | 84.8 ‡ |
| 14 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 3 h 42 min | 1 h 16 min | 1 h 16 min | 1 h 10 min | 1 min 29 s | 18.4 s | 9 min 22 s<br>(L6-08) | 220.3 ‡ |
| 15 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 2 h 48 min | 54 min | 55 min | 59 min | 1 min 7 s | 11.3 s | 9 min 21 s<br>(L6-08) | 208.0 ‡ |
| 16 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 3 h 16 min | 1 h 6 min | 1 h 4 min | 1 h 6 min | 1 min 18 s | 12.7 s | 9 min 4 s<br>(L5-33) | 217.1 ‡ |
| 17 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 58 min | 18 min | 21 min | 19 min | 23.3 s | 10.6 s | 4 min 7 s<br>(L6-08) | 34.2 ‡ |
| 18 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 28 min | 9 min | 10 min | 9 min | 11.2 s | 8.0 s | 1 min 0 s<br>(L6-08) | 19.5 ‡ |
| 19 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 32 min | 11 min | 11 min | 10 min | 12.8 s | 9.6 s | 57.2 s<br>(L5-30) | 29.1 ‡ |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 22 min | 8 min | 7 min | 8 min | 8.9 s | 7.4 s | 38.7 s<br>(L5-31) | 21.7 ‡ |
| 21 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 4 h 50 min | 1 h 37 min | 1 h 40 min | 1 h 34 min | 1 min 56 s | 20.0 s | 15 min 1 s<br>(L6-12) | 254.3 |
| 22 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 13 h 21 min | 3 h 55 min | 4 h 57 min | 4 h 29 min | 5 min 20 s | 57.3 s | 38 min 35 s<br>(L6-10) | 95.0 |
| 23 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 4 h 33 min | 1 h 33 min | 1 h 33 min | 1 h 27 min | 1 min 49 s | 24.1 s | 13 min 38 s<br>(L5-33) | 44.7 ‡ |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 1 h 13 min | 25 min | 24 min | 23 min | 29.2 s | 19.9 s | 1 min 53 s<br>(L5-39) | 43.2 ‡ |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 41 min | 13 min | 13 min | 14 min | 16.3 s | 16.4 s | 40.7 s<br>(L5-14) | 40.1 ‡ |

### Output tokens

| Rank | Configuration | 3 rounds | Mean / question | Median / question | Maximum |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 110,328 | 736 | 202 | 6,922 |
| 🥈 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 666,623 | 4,444 | 1,168 | 37,714 |
| 🥉 | [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 213,289 | 1,422 | 494 | 11,286 |
| 4 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 285,352 | 1,902 | 545 | 16,093 |
| 5 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 443,123 | 2,954 | 842 | 23,859 |
| 6 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 147,943 | 986 | 238 | 8,475 |
| 7 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 97,126 | 648 | 163 | 6,344 |
| 8 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 119,540 | 797 | 186 | 7,607 |
| 9 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 271,849 | 1,812 | 614 | 18,395 |
| 10 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 77,596 | 517 | 162 | 4,314 |
| 11 | [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 185,026 | 1,234 | 459 | 9,329 |
| 12 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 2,262,335 | 15,082 | 3,886 | 120,931 |
| 13 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 2,416,888 | 16,113 | 4,168 | 226,350 |
| 14 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 3,269,112 | 21,794 | 3,900 | 128,000 |
| 15 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 2,373,518 | 15,823 | 2,283 | 128,000 |
| 16 | [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 2,812,739 | 18,752 | 2,716 | 128,000 |
| 17 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 155,803 | 1,039 | 340 | 13,483 |
| 18 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 50,169 | 334 | 122 | 2,744 |
| 19 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 66,625 | 444 | 238 | 3,020 |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 39,380 | 263 | 154 | 1,469 |
| 21 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 4,335,424 | 28,903 | 5,345 | 209,143 |
| 22 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 4,256,260 | 28,375 | 5,410 | 188,833 |
| 23 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 859,303 | 5,729 | 1,020 | 45,270 |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 205,241 | 1,368 | 755 | 6,082 |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 101,674 | 678 | 652 | 1,981 |

Reasoning tokens are included. Tokenizers differ, so token counts do not map directly to text length.

### Average passes by level

Questions passed, averaged over 3 rounds. The number under each level is its question count; L1 is the easiest and L6 the hardest.

| Configuration | L1<br>5 | L2<br>6 | L3<br>8 | L4<br>10 | L5<br>15 | L6<br>6 | Total<br>50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 15.0 | 6.0 | 50.0 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 15.0 | 6.0 | 50.0 |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 5.0 | 5.7 | 8.0 | 10.0 | 15.0 | 6.0 | 49.7 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 5.0 | 5.7 | 8.0 | 10.0 | 15.0 | 6.0 | 49.7 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 14.7 | 6.0 | 49.7 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 15.0 | 5.7 | 49.7 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 15.0 | 5.0 | 49.0 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 9.7 | 14.7 | 5.0 | 48.3 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 13.7 | 5.3 | 48.0 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 9.7 | 14.3 | 5.0 | 48.0 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 5.0 | 5.3 | 7.0 (+0.3) | 9.3 (+0.7) | 15.0 | 6.0 | 47.7 (+1.0) |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 9.7 | 13.7 | 5.3 | 47.7 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 14.0 | 4.3 | 47.3 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 9.7 (+0.3) | 14.0 | 4.0 | 46.7 (+0.3) |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 8.0 (+0.3) | 13.7 | 5.0 | 45.7 (+0.3) |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 5.0 | 5.7 (+0.3) | 8.0 | 9.0 (+0.3) | 13.7 | 4.0 | 45.3 (+0.7) |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 9.3 | 12.7 | 3.0 | 44.0 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 13.0 | 1.7 | 43.7 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 6.7 | 8.3 | 9.3 | 1.0 | 36.3 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 8.3 | 8.3 | 0.0 | 35.7 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 5.0 | 5.3 | 6.0 | 7.7 (+0.3) | 9.3 | 2.0 | 35.3 (+0.3) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 4.3 | 5.3 | 6.0 (+0.3) | 6.7 | 10.0 (+1.0) | 2.3 | 34.7 (+1.3) |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 5.0 | 5.7 | 6.7 | 8.7 | 7.7 | 0.7 | 34.3 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 6.0 | 7.0 | 3.7 | 0.0 | 27.7 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 5.0 | 4.7 | 6.0 | 6.7 | 2.3 | 0.0 | 24.7 |

### Majority passes by level

Questions passed in at least 2 of 3 rounds.

| Configuration | L1<br>5 | L2<br>6 | L3<br>8 | L4<br>10 | L5<br>15 | L6<br>6 | Total<br>50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 14 | 6 | 49 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 5 | 5 | 7 | 10 | 15 | 6 | 48 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 14 | 6 | 49 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 5 | 6 | 8 | 10 | 15 | 5 | 49 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 14 | 4 | 47 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 9 | 15 | 5 | 48 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 9 | 14 | 4 | 46 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 13 | 4 | 46 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 14 | 1 | 44 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 5 | 6 | 7 | 9 | 9 | 1 | 37 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 9 | 9 | 0 | 37 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 5 | 6 | 7 | 8 | 9 | 2 | 37 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 4 | 6 | 7 | 7 | 10 | 2 | 36 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 5 | 6 | 7 | 8 | 7 | 0 | 33 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 5 | 6 | 7 | 7 | 3 | 0 | 28 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 5 | 5 | 7 | 8 | 2 | 0 | 27 |

### Unanimous passes by level (3/3)

Questions passed in all 3 rounds. A large gap from the average means results vary between rounds.

| Configuration | L1<br>5 | L2<br>6 | L3<br>8 | L4<br>10 | L5<br>15 | L6<br>6 | Total<br>50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [Claude Opus 5.6 (high)](models/opus56-high.en.md)<br><sup>v4.3</sup> | 5 | 5 | 8 | 10 | 15 | 6 | 49 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 5 | 5 | 8 | 10 | 15 | 6 | 49 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 14 | 6 | 49 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 5 | 49 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 3 | 47 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 9 | 14 | 3 | 45 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 13 | 4 | 46 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 9 | 13 | 3 | 44 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.en.md)<br><sup>v4.3</sup> | 5 | 5 | 6 | 8 | 15 | 6 | 45 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 9 | 12 | 4 | 44 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 5 | 6 | 8 | 10 | 12 | 3 | 44 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 9 | 13 | 4 | 45 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 5 | 11 | 4 | 39 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.en.md)<br><sup>v4.3</sup> | 5 | 5 | 8 | 8 | 13 | 4 | 43 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 8 | 11 | 1 | 39 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 10 | 0 | 39 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | 5 | 6 | 5 | 7 | 8 | 0 | 31 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 6 | 7 | 0 | 32 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 5 | 4 | 3 | 5 | 7 | 1 | 25 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 4 | 4 | 4 | 3 | 6 | 1 | 22 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | 5 | 5 | 5 | 8 | 2 | 0 | 25 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | 5 | 6 | 3 | 5 | 2 | 0 | 21 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | 5 | 3 | 3 | 4 | 0 | 0 | 15 |

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
