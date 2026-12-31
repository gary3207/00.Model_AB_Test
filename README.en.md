[한국어](README.md) · English

# Korean coding and reasoning benchmark for local AI models (v4.3)

How many of 170 Korean-language questions can open-weight models solve on a single Mac Studio M5 Ultra (512 GiB)? Each combination of model, engine, LoRA, and DFlash is measured separately, with cloud models for comparison. Every configuration runs 3 rounds, and a question counts when it passes at least 2 of them. Only configurations that finished all 3 rounds are ranked: 3/9 local and 21/21 cloud so far.

- **Best open-weight model:** [Muse Glimmer 1.5 + DFlash (muse-inference)](docs/models/glimmer-muse.en.md), 167 of 170 passed
- **Best overall (cloud included):** [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.en.md), 170 of 170 passed

Ranked by **majority passes → correct answers in the wrong format → shorter time → higher tok/s**. `(+10)` means ten more questions would pass if answers with the right content but the wrong format were accepted; they do not count as passed.

Configurations marked **v4.3** re-answered the 59 questions reworded in v4.3 and keep their v4.2 results for the 111 unchanged questions. Unmarked configurations show v4.2 scores, so conditions differ slightly.

## Overall rankings

### Open Weight Top 5

| Rank | Configuration | Coding<br>60 | Reasoning<br>50 | Summary<br>30 | Classification<br>30 | Overall<br>170 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.en.md) | 60 | 49 | 29 | 29 | **167** | 21 h 12 min | 77.1 ‡ | 19.6 GiB<br>(3.8%) |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br><sup>v4.3</sup> | 52 (+1) | 37 (+1) | 29 | 26 (+1) | **144** (+3) | 10 h 54 min | 278.7 | 38.5 GiB<br>(7.5%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.en.md)<br><sup>v4.3</sup> | 52 (+1) | 36 (+1) | 26 (+4) | 26 | **140** (+6) | 32 h 14 min | 95.3 | 51.7 GiB<br>(10.1%) |

→ [Overall details: Open Weight](docs/open-weight.en.md)

### Overall Top 5 (cloud included)

