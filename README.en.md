[한국어](README.md) · English

# Korean coding and reasoning benchmark for local AI models (v4.2)

How many of 170 Korean-language questions can open-weight models solve on a single Mac Studio M5 Ultra (512 GiB)? Each combination of model, engine, LoRA, and DFlash is measured separately, with cloud models for comparison. Every configuration runs 3 rounds, and a question counts when it passes at least 2 of them. Only configurations that finished all 3 rounds are ranked: 1/9 local and 5/6 cloud so far.

- **Best open-weight model:** [Qwen4 35B A3B + LoRA + DFlash](docs/models/qwen4-splash.en.md), 135 of 170 passed
- **Best overall (cloud included):** [Claude Haiku 5.5 (medium)](docs/models/haiku55-medium.en.md), 159 of 170 passed

Ranked by **majority passes → correct answers in the wrong format → shorter time → higher tok/s**. `(+10)` means ten more questions would pass if answers with the right content but the wrong format were accepted; they do not count as passed.

## Overall rankings

### Open Weight Top 5

| Rank | Configuration | Coding<br>60 | Reasoning<br>50 | Summary<br>30 | Classification<br>30 | Overall<br>170 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md) | 52 (+1) | 28 (+8) | 29 | 26 (+1) | **135** (+10) | 10 h 24 min | 275.9 | 38.5 GiB<br>(7.5%) |

→ [Overall details: Open Weight](docs/open-weight.en.md)

### Overall Top 5 (cloud included)

| Rank | Configuration | Coding<br>60 | Reasoning<br>50 | Summary<br>30 | Classification<br>30 | Overall<br>170 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Haiku 5.5 (medium)](docs/models/haiku55-medium.en.md) | 60 | 43 (+3) | 28 (+1) | 28 | **159** (+4) | 4 h 2 min | 203.8 ‡ | — |
| 🥈 | [GPT‑6.1 Terra (medium)](docs/models/gpt61-terra-medium.en.md) | 60 | 37 | 29 (+1) | 27 | **153** (+1) | 1 h 9 min | 24.7 ‡ | — |
| 🥉 | [GPT‑6 Luna (xhigh)](docs/models/gpt6-luna-xhigh.en.md) | 57 | 34 | 27 | 22 (+2) | **140** (+2) | 7 h 52 min | 41.9 ‡ | — |
| 4 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md) | 52 (+1) | 28 (+8) | 29 | 26 (+1) | **135** (+10) | 10 h 24 min | 275.9 | 38.5 GiB<br>(7.5%) |
| 5 | [GPT‑6 Luna (high)](docs/models/gpt6-luna-high.en.md) | 57 | 27 | 25 | 20 (+2) | **129** (+2) | 2 h 53 min | 39.1 ‡ | — |

→ [Overall details: overall](docs/overall.en.md)

## Coding rankings

### Open Weight Top 5

| Rank | Configuration | Passed / 60 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md) | **52** (+1) | 4 h 50 min | 308.3 | 38.5 GiB (7.5%) |

→ [Coding details: Open Weight](docs/coding.en.md#open-weight-rankings)

### Overall Top 5 (cloud included)

| Rank | Configuration | Passed / 60 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.1 Terra (medium)](docs/models/gpt61-terra-medium.en.md) | **60** | 27 min | 44.6 ‡ | — |
| 🥈 | [Claude Haiku 5.5 (medium)](docs/models/haiku55-medium.en.md) | **60** | 35 min | 219.8 ‡ | — |
| 🥉 | [GPT‑6 Luna (high)](docs/models/gpt6-luna-high.en.md) | **57** | 56 min | 51.3 ‡ | — |
| 4 | [GPT‑6 Luna (xhigh)](docs/models/gpt6-luna-xhigh.en.md) | **57** | 1 h 48 min | 51.6 ‡ | — |
| 5 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md) | **52** (+1) | 4 h 50 min | 308.3 | 38.5 GiB (7.5%) |

