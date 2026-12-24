[한국어](README.md) · English

# Korean coding and reasoning benchmark for local AI models

How many of 123 Korean-language questions can open-weight models solve on a single Mac Studio? Each combination of model, engine, LoRA, and DFlash is measured separately. Three cloud models, Claude Sonnet 5.6, Claude Haiku 5.5, and GPT-6 Luna, took the same questions for comparison.

## Results

**First place: Muse Glimmer 1.5 on llama.cpp, passing 121 of 123 questions.** Mistral 5 Nano is second, with 1 fewer passed and 1.7× the decode speed.

| Rank | Model | Effort | Engine | LoRA | DFlash | Passed / attempted | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | — | **121** / 123 | 5 h 29 min | 46.1 | 39.2 GiB (7.7%) |
| 🥈 | **Mistral 5 Nano**<br>MXFP4 | max | llama.cpp | — | — | **120** / 123 | 8 h 58 min | 78.6 | 67.8 GiB (13.2%) |
| 🥉 | **Claude Haiku 5.5** | high | Anthropic Cloud | — | — | **119** / 123 | 42 min | 179.7 ‡ | — |
| 4 | **Claude Haiku 5.5** | xhigh | Anthropic Cloud | — | — | **119** / 123 | 59 min | 194.2 ‡ | — |
| 5 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | ✅ | **119** / 123 | 5 h 1 min | 79.9 | 40.9 GiB (8.0%) |
| 6 | **Claude Sonnet 5.6** | high | Anthropic Cloud | — | — | **118** / 123 | 14 min | 116.6 ‡ | — |
| 7 | **Claude Haiku 5.5** | medium | Anthropic Cloud | — | — | **118** / 123 | 34 min | 198.4 ‡ | — |
| 8 | **DeepSeek V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | — | **118** / 123 | 7 h 58 min | 44.4 | 271.3 GiB (53.0%) |
| 9 | **Claude Sonnet 5.6** | medium | Anthropic Cloud | — | — | **115** / 123 | 11 min | 103.5 ‡ | — |
| 10 | **Mistral 5 Flash**<br>MXFP4 | max | llama.cpp | — | — | **114** / 123 | 11 h 36 min | 31.3 | 238.4 GiB (46.6%) |
| 11 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | llama.cpp | ✅ | — | **102** / 123 | 8 h 54 min | 95.1 | 51.3 GiB (10.0%) |
| 12 | **GPT-6 Luna** | medium | OpenAI Cloud | — | — | **98** / 123 | 25 min | 37.9 ‡ | — |
| 13 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | Splash 1.8.1 | ✅ | ✅ | **91** / 123 | 1 h 16 min | 361.8 | 15.8 GiB (3.1%) |
| 14 | **Qwen3.8 Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | — | **52** / 56 | 8 h 29 min | 58.7 | 132.7 GiB (25.9%) |

Sorted by questions passed; ties go to the shorter total time, then the higher tok/s. Memory is the server process RSS and its share of 512 GiB. Total time sums the response times of attempted questions, excluding model loading and DeepSeek's manually stopped L5-23. Effort is the reasoning setting sent to the model; names and meanings differ by model, so they are not directly comparable. ‡ Cloud model: its speed includes queueing and network time and is not directly comparable with local decode speed.

> **In progress:** Qwen3.8 Flash Next (56/123). These are still working through the remaining questions, so their pass counts and ranks may rise.

### Ranking with format errors accepted

For reference: answers whose content matches the key but whose format was wrong count as passed here. The table above is the official ranking.

| Rank | Model | Effort | Engine | LoRA | DFlash | Passed / attempted | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Mistral 5 Flash**<br>MXFP4 | max | llama.cpp | — | — | **123** / 123 | 11 h 36 min | 31.3 | 238.4 GiB (46.6%) |
| 🥈 | **Claude Sonnet 5.6** | medium | Anthropic Cloud | — | — | **121** / 123 | 11 min | 103.5 ‡ | — |
| 🥉 | **Claude Sonnet 5.6** | high | Anthropic Cloud | — | — | **121** / 123 | 14 min | 116.6 ‡ | — |
| 4 | **Claude Haiku 5.5** | medium | Anthropic Cloud | — | — | **121** / 123 | 34 min | 198.4 ‡ | — |
| 5 | **Claude Haiku 5.5** | high | Anthropic Cloud | — | — | **121** / 123 | 42 min | 179.7 ‡ | — |
| 6 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | — | **121** / 123 | 5 h 29 min | 46.1 | 39.2 GiB (7.7%) |
| 7 | **Mistral 5 Nano**<br>MXFP4 | max | llama.cpp | — | — | **121** / 123 | 8 h 58 min | 78.6 | 67.8 GiB (13.2%) |
| 8 | **Claude Haiku 5.5** | xhigh | Anthropic Cloud | — | — | **120** / 123 | 59 min | 194.2 ‡ | — |
| 9 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | ✅ | **119** / 123 | 5 h 1 min | 79.9 | 40.9 GiB (8.0%) |
| 10 | **DeepSeek V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | — | **119** / 123 | 7 h 58 min | 44.4 | 271.3 GiB (53.0%) |
| 11 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | llama.cpp | ✅ | — | **108** / 123 | 8 h 54 min | 95.1 | 51.3 GiB (10.0%) |
| 12 | **GPT-6 Luna** | medium | OpenAI Cloud | — | — | **101** / 123 | 25 min | 37.9 ‡ | — |
| 13 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | Splash 1.8.1 | ✅ | ✅ | **97** / 123 | 1 h 16 min | 361.8 | 15.8 GiB (3.1%) |
| 14 | **Qwen3.8 Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | — | **52** / 56 | 8 h 29 min | 58.7 | 132.7 GiB (25.9%) |

