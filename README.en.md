[한국어](README.md) · English

# Korean coding and reasoning benchmark for local AI models

How many of 123 Korean-language questions can open-weight models solve on a single Mac Studio? Each combination of model, engine, LoRA, and DFlash is measured separately.

- **Best open-weight model:** Muse Glimmer 1.5, 121 of 123 passed
- **Best overall (cloud included):** Claude Opus 5.6 (high), 123 passed

Ranked by **fully correct answers → correct answers in the wrong format → shorter time → higher tok/s**. `(+9)` means nine more answers had the right content but the wrong format; they do not count as passed. Area ranks use the counts and time for that area.

## Open-weight rankings

→ [Full tables](docs/open-weight.en.md)

### Top 5 by model

| Rank | Configuration | Coding<br>53 | Reasoning<br>40 | Summary<br>15 | Classification<br>15 | Overall<br>123 | Total time | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5 | 53 | 39 | 15 | 14 | **121** | 5 h<br>29 min | 39.2 GiB<br>(7.7%) |
| 🥈 | Mistral 5 Nano | 53 | 39 | 15 | 13 (+1) | **120** (+1) | 8 h<br>58 min | 67.8 GiB<br>(13.2%) |
| 🥉 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | 51 | 38 | 15 | 15 | **119** | 2 h<br>43 min | 19.4 GiB<br>(3.8%) |
| 4 | Muse Glimmer 1.5<br>+ DFlash | 50 | 39 | 15 | 15 | **119** | 5 h<br>1 min | 40.9 GiB<br>(8.0%) |
| 5 | DeepSeek V4.1 Flash 12.14 | 52 | 38 | 15 | 13 (+1) | **118** (+1) | 7 h<br>58 min | 271.3 GiB<br>(53.0%) |

### Coding top 5

| Rank | Configuration | Passed / 53 | Time |
| --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5 | **53** | 2 h 45 min |
| 🥈 | Mistral 5 Nano | **53** | 4 h 59 min |
| 🥉 | Mistral 5 Flash | **53** | 6 h 45 min |
| 4 | DeepSeek V4.1 Flash 12.14 | **52** | 6 h 16 min |
| 5 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | **51** | 1 h 29 min |

