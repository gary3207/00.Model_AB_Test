[한국어](README.md) · English

# Korean coding and reasoning benchmark for local AI models

How many of 123 Korean-language questions can open-weight models solve on a single Mac Studio? Each combination of model, engine, LoRA, and DFlash is measured separately.

**Best open-weight model: Muse Glimmer 1.5, passing 121 of 123 questions.** Including the cloud models measured for comparison, Claude Opus 5.6 (high) (123) is first. → [Rankings including cloud models](docs/cloud.en.md)

## Top 5 by model

| Rank | Configuration | Coding<br>53 | Reasoning<br>40 | Summary<br>15 | Classification<br>15 | Overall<br>123 | Total time | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5 | 53 | 39 | 15 | 14 | **121** | 5 h<br>29 min | 39.2 GiB<br>(7.7%) |
| 🥈 | Mistral 5 Nano | 53 | 39 | 15 | 13 (+1) | **120** | 8 h<br>58 min | 67.8 GiB<br>(13.2%) |
| 🥉 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | 51 | 38 | 15 | 15 | **119** | 2 h<br>43 min | 19.4 GiB<br>(3.8%) |
| 4 | Muse Glimmer 1.5<br>+ DFlash | 50 | 39 | 15 | 15 | **119** | 5 h<br>1 min | 40.9 GiB<br>(8.0%) |
| 5 | DeepSeek V4.1 Flash 12.14 | 52 | 38 | 15 | 13 (+1) | **118** | 7 h<br>58 min | 271.3 GiB<br>(53.0%) |

Sorted by questions passed; ties go to the shorter total time. → [Full ranking](docs/ranking.en.md)

## Coding top 5

| Rank | Configuration | Passed / 53 | Time |
| --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5 | **53** | 2 h 45 min |
| 🥈 | Mistral 5 Nano | **53** | 4 h 59 min |
| 🥉 | Mistral 5 Flash | **53** | 6 h 45 min |
| 4 | DeepSeek V4.1 Flash 12.14 | **52** | 6 h 16 min |
| 5 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | **51** | 1 h 29 min |

3 configurations score full marks, so time decides the order. → [Full coding ranking](docs/ranking.en.md#coding-ranking)

## Reasoning top 5

| Rank | Configuration | Passed / 40 | Time |
| --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5 | **39** | 2 h 24 min |
| 🥈 | Muse Glimmer 1.5<br>+ DFlash | **39** | 3 h 12 min |
| 🥉 | Mistral 5 Nano | **39** | 3 h 39 min |
| 4 | Mistral 5 Flash | **39** (+1) | 4 h 31 min |
| 5 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | **38** | 1 h 6 min |

→ [Full reasoning ranking](docs/ranking.en.md#reasoning-ranking)

## Summary top 5

| Rank | Configuration | Passed / 15 | Time |
| --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | **15** | 3 min |
| 🥈 | Muse Glimmer 1.5<br>+ DFlash | **15** | 5 min |
| 🥉 | Mistral 5 Nano | **15** | 5 min |
| 4 | DeepSeek V4.1 Flash 12.14 | **15** | 6 min |
| 5 | Muse Glimmer 1.5 | **15** | 8 min |

7 configurations score full marks, so time decides the order. → [Full summary ranking](docs/ranking.en.md#summary-ranking)

## Classification top 5

| Rank | Configuration | Passed / 15 | Time |
| --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | **15** | 5 min |
| 🥈 | Muse Glimmer 1.5<br>+ DFlash | **15** | 7 min |
| 🥉 | Muse Glimmer 1.5 | **14** | 12 min |
| 4 | Qwen3.8 Flash Next | **14** (+1) | 14 min |
| 5 | DeepSeek V4.1 Flash 12.14 | **13** (+1) | 8 min |

2 configurations score full marks, so time decides the order. → [Full classification ranking](docs/ranking.en.md#classification-ranking)

## Documents

| Page | Contents |
| --- | --- |
| [Open-weight rankings](docs/ranking.en.md) | Overall and per-area rankings, scores by model, ranking with format errors accepted |
| [Rankings including cloud models](docs/cloud.en.md) | The same tables with cloud models included |
| [Difficulty, speed and memory](docs/performance.en.md) | Scores by difficulty, tok/s, total time, memory, run settings |
| [Results by question](docs/questions.en.md) | What each of the 123 questions tests and who passed it |
| [Why answers failed](docs/failures.en.md) | Wrong-answer and format-error counts, with the cause of each failure |
| [Benchmark and method](docs/method.en.md) | Question mix, grading rules, measurement conditions |

Last updated: 2026-12-25