### Open-weight ranking

Cloud models removed; only configurations run on this Mac, re-ranked.

| Rank | Model | Effort | Engine | LoRA | DFlash | Passed / attempted | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | — | **121** / 123 | 5 h 29 min | 46.1 | 39.2 GiB (7.7%) |
| 🥈 | **Mistral 5 Nano**<br>MXFP4 | max | llama.cpp | — | — | **120** / 123 | 8 h 58 min | 78.6 | 67.8 GiB (13.2%) |
| 🥉 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | ✅ | **119** / 123 | 5 h 1 min | 79.9 | 40.9 GiB (8.0%) |
| 4 | **DeepSeek V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | — | **118** / 123 | 7 h 58 min | 44.4 | 271.3 GiB (53.0%) |
| 5 | **Mistral 5 Flash**<br>MXFP4 | max | llama.cpp | — | — | **114** / 123 | 11 h 36 min | 31.3 | 238.4 GiB (46.6%) |
| 6 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | llama.cpp | ✅ | — | **102** / 123 | 8 h 54 min | 95.1 | 51.3 GiB (10.0%) |
| 7 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | Splash 1.8.1 | ✅ | ✅ | **91** / 123 | 1 h 16 min | 361.8 | 15.8 GiB (3.1%) |
| 8 | **Qwen3.8 Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | — | **52** / 56 | 8 h 29 min | 58.7 | 132.7 GiB (25.9%) |

#### Open-weight ranking with format errors accepted

| Rank | Model | Effort | Engine | LoRA | DFlash | Passed / attempted | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Mistral 5 Flash**<br>MXFP4 | max | llama.cpp | — | — | **123** / 123 | 11 h 36 min | 31.3 | 238.4 GiB (46.6%) |
| 🥈 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | — | **121** / 123 | 5 h 29 min | 46.1 | 39.2 GiB (7.7%) |
| 🥉 | **Mistral 5 Nano**<br>MXFP4 | max | llama.cpp | — | — | **121** / 123 | 8 h 58 min | 78.6 | 67.8 GiB (13.2%) |
| 4 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | ✅ | **119** / 123 | 5 h 1 min | 79.9 | 40.9 GiB (8.0%) |
| 5 | **DeepSeek V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | — | **119** / 123 | 7 h 58 min | 44.4 | 271.3 GiB (53.0%) |
| 6 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | llama.cpp | ✅ | — | **108** / 123 | 8 h 54 min | 95.1 | 51.3 GiB (10.0%) |
| 7 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | Splash 1.8.1 | ✅ | ✅ | **97** / 123 | 1 h 16 min | 361.8 | 15.8 GiB (3.1%) |
| 8 | **Qwen3.8 Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | — | **52** / 56 | 8 h 29 min | 58.7 | 132.7 GiB (25.9%) |

### Wrong answers and format errors

- **Wrong answer:** a value or judgment was wrong, or the submitted code failed a test. Answers wrong in both content and format count here.
- **Format error:** the content matches the key, but JSON syntax, array structure, label wording, or extra explanation broke the required format. It still counts as a failure.
- **No answer:** the output cap ran out or the run was stopped manually.

| Rank | Configuration | Engine | Passed | Wrong answer | Format error | No answer | Total failed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5 | llama.cpp | 121/123 | 2 | 0 | 0 | **2** |
| 🥈 | Mistral 5 Nano | llama.cpp | 120/123 | 1 | 1 | 1 | **3** |
| 🥉 | Claude Haiku 5.5 (high) | Anthropic Cloud | 119/123 | 1 | 2 | 1 | **4** |
| 4 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | 119/123 | 2 | 1 | 1 | **4** |
| 5 | Muse Glimmer 1.5 + DFlash | llama.cpp | 119/123 | 3 | 0 | 1 | **4** |
| 6 | Claude Sonnet 5.6 (high) | Anthropic Cloud | 118/123 | 2 | 3 | 0 | **5** |
| 7 | Claude Haiku 5.5 (medium) | Anthropic Cloud | 118/123 | 2 | 3 | 0 | **5** |
| 8 | DeepSeek V4.1 Flash 12.14 | llama.cpp | 118/123 | 2 | 1 | 2 | **5** |
| 9 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | 115/123 | 2 | 6 | 0 | **8** |
| 10 | Mistral 5 Flash | llama.cpp | 114/123 | 0 | 9 | 0 | **9** |
| 11 | Qwen4 35B A3B + LoRA | llama.cpp | 102/123 | 12 | 6 | 3 | **21** |
| 12 | GPT-6 Luna | OpenAI Cloud | 98/123 | 22 | 3 | 0 | **25** |
| 13 | Qwen4 35B A3B + LoRA + DFlash | Splash 1.8.1 | 91/123 | 24 | 6 | 2 | **32** |
| 14 | Qwen3.8 Flash Next | llama.cpp | 52/56 | 1 | 0 | 3 | **4** |

