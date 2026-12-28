[한국어](classification.md) · English

# Classification rankings

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · [Overall rankings (cloud included)](overall.en.md) · [Coding rankings](coding.en.md) · [Reasoning rankings](reasoning.en.md) · [Summary rankings](summary.en.md) · **Classification rankings** · [Model details](models.en.md) · [Difficulty, speed and memory](performance.en.md) · [v4.2 scores by round](../ROUND_RESULTS.en.md) · [Benchmark and method](method.en.md)

Ranked by **majority passes → correct answers in the wrong format → shorter time → higher tok/s**. `(+10)` means ten more questions would pass if answers with the right content but the wrong format were accepted; they do not count as passed. This page uses only the scores and times for this area.

## Open-weight rankings

| Rank | Configuration | Engine | Passed / 30 | R1 | R2 | R3 | Time | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | Splash 1.8.1 | **26** (+1) | 26 | 23 | 22 | 52 min | 253.2 |

## Overall rankings (cloud included)

| Rank | Configuration | Engine | Passed / 30 | R1 | R2 | R3 | Time | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | Splash 1.8.1 | **26** (+1) | 26 | 23 | 22 | 52 min | 253.2 |
| 🥈 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | OpenAI Cloud | **20** (+2) | 20 | 17 | 21 | 26 min | 29.9 ‡ |
| 🥉 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | OpenAI Cloud | **16** (+3) | 17 | 16 | 17 | 19 min | 29.6 ‡ |

## Majority passes by level

| Configuration | L1<br>3 | L2<br>3 | L3<br>3 | L4<br>7 | L5<br>7 | L6<br>7 |
| --- | --- | --- | --- | --- | --- | --- |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 3 | 2 | 3 | 5 (+1) | 6 | 7 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | 3 | 3 | 3 | 6 | 2 (+2) | 3 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | 3 | 3 | 2 | 3 (+2) | 5 (+1) | 0 |

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB.