| Rank | Configuration | Coding<br>60 | Reasoning<br>50 | Summary<br>30 | Classification<br>30 | Overall<br>170 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.en.md) | 60 | 50 | 30 | 30 | **170** | 1 h 26 min | 94.9 ‡ | — |
| 🥈 | [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | 60 | 50 | 30 | 30 | **170** | 1 h 28 min | 26.7 ‡ | — |
| 🥉 | [GPT‑6.2 Sol (xhigh)](docs/models/gpt62-sol-xhigh.en.md) | 60 | 50 | 30 | 30 | **170** | 2 h 29 min | 26.6 ‡ | — |
| 4 | [Claude Sonnet 5.6 (xhigh)](docs/models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | 59 (+1) | 50 | 30 | 30 | **169** (+1) | 2 h 9 min | 135.5 ‡ | — |
| 5 | [Claude Opus 5.6 (high)](docs/models/opus56-high.en.md) | 60 | 50 | 30 | 29 | **169** | 1 h 10 min | 85.4 ‡ | — |

→ [Overall details: overall](docs/overall.en.md)

## Coding rankings

### Open Weight Top 5

| Rank | Configuration | Passed / 60 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.en.md) | **60** | 8 h 52 min | 65.0 ‡ | 19.6 GiB (3.8%) |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br><sup>v4.3</sup> | **52** (+1) | 4 h 50 min | 308.3 | 38.5 GiB (7.5%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.en.md)<br><sup>v4.3</sup> | **52** (+1) | 15 h 6 min | 94.6 | 51.7 GiB (10.1%) |

→ [Coding details: Open Weight](docs/coding.en.md#open-weight-rankings)

### Overall Top 5 (cloud included)

| Rank | Configuration | Passed / 60 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (medium)](docs/models/opus56-medium.en.md) | **60** | 20 min | 107.3 ‡ | — |
| 🥈 | [Claude Opus 5.6 (high)](docs/models/opus56-high.en.md) | **60** | 23 min | 108.8 ‡ | — |
| 🥉 | [GPT‑6.3 Astra (medium)](docs/models/gpt63-astra-medium.en.md) | **60** | 27 min | 34.4 ‡ | — |
| 4 | [GPT‑6.1 Terra (medium)](docs/models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | **60** | 27 min | 44.6 ‡ | — |
| 5 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.en.md) | **60** | 29 min | 112.9 ‡ | — |

→ [Coding details: overall](docs/coding.en.md#overall-rankings-cloud-included)

## Reasoning rankings

### Open Weight Top 5

| Rank | Configuration | Passed / 50 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.en.md) | **49** | 9 h 26 min | 83.6 ‡ | 19.6 GiB (3.8%) |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br><sup>v4.3</sup> | **37** (+1) | 4 h 50 min | 254.3 | 38.5 GiB (7.5%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.en.md)<br><sup>v4.3</sup> | **36** (+1) | 13 h 21 min | 95.0 | 51.7 GiB (10.1%) |

→ [Reasoning details: Open Weight](docs/reasoning.en.md#open-weight-rankings)

### Overall Top 5 (cloud included)

| Rank | Configuration | Passed / 50 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (high)](docs/models/opus56-high.en.md) | **50** | 34 min | 89.8 ‡ | — |
| 🥈 | [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | **50** | 41 min | 23.7 ‡ | — |
| 🥉 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.en.md) | **50** | 42 min | 99.7 ‡ | — |
| 4 | [Claude Sonnet 5.6 (high)](docs/models/sonnet56-high.en.md)<br><sup>v4.3</sup> | **50** | 53 min | 120.3 ‡ | — |
| 5 | [GPT‑6.2 Sol (xhigh)](docs/models/gpt62-sol-xhigh.en.md) | **50** | 1 h 0 min | 27.2 ‡ | — |

→ [Reasoning details: overall](docs/reasoning.en.md#overall-rankings-cloud-included)

## Summary rankings

### Open Weight Top 5

| Rank | Configuration | Passed / 30 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br><sup>v4.3</sup> | **29** | 26 min | 266.9 | 38.5 GiB (7.5%) |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.en.md) | **29** | 51 min | 86.3 ‡ | 19.6 GiB (3.8%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.en.md)<br><sup>v4.3</sup> | **26** (+4) | 1 h 12 min | 95.9 | 51.7 GiB (10.1%) |

→ [Summary details: Open Weight](docs/summary.en.md#open-weight-rankings)

### Overall Top 5 (cloud included)

| Rank | Configuration | Passed / 30 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (medium)](docs/models/opus56-medium.en.md) | **30** | 4 min | 34.5 ‡ | — |
| 🥈 | [Claude Opus 5.6 (high)](docs/models/opus56-high.en.md) | **30** | 4 min | 41.9 ‡ | — |
| 🥉 | [Claude Sonnet 5.6 (medium)](docs/models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | **30** | 5 min | 79.9 ‡ | — |
| 4 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.en.md) | **30** | 5 min | 58.0 ‡ | — |
| 5 | [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | **30** | 6 min | 23.0 ‡ | — |

→ [Summary details: overall](docs/summary.en.md#overall-rankings-cloud-included)

## Classification rankings

### Open Weight Top 5

| Rank | Configuration | Passed / 30 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.en.md) | **29** | 2 h 4 min | 84.0 ‡ | 19.6 GiB (3.8%) |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br><sup>v4.3</sup> | **26** (+1) | 48 min | 252.1 | 38.5 GiB (7.5%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.en.md)<br><sup>v4.3</sup> | **26** | 2 h 36 min | 95.9 | 51.7 GiB (10.1%) |

→ [Classification details: Open Weight](docs/classification.en.md#open-weight-rankings)

### Overall Top 5 (cloud included)

| Rank | Configuration | Passed / 30 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Sonnet 5.6 (medium)](docs/models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | **30** | 10 min | 87.6 ‡ | — |
| 🥈 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.en.md) | **30** | 10 min | 78.8 ‡ | — |
| 🥉 | [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | **30** | 11 min | 22.0 ‡ | — |
| 4 | [Claude Sonnet 5.6 (high)](docs/models/sonnet56-high.en.md)<br><sup>v4.3</sup> | **30** | 13 min | 100.4 ‡ | — |
| 5 | [GPT‑6.2 Sol (high)](docs/models/gpt62-sol-high.en.md) | **30** | 14 min | 18.2 ‡ | — |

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
- [Benchmark and method](docs/method.en.md): Question mix, grading, what majority and format errors mean, measurement conditions

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
