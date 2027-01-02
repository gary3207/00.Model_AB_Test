[한국어](README.md) · English

# Korean coding and reasoning benchmark for local AI models (v4.3)

How many of 170 Korean-language questions can open-weight models solve on a single Mac Studio M5 Ultra (512 GiB)? Each combination of model, engine, LoRA, and DFlash is measured separately, with cloud models for comparison. Every configuration runs 3 rounds, and its score is the average number of questions passed. Only configurations that finished all 3 rounds are ranked: 4/9 local and 21/21 cloud so far.

- **Best open-weight model:** [Muse Glimmer 1.5 + DFlash](docs/models/glimmer-dflash.en.md), 166.0 of 170 passed on average
- **Best overall (cloud included):** [GPT-6.3 Astra (xhigh)](docs/models/gpt63-astra-xhigh.en.md), 170.0 of 170 passed on average

Scores are **the average number of questions passed over 3 rounds**, ranked by **average passes → average correct answers in the wrong format → shorter time → higher tok/s**. `(+1.3)` means an average of 1.3 answers per round had the right content but the wrong format; they do not count as passed.

Configurations marked **v4.3** re-answered the 59 questions reworded in v4.3 and keep their v4.2 results for the 111 unchanged questions. Unmarked configurations show v4.2 scores, so conditions differ slightly.

## Overall rankings

### Open Weight Top 5

