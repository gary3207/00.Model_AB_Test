[한국어](open-weight.md) · English

# Open-weight rankings

[← Home](../README.en.md) · **Open-weight rankings** · [Overall rankings (cloud included)](overall.en.md) · [Coding rankings](coding.en.md) · [Reasoning rankings](reasoning.en.md) · [Summary rankings](summary.en.md) · [Classification rankings](classification.en.md) · [Model details](models.en.md) · [Difficulty, speed and memory](performance.en.md) · [v4.3 scores by round](../ROUND_RESULTS.en.md) · [Benchmark and method](method.en.md)

Only configurations run on this Mac, without cloud models, with scores, times, tokens, memory, and settings.

Scores are **the average number of questions passed over 3 rounds**, ranked by **average passes → average correct answers in the wrong format → shorter time → higher tok/s**. `(+1.3)` means an average of 1.3 answers per round had the right content but the wrong format; they do not count as passed.

Configurations marked **v4.3** re-answered the 59 questions reworded in v4.3 and keep their v4.2 results for the 111 unchanged questions. Unmarked configurations show v4.2 scores, so conditions differ slightly.

## Overall ranking

| Rank | Configuration | Coding<br>60 | Reasoning<br>50 | Summary<br>30 | Classification<br>30 | Overall<br>170 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 58.7 | 47.7 | 30.0 | 29.7 (+0.3) | **166.0** (+0.3) | 20 h 24 min | 72.2 | 41.2 GiB<br>(8.1%) |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 58.0 | 47.3 | 29.3 | 28.7 | **163.3** | 21 h 0 min | 79.7 ‡ | 19.6 GiB<br>(3.8%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 49.3 (+0.3) | 35.3 (+0.3) | 26.7 (+1.3) | 23.7 (+0.7) | **135.0** (+2.7) | 10 h 54 min | 278.7 | 38.5 GiB<br>(7.5%) |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 47.7 (+0.7) | 34.7 (+1.3) | 25.7 (+2.3) | 23.7 | **131.7** (+4.3) | 32 h 14 min | 95.3 | 51.7 GiB<br>(10.1%) |

### Scores

| Rank | Configuration | Effort | Avg. passed / 170 | R1 | R2 | R3 | Majority | Unanimous (3/3) | Format only | Wrong | Unfinished |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | xhigh | **166.0** (+0.3) | 163 | 169 | 166 | 169 | 159 | 1 | 11 | 0 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **163.3** | 163 | 163 | 164 | 167 | 155 | 0 | 17 | 3 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | xhigh | **135.0** (+2.7) | 128 | 139 | 138 | 145 | 99 | 8 | 96 | 1 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | xhigh | **131.7** (+4.3) | 134 | 129 | 132 | 140 | 92 | 13 | 102 | 0 |

Format only, wrong, and unfinished are totals over the 3 rounds.

### Time and speed

| Rank | Configuration | 3 rounds | R1 | R2 | R3 | Mean / question | Median / question | Longest question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 20 h 24 min | 6 h 30 min | 6 h 52 min | 7 h 2 min | 2 min 24 s | 43.1 s | 31 min 27 s<br>(L6-12) | 72.2 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 21 h 0 min | 6 h 47 min | 6 h 51 min | 7 h 22 min | 2 min 28 s | 41.5 s | 68 min 23 s<br>(L6-12) | 79.7 ‡ |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 10 h 54 min | 3 h 24 min | 3 h 45 min | 3 h 45 min | 1 min 17 s | 15.7 s | 18 min 6 s<br>(L5-26) | 278.7 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 32 h 14 min | 10 h 0 min | 11 h 19 min | 10 h 55 min | 3 min 48 s | 45.1 s | 69 min 46 s<br>(L5-26) | 95.3 |

### Output tokens

| Rank | Configuration | 3 rounds | Mean / question | Median / question | Maximum |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 4,744,350 | 9,303 | 3,068 | 120,931 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 5,121,225 | 10,042 | 3,208 | 226,350 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 10,521,321 | 20,630 | 3,924 | 393,216 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 10,259,861 | 20,117 | 4,286 | 308,616 |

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

## Average passes by level

Questions passed, averaged over 3 rounds. The number under each level is its question count; L1 is the easiest and L6 the hardest.

| Configuration | L1<br>18 | L2<br>20 | L3<br>24 | L4<br>33 | L5<br>48 | L6<br>27 | Total<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 32.3 (+0.3) | 45.7 | 26.0 | 166.0 (+0.3) |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 18.0 | 20.0 | 23.3 | 33.0 | 44.7 | 24.3 | 163.3 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 17.7 | 18.7 | 19.7 (+0.3) | 27.0 (+1.0) | 35.7 (+0.7) | 16.3 (+0.7) | 135.0 (+2.7) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 17.3 | 17.0 | 21.0 (+1.0) | 25.7 (+0.7) | 34.7 (+1.3) | 16.0 (+1.3) | 131.7 (+4.3) |

## Majority passes by level

Questions passed in at least 2 of 3 rounds.

| Configuration | L1<br>18 | L2<br>20 | L3<br>24 | L4<br>33 | L5<br>48 | L6<br>27 | Total<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 47 | 27 | 169 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 18 | 20 | 24 | 33 | 46 | 26 | 167 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 29 | 37 | 18 | 145 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 17 | 19 | 22 | 27 | 38 | 17 | 140 |

## Unanimous passes by level (3/3)

Questions passed in all 3 rounds. A large gap from the average means results vary between rounds.

| Configuration | L1<br>18 | L2<br>20 | L3<br>24 | L4<br>33 | L5<br>48 | L6<br>27 | Total<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 31 | 42 | 24 | 159 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 18 | 20 | 22 | 33 | 41 | 21 | 155 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 17 | 16 | 12 | 20 | 26 | 8 | 99 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 17 | 13 | 18 | 17 | 19 | 8 | 92 |

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