→ [Coding details: overall](docs/coding.en.md#overall-rankings-cloud-included)

## Reasoning rankings

### Open Weight Top 5

| Rank | Configuration | Passed / 50 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md) | **28** (+8) | 4 h 17 min | 253.6 | 38.5 GiB (7.5%) |

→ [Reasoning details: Open Weight](docs/reasoning.en.md#open-weight-rankings)

### Overall Top 5 (cloud included)

| Rank | Configuration | Passed / 50 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Haiku 5.5 (medium)](docs/models/haiku55-medium.en.md) | **43** (+3) | 2 h 46 min | 207.6 ‡ | — |
| 🥈 | [GPT‑6.1 Terra (medium)](docs/models/gpt61-terra-medium.en.md) | **37** | 23 min | 21.7 ‡ | — |
| 🥉 | [GPT‑6 Luna (xhigh)](docs/models/gpt6-luna-xhigh.en.md) | **34** | 4 h 49 min | 44.7 ‡ | — |
| 4 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md) | **28** (+8) | 4 h 17 min | 253.6 | 38.5 GiB (7.5%) |
| 5 | [GPT‑6 Luna (high)](docs/models/gpt6-luna-high.en.md) | **27** | 1 h 13 min | 42.8 ‡ | — |

→ [Reasoning details: overall](docs/reasoning.en.md#overall-rankings-cloud-included)

## Summary rankings

### Open Weight Top 5

| Rank | Configuration | Passed / 30 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md) | **29** | 26 min | 266.9 | 38.5 GiB (7.5%) |

→ [Summary details: Open Weight](docs/summary.en.md#open-weight-rankings)

### Overall Top 5 (cloud included)

| Rank | Configuration | Passed / 30 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.1 Terra (medium)](docs/models/gpt61-terra-medium.en.md) | **29** (+1) | 7 min | 18.5 ‡ | — |
| 🥈 | [GPT‑6 Luna (medium)](docs/models/gpt6-luna-medium.en.md) | **29** | 15 min | 24.7 ‡ | — |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md) | **29** | 26 min | 266.9 | 38.5 GiB (7.5%) |
| 4 | [Claude Haiku 5.5 (medium)](docs/models/haiku55-medium.en.md) | **28** (+1) | 10 min | 166.8 ‡ | — |
| 5 | [GPT‑6 Luna (xhigh)](docs/models/gpt6-luna-xhigh.en.md) | **27** | 22 min | 27.1 ‡ | — |

→ [Summary details: overall](docs/summary.en.md#overall-rankings-cloud-included)

## Classification rankings

### Open Weight Top 5

| Rank | Configuration | Passed / 30 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md) | **26** (+1) | 52 min | 253.2 | 38.5 GiB (7.5%) |

→ [Classification details: Open Weight](docs/classification.en.md#open-weight-rankings)

### Overall Top 5 (cloud included)

| Rank | Configuration | Passed / 30 | Time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Haiku 5.5 (medium)](docs/models/haiku55-medium.en.md) | **28** | 30 min | 188.1 ‡ | — |
| 🥈 | [GPT‑6.1 Terra (medium)](docs/models/gpt61-terra-medium.en.md) | **27** | 12 min | 17.7 ‡ | — |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md) | **26** (+1) | 52 min | 253.2 | 38.5 GiB (7.5%) |
| 4 | [GPT‑6 Luna (xhigh)](docs/models/gpt6-luna-xhigh.en.md) | **22** (+2) | 53 min | 35.4 ‡ | — |
| 5 | [GPT‑6 Luna (high)](docs/models/gpt6-luna-high.en.md) | **20** (+2) | 26 min | 29.9 ‡ | — |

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
- [v4.2 scores by round](ROUND_RESULTS.en.md): Scores by round, including configurations still in progress
- [Benchmark and method](docs/method.en.md): Question mix, grading, what majority and format errors mean, measurement conditions

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