| Rank | Configuration | Coding<br>60 | Reasoning<br>50 | Summary<br>30 | Classification<br>30 | Overall<br>170 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](docs/models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | 58.7 | 47.7 | 30.0 | 29.7 (+0.3) | **166.0** (+0.3) | 20 h 24 min | 72.2 | 41.2 GiB<br>(8.1%) |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 58.0 | 47.3 | 29.3 | 28.7 | **163.3** | 21 h 0 min | 79.7 ‡ | 19.6 GiB<br>(3.8%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 49.3 (+0.3) | 35.3 (+0.3) | 26.7 (+1.3) | 23.7 (+0.7) | **135.0** (+2.7) | 10 h 54 min | 278.7 | 38.5 GiB<br>(7.5%) |
| 4 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 47.7 (+0.7) | 34.7 (+1.3) | 25.7 (+2.3) | 23.7 | **131.7** (+4.3) | 32 h 14 min | 95.3 | 51.7 GiB<br>(10.1%) |

→ [Overall details: Open Weight](docs/open-weight.en.md)

### Overall Top 5 (cloud included)

| Rank | Configuration | Coding<br>60 | Reasoning<br>50 | Summary<br>30 | Classification<br>30 | Overall<br>170 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](docs/models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | 60.0 | 50.0 | 30.0 | 30.0 | **170.0** | 2 h 47 min | 21.1 ‡ | — |
| 🥈 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | 60.0 | 49.7 | 30.0 | 30.0 | **169.7** | 1 h 28 min | 89.5 ‡ | — |
| 🥉 | [GPT‑6.2 Sol (xhigh)](docs/models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | 59.7 | 49.7 | 30.0 | 29.7 | **169.0** | 2 h 29 min | 26.8 ‡ | — |
| 4 | [Claude Opus 5.6 (high)](docs/models/opus56-high.en.md)<br><sup>v4.3</sup> | 60.0 | 49.7 | 30.0 | 29.0 | **168.7** | 1 h 11 min | 82.3 ‡ | — |
| 5 | [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 60.0 | 49.0 | 29.3 | 30.0 | **168.3** | 1 h 28 min | 26.7 ‡ | — |

→ [Overall details: overall](docs/overall.en.md)

## Coding rankings

### Open Weight Top 5

| Rank | Configuration | Avg. passed / 60 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](docs/models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | **58.7** | 8 h 4 min | 64.3 | 41.2 GiB (8.1%) |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | **58.0** | 8 h 52 min | 65.0 ‡ | 19.6 GiB (3.8%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br><sup>v4.3</sup> | **49.3** (+0.3) | 4 h 50 min | 308.3 | 38.5 GiB (7.5%) |
| 4 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.en.md)<br><sup>v4.3</sup> | **47.7** (+0.7) | 15 h 6 min | 94.6 | 51.7 GiB (10.1%) |

→ [Coding details: Open Weight](docs/coding.en.md#open-weight-rankings)

### Overall Top 5 (cloud included)

| Rank | Configuration | Avg. passed / 60 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (high)](docs/models/opus56-high.en.md)<br><sup>v4.3</sup> | **60.0** | 23 min | 108.8 ‡ | — |
| 🥈 | [GPT‑6.3 Astra (medium)](docs/models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | **60.0** | 27 min | 34.4 ‡ | — |
| 🥉 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | **60.0** | 29 min | 112.9 ‡ | — |
| 4 | [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | **60.0** | 31 min | 39.9 ‡ | — |
| 5 | [GPT‑6.2 Sol (high)](docs/models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | **60.0** | 43 min | 41.0 ‡ | — |

→ [Coding details: overall](docs/coding.en.md#overall-rankings-cloud-included)

## Reasoning rankings

### Open Weight Top 5

| Rank | Configuration | Avg. passed / 50 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](docs/models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | **47.7** | 9 h 38 min | 75.0 | 41.2 GiB (8.1%) |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | **47.3** | 9 h 34 min | 84.8 ‡ | 19.6 GiB (3.8%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br><sup>v4.3</sup> | **35.3** (+0.3) | 4 h 50 min | 254.3 | 38.5 GiB (7.5%) |
| 4 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.en.md)<br><sup>v4.3</sup> | **34.7** (+1.3) | 13 h 21 min | 95.0 | 51.7 GiB (10.1%) |

→ [Reasoning details: Open Weight](docs/reasoning.en.md#open-weight-rankings)

### Overall Top 5 (cloud included)

| Rank | Configuration | Avg. passed / 50 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](docs/models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | **50.0** | 53 min | 21.8 ‡ | — |
| 🥈 | [Claude Sonnet 5.6 (xhigh)](docs/models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | **50.0** | 1 h 9 min | 136.3 ‡ | — |
| 🥉 | [Claude Opus 5.6 (high)](docs/models/opus56-high.en.md)<br><sup>v4.3</sup> | **49.7** | 34 min | 86.8 ‡ | — |
| 4 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | **49.7** | 43 min | 95.7 ‡ | — |
| 5 | [Claude Sonnet 5.6 (high)](docs/models/sonnet56-high.en.md)<br><sup>v4.3</sup> | **49.7** | 53 min | 120.3 ‡ | — |

→ [Reasoning details: overall](docs/reasoning.en.md#overall-rankings-cloud-included)

## Summary rankings

### Open Weight Top 5

| Rank | Configuration | Avg. passed / 30 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](docs/models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | **30.0** | 54 min | 74.3 | 41.2 GiB (8.1%) |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | **29.3** | 51 min | 86.3 ‡ | 19.6 GiB (3.8%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br><sup>v4.3</sup> | **26.7** (+1.3) | 26 min | 266.9 | 38.5 GiB (7.5%) |
| 4 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.en.md)<br><sup>v4.3</sup> | **25.7** (+2.3) | 1 h 12 min | 95.9 | 51.7 GiB (10.1%) |

→ [Summary details: Open Weight](docs/summary.en.md#open-weight-rankings)

### Overall Top 5 (cloud included)

| Rank | Configuration | Avg. passed / 30 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (medium)](docs/models/opus56-medium.en.md)<br><sup>v4.3</sup> | **30.0** | 4 min | 34.5 ‡ | — |
| 🥈 | [Claude Opus 5.6 (high)](docs/models/opus56-high.en.md)<br><sup>v4.3</sup> | **30.0** | 4 min | 41.9 ‡ | — |
| 🥉 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | **30.0** | 5 min | 58.0 ‡ | — |
| 4 | [Claude Sonnet 5.6 (high)](docs/models/sonnet56-high.en.md)<br><sup>v4.3</sup> | **30.0** | 6 min | 93.0 ‡ | — |
| 5 | [GPT‑6.3 Astra (medium)](docs/models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | **30.0** | 6 min | 14.3 ‡ | — |

→ [Summary details: overall](docs/summary.en.md#overall-rankings-cloud-included)

## Classification rankings

### Open Weight Top 5

| Rank | Configuration | Avg. passed / 30 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](docs/models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | **29.7** (+0.3) | 1 h 48 min | 77.4 | 41.2 GiB (8.1%) |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | **28.7** | 1 h 43 min | 88.6 ‡ | 19.6 GiB (3.8%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br><sup>v4.3</sup> | **23.7** (+0.7) | 48 min | 252.1 | 38.5 GiB (7.5%) |
| 4 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.en.md)<br><sup>v4.3</sup> | **23.7** | 2 h 36 min | 95.9 | 51.7 GiB (10.1%) |

→ [Classification details: Open Weight](docs/classification.en.md#open-weight-rankings)

### Overall Top 5 (cloud included)

| Rank | Configuration | Avg. passed / 30 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | **30.0** | 11 min | 22.0 ‡ | — |
| 🥈 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | **30.0** | 11 min | 61.9 ‡ | — |
| 🥉 | [Claude Sonnet 5.6 (high)](docs/models/sonnet56-high.en.md)<br><sup>v4.3</sup> | **30.0** | 13 min | 100.4 ‡ | — |
| 4 | [GPT‑6.2 Sol (high)](docs/models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | **30.0** | 14 min | 18.5 ‡ | — |
| 5 | [GPT‑6.3 Astra (high)](docs/models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | **30.0** | 15 min | 13.7 ‡ | — |

→ [Classification details: overall](docs/classification.en.md#overall-rankings-cloud-included)

## Details

- [Open-weight rankings](docs/open-weight.en.md): Configurations run on this Mac: ranking, times, tokens, memory, and settings
- [Overall rankings (cloud included)](docs/overall.en.md): Ranking, times, and tokens with cloud models included
- [Coding rankings](docs/coding.en.md): Open-weight and overall rankings for coding questions only, with times, tokens, memory, and settings
- [Reasoning rankings](docs/reasoning.en.md): Open-weight and overall rankings for reasoning questions only, with times, tokens, memory, and settings
- [Summary rankings](docs/summary.en.md): Open-weight and overall rankings for summary questions only, with times, tokens, memory, and settings
- [Classification rankings](docs/classification.en.md): Open-weight and overall rankings for classification questions only, with times, tokens, memory, and settings
- [Model details](docs/models.en.md): Per configuration: scores by round, failure types, run settings, result for each question number
- [Difficulty, speed and memory](docs/performance.en.md): Scores by level, tok/s, total time, memory
- [v4.3 scores by round](ROUND_RESULTS.en.md): Scores by round, including configurations still in progress
- [Benchmark and method](docs/method.en.md): Question mix, grading, what the average and format errors mean, measurement conditions

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
