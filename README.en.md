[한국어](README.md) · English

# Korean coding and reasoning benchmark for local AI models (v4.2)

How many of 170 Korean-language questions can open-weight models solve on a single Mac Studio M5 Ultra (512 GiB)? Each combination of model, engine, LoRA, and DFlash is measured separately, with cloud models for comparison. Every configuration runs 3 rounds, and a question counts when it passes at least 2 of them. Only configurations that finished all 3 rounds are ranked: 1/9 local and 2/3 cloud so far.

- **Best open-weight model:** [Qwen4 35B A3B + LoRA + DFlash](docs/models/qwen4-splash.en.md), 135 of 170 passed
- **Best overall (cloud included):** [Qwen4 35B A3B + LoRA + DFlash](docs/models/qwen4-splash.en.md), 135 of 170 passed

Ranked by **majority passes → correct answers in the wrong format → shorter time → higher tok/s**. `(+10)` means ten more questions would pass if answers with the right content but the wrong format were accepted; they do not count as passed.

## Open-weight rankings

### Top 5

| Rank | Configuration | Coding<br>60 | Reasoning<br>50 | Summary<br>30 | Classification<br>30 | Overall<br>170 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md) | 52 (+1) | 28 (+8) | 29 | 26 (+1) | **135** (+10) | 10 h 24 min | 275.9 | 38.5 GiB<br>(7.5%) |

→ [Full tables](docs/open-weight.en.md)

## Overall rankings (cloud included)

### Top 5

| Rank | Configuration | Coding<br>60 | Reasoning<br>50 | Summary<br>30 | Classification<br>30 | Overall<br>170 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md) | 52 (+1) | 28 (+8) | 29 | 26 (+1) | **135** (+10) | 10 h 24 min | 275.9 | 38.5 GiB<br>(7.5%) |
| 🥈 | [GPT‑6 Luna (high)](docs/models/gpt6-luna-high.en.md) | 57 | 27 | 25 | 20 (+2) | **129** (+2) | 2 h 53 min | 39.1 ‡ | — |
| 🥉 | [GPT‑6 Luna (medium)](docs/models/gpt6-luna-medium.en.md) | 50 | 25 | 29 | 16 (+3) | **120** (+3) | 1 h 55 min | 38.2 ‡ | — |

→ [Full tables](docs/overall.en.md)

## Best by area

| Area | Best open-weight | Best overall | Details |
| --- | --- | --- | --- |
| Coding | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br>**52** (+1) / 60 | [GPT‑6 Luna (high)](docs/models/gpt6-luna-high.en.md)<br>**57** / 60 | [Full ranking](docs/coding.en.md) |
| Reasoning | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br>**28** (+8) / 50 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br>**28** (+8) / 50 | [Full ranking](docs/reasoning.en.md) |
| Summary | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br>**29** / 30 | [GPT‑6 Luna (medium)](docs/models/gpt6-luna-medium.en.md)<br>**29** / 30 | [Full ranking](docs/summary.en.md) |
| Classification | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br>**26** (+1) / 30 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br>**26** (+1) / 30 | [Full ranking](docs/classification.en.md) |

## Details

- [Open-weight rankings](docs/open-weight.en.md): Rankings and area scores for configurations run on this Mac
- [Overall rankings (cloud included)](docs/overall.en.md): The same tables with cloud models included
- [Coding rankings](docs/coding.en.md): Open-weight and overall rankings for coding questions only, with scores by level
- [Reasoning rankings](docs/reasoning.en.md): Open-weight and overall rankings for reasoning questions only, with scores by level
- [Summary rankings](docs/summary.en.md): Open-weight and overall rankings for summary questions only, with scores by level
- [Classification rankings](docs/classification.en.md): Open-weight and overall rankings for classification questions only, with scores by level
- [Model details](docs/models.en.md): Per configuration: scores by round, failure types, run settings, result for each question number
- [Difficulty, speed and memory](docs/performance.en.md): Scores by level, tok/s, total time, memory
- [v4.2 scores by round](ROUND_RESULTS.en.md): Scores by round, including configurations still in progress
- [Benchmark and method](docs/method.en.md): Question mix, grading, what majority and format errors mean, measurement conditions

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