### Scores by area

Only configurations that attempted all 123 questions.

| Rank | Configuration | Effort | Coding | Reasoning | Summary | Classification | Overall | Total time | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5 | xhigh | 53/53 | 39/40 | 15/15 | 14/15 | **121/123** | 5 h 29 min | 46.1 |
| 🥈 | Mistral 5 Nano | max | 53/53 | 39/40 | 15/15 | 13/15 | **120/123** | 8 h 58 min | 78.6 |
| 🥉 | Claude Haiku 5.5 (high) | high | 53/53 | 38/40 | 15/15 | 13/15 | **119/123** | 42 min | 179.7 ‡ |
| 4 | Claude Haiku 5.5 (xhigh) | xhigh | 53/53 | 38/40 | 15/15 | 13/15 | **119/123** | 59 min | 194.2 ‡ |
| 5 | Muse Glimmer 1.5 + DFlash | xhigh | 50/53 | 39/40 | 15/15 | 15/15 | **119/123** | 5 h 1 min | 79.9 |
| 6 | Claude Sonnet 5.6 (high) | high | 50/53 | 40/40 | 15/15 | 13/15 | **118/123** | 14 min | 116.6 ‡ |
| 7 | Claude Haiku 5.5 (medium) | medium | 53/53 | 38/40 | 15/15 | 12/15 | **118/123** | 34 min | 198.4 ‡ |
| 8 | DeepSeek V4.1 Flash 12.14 | max | 52/53 | 38/40 | 15/15 | 13/15 | **118/123** | 7 h 58 min | 44.4 |
| 9 | Claude Sonnet 5.6 (medium) | medium | 48/53 | 38/40 | 15/15 | 14/15 | **115/123** | 11 min | 103.5 ‡ |
| 10 | Mistral 5 Flash | max | 53/53 | 39/40 | 15/15 | 7/15 | **114/123** | 11 h 36 min | 31.3 |
| 11 | Qwen4 35B A3B + LoRA | xhigh | 46/53 | 33/40 | 13/15 | 10/15 | **102/123** | 8 h 54 min | 95.1 |
| 12 | GPT-6 Luna | medium | 48/53 | 26/40 | 14/15 | 10/15 | **98/123** | 25 min | 37.9 ‡ |
| 13 | Qwen4 35B A3B + LoRA + DFlash | xhigh | 43/53 | 28/40 | 12/15 | 8/15 | **91/123** | 1 h 16 min | 361.8 |

### Details

- [Results by question](RESULTS.en.md#results-by-question): What each of the 123 questions tests and who passed it
- [Why answers failed](RESULTS.en.md#why-answers-failed): The cause found for every failed question
- [Speed and memory](RESULTS.en.md#speed-and-memory): Engine builds, context, output caps, and measured memory
- [Scores by difficulty](RESULTS.en.md#scores-by-difficulty): Passes from the easiest to the hardest level

## What the benchmark covers

| Difficulty | Coding | Reasoning | Summary | Classification | Total |
| --- | --- | --- | --- | --- | --- |
| L1 · Easy | 7 | 5 | 3 | 3 | 18 |
| L2 · Lower intermediate | 8 | 6 | 3 | 3 | 20 |
| L3 · Intermediate | 10 | 8 | 3 | 3 | 24 |
| L4 · Upper intermediate | 9 | 8 | 3 | 3 | 23 |
| L5 · Hard | 19 | 13 | 3 | 3 | 38 |
| **Total** | **53** | **40** | **15** | **15** | **123** |

- **Coding:** write a function or fix a bug using only the Python standard library. Every public example and hidden test must pass.
- **Reasoning:** work out answers about code, SQL, concurrency, games, and optimization.
- **Summary:** extract only the confirmed facts from conversations or records into fixed fields.
- **Classification:** apply prioritized rules in order.

Reasoning, summary, and classification answers must match the expected JSON in both value and structure. Correct content with extra explanation or the wrong format still fails.

## Method

- **Hardware:** Mac Studio M5 Ultra with 512 GiB of unified memory
- **Attempts:** one per question, in a fresh conversation without tools; local models run at temperature 0 and seed 42
- **Cloud models:** Claude Sonnet 5.6 and Haiku 5.5 were called through an Anthropic subscription and GPT-6 Luna through an OpenAI subscription, with no temperature or seed set. The one-line default system prompt that subscription calls require was included. The benchmark requests contained no answers or grading tests.
- **Merging:** configurations tested in several batches are combined without counting any question twice
- **Caveat:** with a single attempt, a gap of one or two questions may be chance. Output caps and context lengths also differ between configurations

The question text, answers, grading tests, and model responses are not published. Questions that leak into training data would make later comparisons unreliable.

Last updated: 2026-12-24