3 configurations score full marks, so time decides the order. → [Full coding ranking](docs/open-weight.en.md#coding-ranking)

### Reasoning top 5

| Rank | Configuration | Passed / 40 | Time |
| --- | --- | --- | --- |
| 🥇 | Mistral 5 Flash | **39** (+1) | 4 h 31 min |
| 🥈 | Muse Glimmer 1.5 | **39** | 2 h 24 min |
| 🥉 | Muse Glimmer 1.5<br>+ DFlash | **39** | 3 h 12 min |
| 4 | Mistral 5 Nano | **39** | 3 h 39 min |
| 5 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | **38** | 1 h 6 min |

→ [Full reasoning ranking](docs/open-weight.en.md#reasoning-ranking)

### Summary top 5

| Rank | Configuration | Passed / 15 | Time |
| --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | **15** | 3 min |
| 🥈 | Muse Glimmer 1.5<br>+ DFlash | **15** | 5 min |
| 🥉 | Mistral 5 Nano | **15** | 5 min |
| 4 | DeepSeek V4.1 Flash 12.14 | **15** | 6 min |
| 5 | Muse Glimmer 1.5 | **15** | 8 min |

7 configurations score full marks, so time decides the order. → [Full summary ranking](docs/open-weight.en.md#summary-ranking)

### Classification top 5

| Rank | Configuration | Passed / 15 | Time |
| --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | **15** | 5 min |
| 🥈 | Muse Glimmer 1.5<br>+ DFlash | **15** | 7 min |
| 🥉 | Qwen3.8 Flash Next | **14** (+1) | 14 min |
| 4 | Muse Glimmer 1.5 | **14** | 12 min |
| 5 | DeepSeek V4.1 Flash 12.14 | **13** (+1) | 8 min |

2 configurations score full marks, so time decides the order. → [Full classification ranking](docs/open-weight.en.md#classification-ranking)

## Overall rankings (cloud included)

→ [Full tables](docs/overall.en.md)

### Top 5 by model

| Rank | Configuration | Coding<br>53 | Reasoning<br>40 | Summary<br>15 | Classification<br>15 | Overall<br>123 | Total time | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (high) | 53 | 40 | 15 | 15 | **123** | 15 min | — |
| 🥈 | GPT‑6.2 Sol (high) | 53 | 40 | 15 | 15 | **123** | 20 min | — |
| 🥉 | Claude Sonnet 5.6 (xhigh) | 53 | 40 | 15 | 15 | **123** | 21 min | — |
| 4 | Claude Opus 5.6 (medium) | 53 | 39 | 15 | 15 | **122** | 13 min | — |
| 5 | GPT‑6.1 Terra (xhigh) | 53 | 40 | 15 | 13 | **121** | 24 min | — |

### Coding top 5

| Rank | Configuration | Passed / 53 | Time |
| --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (medium) | **53** | 6 min |
| 🥈 | GPT‑6.1 Terra (medium) | **53** | 6 min |
| 🥉 | GPT‑6.2 Sol (medium) | **53** | 7 min |
| 4 | Claude Opus 5.6 (high) | **53** | 7 min |
| 5 | Claude Haiku 5.5 (medium) | **53** | 9 min |

13 configurations score full marks, so time decides the order. → [Full coding ranking](docs/overall.en.md#coding-ranking)

### Reasoning top 5

| Rank | Configuration | Passed / 40 | Time |
| --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (high) | **40** | 6 min |
| 🥈 | Claude Sonnet 5.6 (high) | **40** | 7 min |
| 🥉 | GPT‑6.2 Sol (high) | **40** | 8 min |
| 4 | Claude Sonnet 5.6 (xhigh) | **40** | 10 min |
| 5 | GPT‑6.1 Terra (xhigh) | **40** | 11 min |

5 configurations score full marks, so time decides the order. → [Full reasoning ranking](docs/overall.en.md#reasoning-ranking)

### Summary top 5

| Rank | Configuration | Passed / 15 | Time |
| --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (medium) | **15** | 32 s |
| 🥈 | Claude Sonnet 5.6 (medium) | **15** | 33 s |
| 🥉 | Claude Opus 5.6 (high) | **15** | 34 s |
| 4 | Claude Sonnet 5.6 (high) | **15** | 39 s |
| 5 | GPT‑6.1 Terra (medium) | **15** | 48 s |

23 configurations score full marks, so time decides the order. → [Full summary ranking](docs/overall.en.md#summary-ranking)

### Classification top 5

| Rank | Configuration | Passed / 15 | Time |
| --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (medium) | **15** | 38 s |
| 🥈 | Claude Opus 5.6 (high) | **15** | 42 s |
| 🥉 | Claude Sonnet 5.6 (xhigh) | **15** | 1 min |
| 4 | GPT‑6.2 Sol (high) | **15** | 1 min |
| 5 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | **15** | 5 min |

6 configurations score full marks, so time decides the order. → [Full classification ranking](docs/overall.en.md#classification-ranking)

## Documents

| Page | Contents |
| --- | --- |
| [Open-weight rankings](docs/open-weight.en.md) | Overall and per-area rankings for configurations run on this Mac |
| [Overall rankings (cloud included)](docs/overall.en.md) | The same tables with cloud models included |
| [Difficulty, speed and memory](docs/performance.en.md) | Scores by difficulty, tok/s, total time, memory, run settings |
| [Results by question](docs/questions.en.md) | What each of the 123 questions tests and who passed it |
| [Why answers failed](docs/failures.en.md) | Wrong-answer and format-error counts, with the cause of each failure |
| [Benchmark and method](docs/method.en.md) | Question mix, grading rules, measurement conditions |

Last updated: 2026-12-25
