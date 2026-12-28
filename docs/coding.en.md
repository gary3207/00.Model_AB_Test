[한국어](coding.md) · English

# Coding rankings

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · [Overall rankings (cloud included)](overall.en.md) · **Coding rankings** · [Reasoning rankings](reasoning.en.md) · [Summary rankings](summary.en.md) · [Classification rankings](classification.en.md) · [Model details](models.en.md) · [Difficulty, speed and memory](performance.en.md) · [v4.2 scores by round](../ROUND_RESULTS.en.md) · [Benchmark and method](method.en.md)

Ranked by **majority passes → correct answers in the wrong format → shorter time → higher tok/s**. `(+10)` means ten more questions would pass if answers with the right content but the wrong format were accepted; they do not count as passed. This page uses only the scores and times for this area.

## Open-weight rankings

| Rank | Configuration | Engine | Passed / 60 | R1 | R2 | R3 | Time | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | Splash 1.8.1 | **52** (+1) | 48 | 51 | 48 | 4 h 50 min | 308.3 |

## Overall rankings (cloud included)

| Rank | Configuration | Engine | Passed / 60 | R1 | R2 | R3 | Time | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | OpenAI Cloud | **57** | 51 | 53 | 56 | 56 min | 51.3 ‡ |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | Splash 1.8.1 | **52** (+1) | 48 | 51 | 48 | 4 h 50 min | 308.3 |
| 🥉 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | OpenAI Cloud | **50** | 47 | 50 | 46 | 41 min | 48.6 ‡ |

## Majority passes by level

| Configuration | L1<br>7 | L2<br>8 | L3<br>10 | L4<br>9 | L5<br>19 | L6<br>7 |
| --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | 7 | 8 | 9 | 9 | 17 | 7 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 7 | 8 | 10 | 9 | 13 (+1) | 5 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | 7 | 7 | 10 | 9 | 15 | 2 |

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
