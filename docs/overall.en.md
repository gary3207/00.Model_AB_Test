[한국어](overall.md) · English

# Overall rankings (cloud included)

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · **Overall rankings (cloud included)** · [Coding rankings](coding.en.md) · [Reasoning rankings](reasoning.en.md) · [Summary rankings](summary.en.md) · [Classification rankings](classification.en.md) · [Model details](models.en.md) · [Difficulty, speed and memory](performance.en.md) · [v4.2 scores by round](../ROUND_RESULTS.en.md) · [Benchmark and method](method.en.md)

All configurations, including the cloud models used for comparison.

Ranked by **majority passes → correct answers in the wrong format → shorter time → higher tok/s**. `(+10)` means ten more questions would pass if answers with the right content but the wrong format were accepted; they do not count as passed.

## Overall ranking

| Rank | Model | Effort | Engine | Passed<br>/ 170 | R1 | R2 | R3 | Passed 3/3 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | xhigh | Splash 1.8.1 | **135** (+10) | 128 | 130 | 130 | 94 | 10 h 24 min | 275.9 | 38.5 GiB<br>(7.5%) |
| 🥈 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | high | OpenAI Cloud | **129** (+2) | 122 | 120 | 131 | 99 | 2 h 53 min | 39.1 ‡ | — |
| 🥉 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | medium | OpenAI Cloud | **120** (+3) | 113 | 117 | 115 | 86 | 1 h 55 min | 38.2 ‡ | — |

Time is the sum of response times over 3 rounds; tok/s is the median per-question generation speed. ‡ divides output tokens by total response time, so it includes queueing and network time for cloud models and prompt processing for muse-inference and is not directly comparable with the other local configurations. Memory is the peak RSS of the server process and its share of 512 GiB. Effort names mean different things for different models.

## Scores by model

The number under each area is its question count.

| Rank | Configuration | Effort | Coding<br>60 | Reasoning<br>50 | Summary<br>30 | Classification<br>30 | Overall<br>170 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.en.md) | xhigh | 52 (+1) | 28 (+8) | 29 | 26 (+1) | **135** (+10) | 275.9 |
| 🥈 | [GPT‑6 Luna (high)](models/gpt6-luna-high.en.md) | high | 57 | 27 | 25 | 20 (+2) | **129** (+2) | 39.1 ‡ |
| 🥉 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.en.md) | medium | 50 | 25 | 29 | 16 (+3) | **120** (+3) | 38.2 ‡ |
