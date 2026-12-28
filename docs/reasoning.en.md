[한국어](reasoning.md) · English

# Reasoning rankings

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · [Overall rankings (cloud included)](overall.en.md) · [Coding rankings](coding.en.md) · **Reasoning rankings** · [Summary rankings](summary.en.md) · [Classification rankings](classification.en.md) · [Model details](models.en.md) · [Difficulty, speed and memory](performance.en.md) · [v4.2 scores by round](../ROUND_RESULTS.en.md) · [Benchmark and method](method.en.md)

Ranked by **majority passes → correct answers in the wrong format → shorter time → higher tok/s**. `(+10)` means ten more questions would pass if answers with the right content but the wrong format were accepted; they do not count as passed. This page uses only the scores and times for this area.

## Open-weight rankings

| Rank | Configuration | Engine | Passed / 50 | R1 | R2 | R3 | Time | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | Splash 1.8.1 | **28** (+8) | 30 | 29 | 31 | 4 h 17 min | 253.6 |

## Overall rankings (cloud included)

| Rank | Configuration | Engine | Passed / 50 | R1 | R2 | R3 | Time | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | Splash 1.8.1 | **28** (+8) | 30 | 29 | 31 | 4 h 17 min | 253.6 |
| 🥈 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | OpenAI Cloud | **27** | 25 | 26 | 29 | 1 h 13 min | 42.8 ‡ |
| 🥉 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | OpenAI Cloud | **25** | 22 | 23 | 25 | 40 min | 41.2 ‡ |

## Majority passes by level

| Configuration | L1<br>5 | L2<br>6 | L3<br>8 | L4<br>10 | L5<br>15 | L6<br>6 |
| --- | --- | --- | --- | --- | --- | --- |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 5 | 5 (+1) | 6 (+1) | 4 (+4) | 7 (+1) | 1 (+1) |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | 5 | 6 | 6 | 7 | 3 | 0 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | 5 | 5 | 7 | 7 | 1 | 0 |

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
