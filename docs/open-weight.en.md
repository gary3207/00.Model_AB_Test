[한국어](open-weight.md) · English

# Open-weight rankings

[← Home](../README.en.md) · **Open-weight rankings** · [Overall rankings (cloud included)](overall.en.md) · [Coding rankings](coding.en.md) · [Reasoning rankings](reasoning.en.md) · [Summary rankings](summary.en.md) · [Classification rankings](classification.en.md) · [Model details](models.en.md) · [Difficulty, speed and memory](performance.en.md) · [v4.3 scores by round](../ROUND_RESULTS.en.md) · [Benchmark and method](method.en.md)

Only configurations run on this Mac, without cloud models, with scores, times, tokens, memory, and settings.

Ranked by **majority passes → correct answers in the wrong format → shorter time → higher tok/s**. `(+10)` means ten more questions would pass if answers with the right content but the wrong format were accepted; they do not count as passed.

Configurations marked **v4.3** re-answered the 59 questions reworded in v4.3 and keep their v4.2 results for the 111 unchanged questions. Unmarked configurations show v4.2 scores, so conditions differ slightly.

## Overall ranking

| Rank | Configuration | Coding<br>60 | Reasoning<br>50 | Summary<br>30 | Classification<br>30 | Overall<br>170 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 60 | 49 | 29 | 29 | **167** | 21 h 12 min | 77.1 ‡ | 19.6 GiB<br>(3.8%) |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 52 (+1) | 37 (+1) | 29 | 26 (+1) | **144** (+3) | 10 h 54 min | 278.7 | 38.5 GiB<br>(7.5%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 52 (+1) | 36 (+1) | 26 (+4) | 26 | **140** (+6) | 32 h 14 min | 95.3 | 51.7 GiB<br>(10.1%) |

### Scores

| Rank | Configuration | Effort | Passed / 170 | R1 | R2 | R3 | Passed 3/3 | Format only | Wrong | Unfinished |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | xhigh | **167** | 161 | 162 | 163 | 151 | 1 | 20 | 3 |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | xhigh | **144** (+3) | 128 | 139 | 137 | 99 | 8 | 97 | 1 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | xhigh | **140** (+6) | 134 | 129 | 132 | 92 | 13 | 102 | 0 |

Format only, wrong, and unfinished are totals over the 3 rounds.

### Time and speed

| Rank | Configuration | 3 rounds | R1 | R2 | R3 | Mean / question | Median / question | Longest question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 21 h 12 min | 6 h 48 min | 7 h 10 min | 7 h 15 min | 2 min 30 s | 46.4 s | 28 min 53 s<br>(L6-12) | 77.1 ‡ |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 10 h 54 min | 3 h 24 min | 3 h 45 min | 3 h 45 min | 1 min 17 s | 15.7 s | 18 min 6 s<br>(L5-26) | 278.7 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 32 h 14 min | 10 h 0 min | 11 h 19 min | 10 h 55 min | 3 min 48 s | 45.1 s | 69 min 46 s<br>(L5-26) | 95.3 |

### Output tokens

| Rank | Configuration | 3 rounds | Mean / question | Median / question | Maximum |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 5,113,926 | 10,027 | 3,435 | 110,472 |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 10,521,321 | 20,630 | 3,924 | 393,216 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 10,259,861 | 20,117 | 4,286 | 308,616 |

Reasoning tokens are included. Tokenizers differ, so token counts do not map directly to text length.

### Memory

| Configuration | Peak server RSS | R1 RSS | R2 RSS | R3 RSS | Peak system wired |
| --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 19.6 GiB (3.8%) | 19.6 | 19.6 | 19.6 | 26.1 GiB (5.1%) |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 38.5 GiB (7.5%) | 36.5 | 38.5 | 37.1 | 71.9 GiB (14.0%) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 51.7 GiB (10.1%) | 51.4 | 51.7 | 51.6 | 42.5 GiB (8.3%) |

In GiB, with the share of 512 GiB in parentheses. Peaks of 30-second samples over the full 170-question run, because memory cannot be split by area. Wired is system-wide, so do not add it to RSS.

### Run settings

| Configuration | Quantization | Engine | Effort | Context | Output cap | KV cache | LoRA | DFlash | Memory limit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | INT4 | muse‑inference 0.1.0rc7 | xhigh | 1,000,000 | 393,216 | q4_gs32_zpf16 | — | on | — |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | Q4_K_M | Splash 1.8.1 | xhigh | 1,000,000 | 393,216 | int8 | on | on | 72G |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | Q4_K_M | llama.cpp b13146 | xhigh | 524,288 | 393,216 | engine default | on | — | — |

### Sampling

| Configuration | temperature | top_p | top_k | min_p | presence_penalty | repeat_penalty | seed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 1.0 | 0.95 | 64 | 0 | 0 | 1.0 | 42/43/44 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 1.0 | 0.95 | 20 | 0 | 0 | 1.0 | 42/43/44 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 1.0 | 0.95 | 20 | 0 | 0 | 1.0 | 42/43/44 |

Open a configuration for its model files, revisions, and server arguments.

## Majority passes by level

Questions passed in at least 2 of 3 rounds. The number under each level is its question count; L1 is the easiest and L6 the hardest.

| Configuration | L1<br>18 | L2<br>20 | L3<br>24 | L4<br>33 | L5<br>48 | L6<br>27 | Total<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 18 | 20 | 24 | 33 | 46 | 26 | 167 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 29 (+2) | 36 (+1) | 18 | 144 (+3) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 17 | 19 | 22 (+1) | 27 (+1) | 38 (+2) | 17 (+2) | 140 (+6) |

## Unanimous passes by level (3/3)

Questions passed in all 3 rounds. A large gap from the majority count means results vary between rounds.

| Configuration | L1<br>18 | L2<br>20 | L3<br>24 | L4<br>33 | L5<br>48 | L6<br>27 | Total<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.en.md) | 18 | 20 | 22 | 32 | 39 | 20 | 151 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 17 | 16 | 12 | 20 | 26 | 8 | 99 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 17 | 13 | 18 | 17 | 19 | 8 | 92 |

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
