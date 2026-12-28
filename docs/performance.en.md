[한국어](performance.md) · English

# Difficulty, speed and memory

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · [Overall rankings (cloud included)](overall.en.md) · [Coding rankings](coding.en.md) · [Reasoning rankings](reasoning.en.md) · [Summary rankings](summary.en.md) · [Classification rankings](classification.en.md) · [Model details](models.en.md) · **Difficulty, speed and memory** · [v4.2 scores by round](../ROUND_RESULTS.en.md) · [Benchmark and method](method.en.md)

## Majority passes by level

L1 is the easiest and L6 the hardest. The number under each level is its question count.

| Configuration | L1<br>18 | L2<br>20 | L3<br>24 | L4<br>33 | L5<br>48 | L6<br>27 |
| --- | --- | --- | --- | --- | --- | --- |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 18 | 18 (+1) | 22 (+1) | 25 (+5) | 33 (+2) | 19 (+1) |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | 18 | 20 | 21 | 29 | 27 (+2) | 14 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | 18 | 18 | 22 | 26 (+2) | 27 (+1) | 9 |

## Speed and memory

| Rank | Configuration | tok/s | Total time | Server RSS | System wired |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | 275.9 | 10 h 24 min | 38.5 GiB<br>(7.5%) | 71.9 GiB<br>(14.0%) |
| 🥈 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | 39.1 ‡ | 2 h 53 min | — | — |
| 🥉 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | 38.2 ‡ | 1 h 55 min | — | — |

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB. Wired is system-wide, so do not add it to RSS.
