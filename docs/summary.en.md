[한국어](summary.md) · English

# Summary rankings

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · [Overall rankings (cloud included)](overall.en.md) · [Coding rankings](coding.en.md) · [Reasoning rankings](reasoning.en.md) · **Summary rankings** · [Classification rankings](classification.en.md) · [Model details](models.en.md) · [Difficulty, speed and memory](performance.en.md) · [v4.2 scores by round](../ROUND_RESULTS.en.md) · [Benchmark and method](method.en.md)

Ranked by **majority passes → correct answers in the wrong format → shorter time → higher tok/s**. `(+10)` means ten more questions would pass if answers with the right content but the wrong format were accepted; they do not count as passed. This page uses only the scores and times for this area.

## Open-weight rankings

| Rank | Configuration | Engine | Passed / 30 | R1 | R2 | R3 | Time | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | Splash 1.8.1 | **29** | 24 | 27 | 29 | 26 min | 266.9 |

## Overall rankings (cloud included)

| Rank | Configuration | Engine | Passed / 30 | R1 | R2 | R3 | Time | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | OpenAI Cloud | **29** | 27 | 28 | 27 | 15 min | 24.7 ‡ |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | Splash 1.8.1 | **29** | 24 | 27 | 29 | 26 min | 266.9 |
| 🥉 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | OpenAI Cloud | **25** | 26 | 24 | 25 | 17 min | 25.3 ‡ |

## Majority passes by level

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 |
| --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | 3 | 3 | 3 | 7 | 6 | 7 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 3 | 3 | 3 | 7 | 7 | 6 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | 3 | 3 | 3 | 7 | 5 | 4 |

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
