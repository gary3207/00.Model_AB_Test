[한국어](RESULTS.md) · English

# Detailed results

[← Back to the leaderboard](README.en.md)

[Scores by area](#scores-by-area) · [Scores by difficulty](#scores-by-difficulty) · [Speed and memory](#speed-and-memory) · [Results by question](#results-by-question) · [Why answers failed](#why-answers-failed)

Every table follows the leaderboard order. Scores are `passed/attempted` out of 123 questions.

## Scores by area

| Rank | Configuration | Effort | Engine | Coding | Reasoning | Summary | Classification | Overall | Total time | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (high) | high | Anthropic Cloud | 53/53 | 40/40 | 15/15 | 15/15 | **123/123** | 15 min | 67.7 ‡ |
| 🥈 | Claude Sonnet 5.6 (xhigh) | xhigh | Anthropic Cloud | 53/53 | 40/40 | 15/15 | 15/15 | **123/123** | 21 min | 136.2 ‡ |
| 🥉 | Claude Opus 5.6 (medium) | medium | Anthropic Cloud | 53/53 | 39/40 | 15/15 | 15/15 | **122/123** | 13 min | 63.7 ‡ |
| 4 | GPT-6.1 Terra (xhigh) | xhigh | OpenAI Cloud | 53/53 | 40/40 | 15/15 | 13/15 | **121/123** | 24 min | 30.7 ‡ |
| 5 | Muse Glimmer 1.5 | xhigh | llama.cpp | 53/53 | 39/40 | 15/15 | 14/15 | **121/123** | 5 h 29 min | 46.1 |
| 6 | GPT-6.2 Sol | medium | OpenAI Cloud | 53/53 | 38/40 | 15/15 | 14/15 | **120/123** | 15 min | 26.2 ‡ |
| 7 | Mistral 5 Nano | max | llama.cpp | 53/53 | 39/40 | 15/15 | 13/15 | **120/123** | 8 h 58 min | 78.6 |
| 8 | Claude Haiku 5.5 (high) | high | Anthropic Cloud | 53/53 | 38/40 | 15/15 | 13/15 | **119/123** | 42 min | 179.7 ‡ |
| 9 | Claude Haiku 5.5 (xhigh) | xhigh | Anthropic Cloud | 53/53 | 38/40 | 15/15 | 13/15 | **119/123** | 59 min | 194.2 ‡ |
| 10 | Muse Glimmer 1.5 + DFlash (muse-inference) | xhigh | muse-inference | 51/53 | 38/40 | 15/15 | 15/15 | **119/123** | 2 h 43 min | 108.3 ‡ |
| 11 | Muse Glimmer 1.5 + DFlash | xhigh | llama.cpp | 50/53 | 39/40 | 15/15 | 15/15 | **119/123** | 5 h 1 min | 79.9 |
| 12 | Claude Sonnet 5.6 (high) | high | Anthropic Cloud | 50/53 | 40/40 | 15/15 | 13/15 | **118/123** | 14 min | 116.6 ‡ |
| 13 | Claude Haiku 5.5 (medium) | medium | Anthropic Cloud | 53/53 | 38/40 | 15/15 | 12/15 | **118/123** | 34 min | 198.4 ‡ |
| 14 | DeepSeek V4.1 Flash 12.14 | max | llama.cpp | 52/53 | 38/40 | 15/15 | 13/15 | **118/123** | 7 h 58 min | 44.4 |
| 15 | Claude Sonnet 5.6 (medium) | medium | Anthropic Cloud | 48/53 | 38/40 | 15/15 | 14/15 | **115/123** | 11 min | 103.5 ‡ |
| 16 | GPT-6.1 Terra (medium) | medium | OpenAI Cloud | 53/53 | 33/40 | 15/15 | 14/15 | **115/123** | 13 min | 28.5 ‡ |
| 17 | GPT-6.1 Terra (high) | high | OpenAI Cloud | 52/53 | 34/40 | 15/15 | 13/15 | **114/123** | 16 min | 31.5 ‡ |
| 18 | Mistral 5 Flash | max | llama.cpp | 53/53 | 39/40 | 15/15 | 7/15 | **114/123** | 11 h 36 min | 31.3 |
| 19 | Qwen3.8 Flash Next | xhigh | llama.cpp | 47/53 | 37/40 | 15/15 | 14/15 | **113/123** | 18 h 32 min | 58.4 |
| 20 | GPT-6 Luna (xhigh) | xhigh | OpenAI Cloud | 50/53 | 32/40 | 15/15 | 10/15 | **107/123** | 1 h 4 min | 39.8 ‡ |
| 21 | GPT-6 Luna (high) | high | OpenAI Cloud | 50/53 | 27/40 | 15/15 | 11/15 | **103/123** | 33 min | 38.1 ‡ |
| 22 | Qwen4 35B A3B + LoRA | xhigh | llama.cpp | 46/53 | 33/40 | 14/15 | 10/15 | **103/123** | 8 h 54 min | 95.1 |
| 23 | GPT-6 Luna (medium) | medium | OpenAI Cloud | 48/53 | 26/40 | 15/15 | 10/15 | **99/123** | 25 min | 37.9 ‡ |
| 24 | Qwen4 35B A3B + LoRA + DFlash | xhigh | Splash 1.8.1 | 43/53 | 28/40 | 12/15 | 8/15 | **91/123** | 1 h 16 min | 361.8 |

### Format errors by area

`14 (+1)/15` means 14 of 15 passed, plus one more answer whose content matched the key but whose format was wrong. Ranks follow passes.

| Rank | Configuration | Coding | Reasoning | Summary | Classification | Passed | Format error | With format errors accepted |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (high) | 53/53 | 40/40 | 15/15 | 15/15 | 123 | 0 | 123 |
| 🥈 | Claude Sonnet 5.6 (xhigh) | 53/53 | 40/40 | 15/15 | 15/15 | 123 | 0 | 123 |
| 🥉 | Claude Opus 5.6 (medium) | 53/53 | 39/40 | 15/15 | 15/15 | 122 | 0 | 122 |
| 4 | GPT-6.1 Terra (xhigh) | 53/53 | 40/40 | 15/15 | 13/15 | 121 | 0 | 121 |
| 5 | Muse Glimmer 1.5 | 53/53 | 39/40 | 15/15 | 14/15 | 121 | 0 | 121 |
| 6 | GPT-6.2 Sol | 53/53 | 38/40 | 15/15 | 14 (+1)/15 | 120 | 1 | 121 |
| 7 | Mistral 5 Nano | 53/53 | 39/40 | 15/15 | 13 (+1)/15 | 120 | 1 | 121 |
| 8 | Claude Haiku 5.5 (high) | 53/53 | 38 (+1)/40 | 15/15 | 13 (+1)/15 | 119 | 2 | 121 |
| 9 | Claude Haiku 5.5 (xhigh) | 53/53 | 38/40 | 15/15 | 13 (+1)/15 | 119 | 1 | 120 |
| 10 | Muse Glimmer 1.5 + DFlash (muse-inference) | 51/53 | 38/40 | 15/15 | 15/15 | 119 | 0 | 119 |
| 11 | Muse Glimmer 1.5 + DFlash | 50/53 | 39/40 | 15/15 | 15/15 | 119 | 0 | 119 |
| 12 | Claude Sonnet 5.6 (high) | 50 (+3)/53 | 40/40 | 15/15 | 13/15 | 118 | 3 | 121 |
| 13 | Claude Haiku 5.5 (medium) | 53/53 | 38 (+1)/40 | 15/15 | 12 (+2)/15 | 118 | 3 | 121 |
| 14 | DeepSeek V4.1 Flash 12.14 | 52/53 | 38/40 | 15/15 | 13 (+1)/15 | 118 | 1 | 119 |
| 15 | Claude Sonnet 5.6 (medium) | 48 (+5)/53 | 38/40 | 15/15 | 14 (+1)/15 | 115 | 6 | 121 |
| 16 | GPT-6.1 Terra (medium) | 53/53 | 33/40 | 15/15 | 14 (+1)/15 | 115 | 1 | 116 |
| 17 | GPT-6.1 Terra (high) | 52/53 | 34/40 | 15/15 | 13 (+2)/15 | 114 | 2 | 116 |
| 18 | Mistral 5 Flash | 53/53 | 39 (+1)/40 | 15/15 | 7 (+8)/15 | 114 | 9 | 123 |
| 19 | Qwen3.8 Flash Next | 47/53 | 37/40 | 15/15 | 14 (+1)/15 | 113 | 1 | 114 |
| 20 | GPT-6 Luna (xhigh) | 50/53 | 32/40 | 15/15 | 10 (+4)/15 | 107 | 4 | 111 |
| 21 | GPT-6 Luna (high) | 50/53 | 27/40 | 15/15 | 11 (+3)/15 | 103 | 3 | 106 |
| 22 | Qwen4 35B A3B + LoRA | 46 (+1)/53 | 33 (+1)/40 | 14 (+1)/15 | 10 (+3)/15 | 103 | 6 | 109 |
| 23 | GPT-6 Luna (medium) | 48/53 | 26/40 | 15/15 | 10 (+3)/15 | 99 | 3 | 102 |
| 24 | Qwen4 35B A3B + LoRA + DFlash | 43 (+2)/53 | 28 (+1)/40 | 12 (+1)/15 | 8 (+2)/15 | 91 | 6 | 97 |

## Scores by difficulty

L1 is the easiest level and L5 the hardest.

| Rank | Configuration | Engine | L1 | L2 | L3 | L4 | L5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (high) | Anthropic Cloud | 18/18 | 20/20 | 24/24 | 23/23 | 38/38 |
| 🥈 | Claude Sonnet 5.6 (xhigh) | Anthropic Cloud | 18/18 | 20/20 | 24/24 | 23/23 | 38/38 |
| 🥉 | Claude Opus 5.6 (medium) | Anthropic Cloud | 18/18 | 20/20 | 23/24 | 23/23 | 38/38 |
| 4 | GPT-6.1 Terra (xhigh) | OpenAI Cloud | 17/18 | 20/20 | 24/24 | 23/23 | 37/38 |
| 5 | Muse Glimmer 1.5 | llama.cpp | 17/18 | 20/20 | 24/24 | 23/23 | 37/38 |
| 6 | GPT-6.2 Sol | OpenAI Cloud | 18/18 | 20/20 | 23/24 | 23/23 | 36/38 |
| 7 | Mistral 5 Nano | llama.cpp | 17/18 | 20/20 | 24/24 | 23/23 | 36/38 |
| 8 | Claude Haiku 5.5 (high) | Anthropic Cloud | 18/18 | 20/20 | 24/24 | 23/23 | 34/38 |
| 9 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | 18/18 | 20/20 | 24/24 | 22/23 | 35/38 |
| 10 | Muse Glimmer 1.5 + DFlash (muse-inference) | muse-inference | 18/18 | 20/20 | 24/24 | 23/23 | 34/38 |
| 11 | Muse Glimmer 1.5 + DFlash | llama.cpp | 18/18 | 20/20 | 24/24 | 23/23 | 34/38 |
| 12 | Claude Sonnet 5.6 (high) | Anthropic Cloud | 17/18 | 20/20 | 24/24 | 22/23 | 35/38 |
| 13 | Claude Haiku 5.5 (medium) | Anthropic Cloud | 17/18 | 19/20 | 24/24 | 22/23 | 36/38 |
| 14 | DeepSeek V4.1 Flash 12.14 | llama.cpp | 18/18 | 20/20 | 24/24 | 21/23 | 35/38 |
| 15 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | 17/18 | 20/20 | 24/24 | 20/23 | 34/38 |
| 16 | GPT-6.1 Terra (medium) | OpenAI Cloud | 18/18 | 20/20 | 22/24 | 22/23 | 33/38 |
| 17 | GPT-6.1 Terra (high) | OpenAI Cloud | 18/18 | 20/20 | 23/24 | 22/23 | 31/38 |
| 18 | Mistral 5 Flash | llama.cpp | 17/18 | 17/20 | 22/24 | 21/23 | 37/38 |
| 19 | Qwen3.8 Flash Next | llama.cpp | 18/18 | 17/20 | 22/24 | 23/23 | 33/38 |
| 20 | GPT-6 Luna (xhigh) | OpenAI Cloud | 17/18 | 18/20 | 21/24 | 22/23 | 29/38 |
| 21 | GPT-6 Luna (high) | OpenAI Cloud | 18/18 | 20/20 | 21/24 | 17/23 | 27/38 |
| 22 | Qwen4 35B A3B + LoRA | llama.cpp | 17/18 | 18/20 | 23/24 | 21/23 | 24/38 |
| 23 | GPT-6 Luna (medium) | OpenAI Cloud | 18/18 | 18/20 | 22/24 | 20/23 | 21/38 |
| 24 | Qwen4 35B A3B + LoRA + DFlash | Splash 1.8.1 | 14/18 | 16/20 | 20/24 | 16/23 | 25/38 |

## Speed and memory

| Rank | Configuration | tok/s | Total time | Server RSS | System wired | Memory reading |
| --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (high) | 67.7 ‡ | 15 min (123 questions) | — | — | — |
| 🥈 | Claude Sonnet 5.6 (xhigh) | 136.2 ‡ | 21 min (123 questions) | — | — | — |
| 🥉 | Claude Opus 5.6 (medium) | 63.7 ‡ | 13 min (123 questions) | — | — | — |
| 4 | GPT-6.1 Terra (xhigh) | 30.7 ‡ | 24 min (123 questions) | — | — | — |
| 5 | Muse Glimmer 1.5 | 46.1 | 5 h 29 min (123 questions) | 39.2 GiB (7.7%) | 41.9 GiB (8.2%) | Peak during run |
| 6 | GPT-6.2 Sol | 26.2 ‡ | 15 min (123 questions) | — | — | — |
| 7 | Mistral 5 Nano | 78.6 | 8 h 58 min (123 questions) | 67.8 GiB (13.2%) | 128.6 GiB (25.1%) | Peak during run |
| 8 | Claude Haiku 5.5 (high) | 179.7 ‡ | 42 min (123 questions) | — | — | — |
| 9 | Claude Haiku 5.5 (xhigh) | 194.2 ‡ | 59 min (123 questions) | — | — | — |
| 10 | Muse Glimmer 1.5 + DFlash (muse-inference) | 108.3 ‡ | 2 h 43 min (123 questions) | 19.4 GiB (3.8%) | 26.4 GiB (5.2%) | Peak during run |
| 11 | Muse Glimmer 1.5 + DFlash | 79.9 | 5 h 1 min (123 questions) | 40.9 GiB (8.0%) | 43.0 GiB (8.4%) | Peak during run |
| 12 | Claude Sonnet 5.6 (high) | 116.6 ‡ | 14 min (123 questions) | — | — | — |
| 13 | Claude Haiku 5.5 (medium) | 198.4 ‡ | 34 min (123 questions) | — | — | — |
| 14 | DeepSeek V4.1 Flash 12.14 | 44.4 | 7 h 58 min (123 questions) | 271.3 GiB (53.0%) | 203.5 GiB (39.7%) | Peak during run |
| 15 | Claude Sonnet 5.6 (medium) | 103.5 ‡ | 11 min (123 questions) | — | — | — |
| 16 | GPT-6.1 Terra (medium) | 28.5 ‡ | 13 min (123 questions) | — | — | — |
| 17 | GPT-6.1 Terra (high) | 31.5 ‡ | 16 min (123 questions) | — | — | — |
| 18 | Mistral 5 Flash | 31.3 | 11 h 36 min (123 questions) | 238.4 GiB (46.6%) | 241.5 GiB (47.2%) | Peak during run |
| 19 | Qwen3.8 Flash Next | 58.4 | 18 h 32 min (123 questions) | 162.7 GiB (31.8%) | 140.7 GiB (27.5%) | Peak during run |
| 20 | GPT-6 Luna (xhigh) | 39.8 ‡ | 1 h 4 min (123 questions) | — | — | — |
| 21 | GPT-6 Luna (high) | 38.1 ‡ | 33 min (123 questions) | — | — | — |
| 22 | Qwen4 35B A3B + LoRA | 95.1 | 8 h 54 min (123 questions) | 51.3 GiB (10.0%) | 64.8 GiB (12.7%) | Peak during run |
| 23 | GPT-6 Luna (medium) | 37.9 ‡ | 25 min (123 questions) | — | — | — |
| 24 | Qwen4 35B A3B + LoRA + DFlash | 361.8 | 1 h 16 min (123 questions) | 15.8 GiB (3.1%) | 46.1 GiB (9.0%) | Peak during run |

- **tok/s:** median decode speed per question. ‡ is output tokens divided by total response time. Models split text into tokens differently, so equal speeds need not mean equal amounts of text.
- **Total time:** sum of response times per question; excludes model loading. DeepSeek's L5-23 was stopped manually and is left out of time and speed figures.
- **Memory:** RSS covers the server process and wired covers the whole system, so they must not be added. Percentages are of 512 GiB.
- **Coverage:** for configurations run in batches, memory comes only from the batches where it was recorded.
- **muse-inference + DFlash:** memory was not recorded during the 123-question run; the figure is the peak from rerunning five long-output questions (L5-01, L5-29, L5-30, L5-32, L5-33).

### Run settings

| Rank | Configuration | Quantization | Engine build | Context | Output cap | Reasoning effort |
| --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (high) | — | Anthropic Cloud | — | 128,000 | high |
| 🥈 | Claude Sonnet 5.6 (xhigh) | — | Anthropic Cloud | — | 128,000 | xhigh |
| 🥉 | Claude Opus 5.6 (medium) | — | Anthropic Cloud | — | 128,000 | medium |
| 4 | GPT-6.1 Terra (xhigh) | — | OpenAI Cloud | — | Not set | xhigh |
| 5 | Muse Glimmer 1.5 | UD-Q4_K_XL | llama.cpp b13494 | 1,000,192 | 393,216 | xhigh |
| 6 | GPT-6.2 Sol | — | OpenAI Cloud | — | Not set | medium |
| 7 | Mistral 5 Nano | MXFP4 | llama.cpp b13494 | 1,000,192 | 393,216 | max |
| 8 | Claude Haiku 5.5 (high) | — | Anthropic Cloud | — | 128,000 | high |
| 9 | Claude Haiku 5.5 (xhigh) | — | Anthropic Cloud | — | 128,000 | xhigh |
| 10 | Muse Glimmer 1.5 + DFlash (muse-inference) | INT4 · KV 4bit | muse-inference 0.1.0rc7 | 1,000,000 | 393,216 | xhigh |
| 11 | Muse Glimmer 1.5 + DFlash | UD-Q4_K_XL | llama.cpp b13494 | 1,000,192 | 393,216–600,000 | xhigh |
| 12 | Claude Sonnet 5.6 (high) | — | Anthropic Cloud | — | 128,000 | high |
| 13 | Claude Haiku 5.5 (medium) | — | Anthropic Cloud | — | 128,000 | medium |
| 14 | DeepSeek V4.1 Flash 12.14 | UD-Q2_K_XL | llama.cpp b13494 | 1,000,192 | 393,216–600,000 | max |
| 15 | Claude Sonnet 5.6 (medium) | — | Anthropic Cloud | — | 128,000 | medium |
| 16 | GPT-6.1 Terra (medium) | — | OpenAI Cloud | — | Not set | medium |
| 17 | GPT-6.1 Terra (high) | — | OpenAI Cloud | — | Not set | high |
| 18 | Mistral 5 Flash | MXFP4 | llama.cpp b13494 | 1,000,192 | 393,216 | max |
| 19 | Qwen3.8 Flash Next | Q8_0 | llama.cpp b13146 | 262,144 | 261,414–261,922 | xhigh |
| 20 | GPT-6 Luna (xhigh) | — | OpenAI Cloud | — | Not set | xhigh |
| 21 | GPT-6 Luna (high) | — | OpenAI Cloud | — | Not set | high |
| 22 | Qwen4 35B A3B + LoRA | Q4_K_M | llama.cpp b13146 | 524,288 | 393,216 | xhigh |
| 23 | GPT-6 Luna (medium) | — | OpenAI Cloud | — | Not set | medium |
| 24 | Qwen4 35B A3B + LoRA + DFlash | Q4_K_M | Splash 1.8.1 | 1,000,000 | 393,216 | xhigh |

`medium`, `xhigh`, and `max` are the setting names each model accepts; across models they do not mean equal amounts of reasoning. Splash can give different answers when rerun with the same settings.

## Results by question

✅ passed · ❌ failed. `+DF` means DFlash. Causes are listed under [Why answers failed](#why-answers-failed).

<details>
<summary><b>L1 · Easy</b> (18 questions)</summary>

| ID | Area | What it tests | Opus high | Sonnet xhigh | Opus medium | Terra xhigh | Glimmer | Sol medium | Nano | Haiku high | Haiku xhigh | Glimmer muse | Glimmer +DF | Sonnet high | Haiku medium | DeepSeek | Sonnet medium | Terra medium | Terra high | Mistral Flash | Qwen3.8 | Luna xhigh | Luna high | Qwen4 +LoRA | Luna medium | Qwen4 +LoRA +DF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1-01 | Coding | Count the minimum number of six-slot boxes needed for the seedlings. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L1-02 | Coding | Remove one exact temporary prefix without changing the rest of the string. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L1-03 | Coding | Count non-null readings, matching SQL `COUNT(column)`. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L1-04 | Coding | Map symbols to legend names while preserving order and duplicates. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L1-05 | Coding | Sort integer offsets numerically without dropping duplicates. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L1-06 | Coding | Apply indexed label replacements in the order received. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L1-07 | Reasoning | Count comparisons per call in a linear search that stops on the first match. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L1-08 | Reasoning | Predict the serialized values after mutating a list shared by two variables. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L1-09 | Reasoning | Find the regression input that exposes a strict versus inclusive boundary. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L1-10 | Reasoning | Count UTF-8 bytes in phrases containing Hangul, Latin letters, and spaces. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L1-11 | Coding | Count all `ABA` occurrences, including overlaps. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ |
| L1-12 | Reasoning | Distinguish true, false, and undetermined claims from a one-way implication. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| L1-13 | Summary | Extract confirmed event details from the latest notice and leave the fee unresolved. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L1-14 | Classification | Classify returns as pending, on time, or late from the due and return dates. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L1-15 | Summary | Summarize the actual cause, repair, and observed outcome of an umbrella fault. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L1-16 | Summary | Separate completed work from the handoff task and identify where its supplies are kept. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| L1-17 | Classification | Classify lost-property messages as handing in a found item, looking up one's own item, or other. | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ❌ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| L1-18 | Classification | Classify replies to walk invitations as accepted, declined, or undecided. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ |

</details>

<details>
<summary><b>L2 · Lower intermediate</b> (20 questions)</summary>

| ID | Area | What it tests | Opus high | Sonnet xhigh | Opus medium | Terra xhigh | Glimmer | Sol medium | Nano | Haiku high | Haiku xhigh | Glimmer muse | Glimmer +DF | Sonnet high | Haiku medium | DeepSeek | Sonnet medium | Terra medium | Terra high | Mistral Flash | Qwen3.8 | Luna xhigh | Luna high | Qwen4 +LoRA | Luna medium | Qwen4 +LoRA +DF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L2-01 | Coding | Normalize spaces and tabs only, discarding empty entries and later duplicates. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ |
| L2-02 | Coding | Build a top-ranked shortlist that includes all ties at the cutoff. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L2-03 | Coding | Count readings from a finite periodic schedule in each half-open query window. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ |
| L2-04 | Coding | Apply settings edits where a null edit means deletion and other values are preserved. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L2-05 | Coding | Round signed adjustments per line, then aggregate them. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L2-06 | Coding | Find the last consecutively acknowledged page despite duplicates and gaps. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L2-07 | Coding | Map label numbers to coordinates in an alternating-direction grid. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L2-08 | Reasoning | Compare how outer-join predicate placement changes team rows and aggregates. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L2-09 | Reasoning | Find a minimal regression suite for two faulty literal-prefix implementations. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L2-10 | Reasoning | Trace editor values after a shallow copy and nested-list mutations. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ |
| L2-11 | Reasoning | Count test-function calls under lazy and eager evaluation. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L2-12 | Reasoning | Trace receipts from version-checked updates processed sequentially. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L2-13 | Coding | Read ragged rows by column while preserving explicit null cells. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L2-14 | Reasoning | Find conditional probabilities under two sampling schemes as reduced fractions. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| L2-15 | Summary | Summarize confirmed attendance, waiting list, and pending expansion after corrections. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L2-16 | Classification | Classify bikes using prioritized brake, pressure, and reservation rules. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L2-17 | Summary | Separate shared map feedback, reviewer-specific observations, and proposals. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L2-18 | Summary | Summarize missing props, reshipment ownership, and any unresolved date. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| L2-19 | Classification | Distinguish booking inquiries from action requests after honoring retractions. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| L2-20 | Classification | Classify leftover food using owner instructions and packaging exceptions. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ | ✅ | ❌ | ✅ | ✅ |

</details>

<details>
<summary><b>L3 · Intermediate</b> (24 questions)</summary>

| ID | Area | What it tests | Opus high | Sonnet xhigh | Opus medium | Terra xhigh | Glimmer | Sol medium | Nano | Haiku high | Haiku xhigh | Glimmer muse | Glimmer +DF | Sonnet high | Haiku medium | DeepSeek | Sonnet medium | Terra medium | Terra high | Mistral Flash | Qwen3.8 | Luna xhigh | Luna high | Qwen4 +LoRA | Luna medium | Qwen4 +LoRA +DF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L3-01 | Coding | Simulate locker operations with expiration boundaries and ordered same-time events. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L3-02 | Coding | Apply label replacements atomically only if all resulting labels are unique. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L3-03 | Coding | Find the shortest contiguous interval meeting both the quantity and inspection conditions. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L3-04 | Coding | Group interleaved logs per channel using mode and time-gap rules. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L3-05 | Coding | Look up historical prices using both effective time and revision order. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L3-06 | Coding | Process compressed credit and debit runs, rejecting individual out-of-bounds updates. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L3-07 | Coding | Process work subject to per-node capacities and route the remainder up a tree. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ✅ |
| L3-08 | Coding | Allocate inventory to color-specific requests before color-agnostic ones. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L3-09 | Reasoning | Select regression tests that distinguish independent notification-throttling mutants. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L3-10 | Reasoning | Trace aliasing after a shallow copy and evaluate alternatives for an independent snapshot. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L3-11 | Reasoning | Trace how join filters and nulls affect per-site counts, aggregates, and absent rows. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L3-12 | Reasoning | Trace a time-sliced queue where arrivals at the boundary precede requeueing. | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ |
| L3-13 | Reasoning | Evaluate route fares when consecutive rails must alternate colors. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ✅ |
| L3-14 | Reasoning | Trace cache hits, physical reads, and LRU state with prefetching. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| L3-15 | Coding | Remove qualifying color runs simultaneously per round and record deletion counts. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L3-16 | Coding | Split joined fragments into fields while respecting quoting and escaping. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L3-17 | Reasoning | Count distinct read/write interleavings by observed and final values. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| L3-18 | Reasoning | Enumerate membership totals consistent with overlapping club counts. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L3-19 | Summary | Summarize the approved library pilot, corrected counts, and unresolved decision. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L3-20 | Classification | Classify lockers using prioritized staff locks, valid sensor counts, disagreement, and thresholds. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L3-21 | Summary | Separate observed broadcast symptoms, the workaround, and the unconfirmed root cause. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ |
| L3-22 | Summary | Summarize approvals, dependencies, and next actions for printing and online publication. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L3-23 | Classification | Classify claims as entailed, contradicted, or undetermined by workshop facts. | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ |
| L3-24 | Classification | Classify pickup messages while updating the visit state sequentially. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

</details>

<details>
<summary><b>L4 · Upper intermediate</b> (23 questions)</summary>

| ID | Area | What it tests | Opus high | Sonnet xhigh | Opus medium | Terra xhigh | Glimmer | Sol medium | Nano | Haiku high | Haiku xhigh | Glimmer muse | Glimmer +DF | Sonnet high | Haiku medium | DeepSeek | Sonnet medium | Terra medium | Terra high | Mistral Flash | Qwen3.8 | Luna xhigh | Luna high | Qwen4 +LoRA | Luna medium | Qwen4 +LoRA +DF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L4-01 | Coding | Find the bin containing the kth ballot in a branching ledger version. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| L4-02 | Coding | Price FIFO shipments and trailing-item returns using the original ledger positions. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| L4-03 | Coding | Build a paginated snapshot from latest records at a fixed watermark, respecting deletions. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L4-04 | Coding | Find the earliest maximum-sum fixed-length window over a run-length encoding. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L4-05 | Coding | Decide what builds, reuses outputs, or fails under typed dependencies and artifact stamps. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L4-06 | Coding | Resolve simultaneous seating moves, collisions, and cascading blocked moves. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L4-07 | Reasoning | Compare calendar joins and date aggregates with duplicate inspection tags and null scores. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L4-08 | Reasoning | Pick a valid snapshot and replay durable log entries without reapplying duplicates. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| L4-09 | Reasoning | Find a minimal regression suite for a router keyed by channel and notification code. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ❌ |
| L4-10 | Reasoning | Trace mutable row and batch ownership, then identify valid snapshot behavior. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| L4-11 | Reasoning | Track aligned allocations and lifetimes shared by references and views. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ |
| L4-12 | Coding | Implement nested commit and rollback without rolling back the read log. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L4-13 | Coding | Maximize the value of nonoverlapping bookings with cleanup time and count optimal selections. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ❌ |
| L4-14 | Coding | Count samples that are strictly narrower and no heavier for each row. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L4-15 | Reasoning | Find optimal adaptive and fixed query strategies for identifying a hidden card. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ | ✅ |
| L4-16 | Reasoning | Compute optimal score differences and replies in a take-from-either-end game. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| L4-17 | Reasoning | Find when the task mix reverses aggregate tool rankings, without making causal claims. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L4-18 | Summary | Summarize the shipment pilot using corrected counts, overlaps, and regional approval scope. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L4-19 | Classification | Classify exhibit evidence by the latest signed round and conflicting votes. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L4-20 | Summary | Summarize signboard status from direct witnesses without double-counting hearsay. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L4-21 | Summary | Select comparable before/after waits and distinguish observed changes from causation. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L4-22 | Classification | Classify incident updates and duplicates while tracking location aliases and case closure. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ✅ |
| L4-23 | Classification | Evaluate print and web permissions separately using author consent and face-masking exceptions. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |

</details>

<details open>
<summary><b>L5 · Hard</b> (38 questions)</summary>

| ID | Area | What it tests | Opus high | Sonnet xhigh | Opus medium | Terra xhigh | Glimmer | Sol medium | Nano | Haiku high | Haiku xhigh | Glimmer muse | Glimmer +DF | Sonnet high | Haiku medium | DeepSeek | Sonnet medium | Terra medium | Terra high | Mistral Flash | Qwen3.8 | Luna xhigh | Luna high | Qwen4 +LoRA | Luna medium | Qwen4 +LoRA +DF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L5-01 | Coding | Partition readings into exactly k length-bounded segments to minimize the worst error. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| L5-02 | Coding | Select effective corrections at a business coordinate and a historical toggle state. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L5-03 | Coding | Optimize dependency-closed log prefixes and report the range of optimal recovery points. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ❌ | ✅ | ✅ |
| L5-04 | Coding | Query connectivity, inconsistency, and color relations under dynamic parity constraints. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| L5-05 | Coding | Optimize string editing with opening costs for insertion and deletion runs. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L5-06 | Reasoning | Find a shortest cycle, a minimum edge removal set, and the specified topological order. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L5-07 | Reasoning | Report notification targets and before/after aggregates from the net batch effect. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ | ✅ |
| L5-08 | Reasoning | Minimize peak memory while observing task dependencies and output lifetimes. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ❌ | ✅ |
| L5-09 | Reasoning | Find the smallest counterexample to a cumulative-minimum merge and trace its effects. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ |
| L5-10 | Coding | Compute the area and exposed boundary of a rectangle union. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| L5-11 | Coding | Classify each edge as present in all, some, or no minimum spanning trees. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ❌ | ✅ | ✅ |
| L5-12 | Coding | Find the kth lexicographic binary string that avoids all forbidden substrings. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ |
| L5-13 | Coding | Handle range relabeling and minimum-cost queries over two-lane transfer sections. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ |
| L5-14 | Reasoning | Assign teams to stages to minimize worst-case regret across weather scenarios. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ | ❌ | ❌ | ✅ |
| L5-15 | Reasoning | Track possible labels through public statements by two people with partial information. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ |
| L5-16 | Reasoning | Find a smallest order-dependent rewriting example and count terminal histories. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| L5-17 | Reasoning | Find the fewest observation corrections consistent with overlapping read/write requests. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ | ✅ | ✅ | ❌ | ❌ | ✅ | ❌ | ✅ |
| L5-18 | Summary | Summarize signed decisions and targeted corrections effective by the deadline. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L5-19 | Classification | Classify exhibits and batches using signed notice withdrawals, inspections, and exceptions. | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ |
| L5-20 | Summary | Correct recorder clock offsets to identify genuinely missing audio intervals. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L5-21 | Summary | Resolve venue, host, and notice status from the authorized source for each show. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L5-22 | Classification | Classify repair requests using ownership, scoped delegation, and existing open tickets. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ |
| L5-23 | Classification | Trace room moves, waitlist changes, and promotions in request order. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ❌ | ✅ | ✅ | ❌ | ✅ | ✅ | ❌ | ❌ |
| L5-24 | Coding | Partition the exhibit into k contiguous rooms to maximize the sum of unique-artist counts. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ❌ | ❌ |
| L5-25 | Coding | Find the minimum fare and count optimal itineraries under a transfer wait limit. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ |
| L5-26 | Coding | Compute rectangle-union area and perimeter with duplicates, contacts, and holes. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ |
| L5-27 | Coding | Count valid two-color assignments under constraints that can be withdrawn. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L5-28 | Coding | Find the kth subarray ranked by sum, start, and end in a signed array. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L5-29 | Reasoning | Find the smallest case where first-fit decreasing uses more bins than optimal packing. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| L5-30 | Reasoning | Optimize worst-case and total cost of a decision tree with per-column test costs. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ | ✅ |
| L5-31 | Reasoning | Optimize cache replacement including dirty evictions and final writeback costs. | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ | ✅ |
| L5-32 | Reasoning | Find the shortest signals containing four observations as subsequences, their count, and lexicographic extremes. | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ | ❌ | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ | ❌ |
| L5-33 | Reasoning | Trace optimal play with limited same-color moves and forced passes. | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ✅ | ❌ | ❌ |
| L5-34 | Coding | Repair a TTL/LRU store to honor refreshed expirations and recency. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L5-35 | Coding | Repair longest nesting-chain length and counts with equal sizes and distinct indices. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L5-36 | Coding | Repair a multi-character delimiter parser across chunk boundaries and escapes. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L5-37 | Coding | Repair bridge detection in a possibly disconnected multigraph. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| L5-38 | Coding | Repair sliding-window lower-median and absolute-deviation totals with duplicates. | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

</details>

## Why answers failed

Causes were confirmed by comparing answers with the key or rerunning the submitted code. Details that would reveal an answer are omitted.

- **Wrong answer:** a value or judgment was wrong, or the submitted code failed a test. Answers wrong in both content and format count here.
- **Format error:** the content matches the key, but JSON syntax, array structure, label wording, or extra explanation broke the required format. It still counts as a failure.
- **No answer:** the output cap ran out or the run was stopped manually.

| Rank | Configuration | Engine | Passed | Wrong answer | Format error | No answer | Total failed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (high) | Anthropic Cloud | 123/123 | 0 | 0 | 0 | **0** |
| 🥈 | Claude Sonnet 5.6 (xhigh) | Anthropic Cloud | 123/123 | 0 | 0 | 0 | **0** |
| 🥉 | Claude Opus 5.6 (medium) | Anthropic Cloud | 122/123 | 1 | 0 | 0 | **1** |
| 4 | GPT-6.1 Terra (xhigh) | OpenAI Cloud | 121/123 | 2 | 0 | 0 | **2** |
| 5 | Muse Glimmer 1.5 | llama.cpp | 121/123 | 2 | 0 | 0 | **2** |
| 6 | GPT-6.2 Sol | OpenAI Cloud | 120/123 | 2 | 1 | 0 | **3** |
| 7 | Mistral 5 Nano | llama.cpp | 120/123 | 1 | 1 | 1 | **3** |
| 8 | Claude Haiku 5.5 (high) | Anthropic Cloud | 119/123 | 1 | 2 | 1 | **4** |
| 9 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | 119/123 | 2 | 1 | 1 | **4** |
| 10 | Muse Glimmer 1.5 + DFlash (muse-inference) | muse-inference | 119/123 | 4 | 0 | 0 | **4** |
| 11 | Muse Glimmer 1.5 + DFlash | llama.cpp | 119/123 | 3 | 0 | 1 | **4** |
| 12 | Claude Sonnet 5.6 (high) | Anthropic Cloud | 118/123 | 2 | 3 | 0 | **5** |
| 13 | Claude Haiku 5.5 (medium) | Anthropic Cloud | 118/123 | 2 | 3 | 0 | **5** |
| 14 | DeepSeek V4.1 Flash 12.14 | llama.cpp | 118/123 | 2 | 1 | 2 | **5** |
| 15 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | 115/123 | 2 | 6 | 0 | **8** |
| 16 | GPT-6.1 Terra (medium) | OpenAI Cloud | 115/123 | 7 | 1 | 0 | **8** |
| 17 | GPT-6.1 Terra (high) | OpenAI Cloud | 114/123 | 7 | 2 | 0 | **9** |
| 18 | Mistral 5 Flash | llama.cpp | 114/123 | 0 | 9 | 0 | **9** |
| 19 | Qwen3.8 Flash Next | llama.cpp | 113/123 | 2 | 1 | 7 | **10** |
| 20 | GPT-6 Luna (xhigh) | OpenAI Cloud | 107/123 | 12 | 4 | 0 | **16** |
| 21 | GPT-6 Luna (high) | OpenAI Cloud | 103/123 | 17 | 3 | 0 | **20** |
| 22 | Qwen4 35B A3B + LoRA | llama.cpp | 103/123 | 11 | 6 | 3 | **20** |
| 23 | GPT-6 Luna (medium) | OpenAI Cloud | 99/123 | 21 | 3 | 0 | **24** |
| 24 | Qwen4 35B A3B + LoRA + DFlash | Splash 1.8.1 | 91/123 | 24 | 6 | 2 | **32** |

<details>
<summary><b>Claude Opus 5.6 (medium)</b> · Anthropic Cloud · 1 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L3-12 | Reasoning | Wrong answer | It queued the job that had just run ahead of one arriving at the same moment, so the later slices and completion order were wrong. |

</details>

<details>
<summary><b>GPT-6.1 Terra (xhigh)</b> · OpenAI Cloud · 2 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-17 | Classification | Wrong answer | The last message, asking whether someone had turned in their own lost item, was classified as other instead of a lookup. |
| L5-19 | Classification | Wrong answer | One item with an approved exception was judged quarantined instead of excepted. |

</details>

<details>
<summary><b>Muse Glimmer 1.5</b> · llama.cpp · 2 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-17 | Classification | Wrong answer | Misclassified the last request to check on one's own lost item as “other” instead of a lookup. |
| L5-32 | Reasoning | Wrong answer | The minimum length and lexicographic extremes matched, but it undercounted distinct shortest signals. |

</details>

<details>
<summary><b>GPT-6.2 Sol</b> · OpenAI Cloud · 3 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L3-23 | Classification | Format error | All judgments were right, but the label and rule ID were written in swapped order. |
| L5-31 | Reasoning | Wrong answer | The minimum cost and first string were right, but the number of optimal eviction strings was undercounted. |
| L5-33 | Reasoning | Wrong answer | Both score differences were right, but the move string with passes was not the lexicographically smallest. |

</details>

<details>
<summary><b>Mistral 5 Nano</b> · llama.cpp · 3 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-17 | Classification | Wrong answer | Misclassified the last request to check on one's own lost item as “other” instead of a lookup. |
| L5-23 | Classification | Format error | Rule IDs and promotions matched, but labels repeated the requests with their numbers instead of using action labels or the accepted bare item identifiers. |
| L5-32 | Reasoning | No answer | Did not finish within the 393,216-token output cap. |

</details>

<details>
<summary><b>Claude Haiku 5.5 (high)</b> · Anthropic Cloud · 4 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L5-22 | Classification | Wrong answer | One request that clearly lacked permission was judged as permission unknown. The other eight rules were right. |
| L5-23 | Classification | Format error | All 12 rules and automatic assignments were right, but the request text was copied into the label field. |
| L5-29 | Reasoning | Format error | All three requested values were right, but the array contained one extra value that was not requested. |
| L5-33 | Reasoning | No answer | Did not finish within the 128,000-token output cap. |

</details>

<details>
<summary><b>Claude Haiku 5.5 (xhigh)</b> · Anthropic Cloud · 4 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L4-22 | Classification | Wrong answer | It did not treat a resolved case as closed, so two later reports on the same item were judged duplicates of the old case instead of belonging to a new one. |
| L5-23 | Classification | Format error | All 12 rules and automatic assignments were right, but the request text was copied into the label field. |
| L5-31 | Reasoning | Wrong answer | It understated the total cost, and the number of optimal solutions and the eviction order were also wrong. |
| L5-33 | Reasoning | No answer | Did not finish within the 128,000-token output cap. |

</details>

<details>
<summary><b>Muse Glimmer 1.5 + DFlash (muse-inference)</b> · muse-inference · 4 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L5-24 | Coding | Wrong answer | Picked wrong split points and returned less than the maximum on some inputs. (5 of 7 tests passed) |
| L5-28 | Coding | Wrong answer | Returned a segment other than the k-th on some inputs and exceeded the runtime limit on a large one. (5 of 8 tests passed) |
| L5-32 | Reasoning | Wrong answer | The minimum length and both lexicographic ends were right, but it undercounted the distinct shortest sources. |
| L5-33 | Reasoning | Wrong answer | The score differences were right, but the play order with passes was wrong. |

</details>

<details>
<summary><b>Muse Glimmer 1.5 + DFlash</b> · llama.cpp · 4 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L5-24 | Coding | Wrong answer | Returned an internal unreachable-state sentinel on a feasible partition and separately exceeded the runtime limit on a scale case. (5 of 7 tests passed) |
| L5-26 | Coding | Wrong answer | Undercounted the perimeter around a hole; both area and perimeter also differed on a scale case. (6 of 8 tests passed) |
| L5-28 | Coding | Wrong answer | The submitted code passed the functional cases but exceeded the judge runtime limit on a large input; rescoring reproduced the timeout. (7 of 8 tests passed) |
| L5-29 | Reasoning | No answer | Did not finish within the 393,216-token output cap. |

</details>

<details>
<summary><b>Claude Sonnet 5.6 (high)</b> · Anthropic Cloud · 5 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-17 | Classification | Wrong answer | The last message, asking whether someone had turned in their own lost item, was classified as other instead of a lookup. |
| L4-04 | Coding | Format error | An explanation before the code broke the submission format. The code alone passes 7/7 cases. |
| L5-19 | Classification | Wrong answer | It answered only the first of ten items, and also wrote the rule ID in place of its label. |
| L5-24 | Coding | Format error | An explanation before the code broke the submission format. The code alone passes 7/7 cases. |
| L5-25 | Coding | Format error | An explanation before the code broke the submission format. The code alone passes 8/8 cases. |

</details>

<details>
<summary><b>Claude Haiku 5.5 (medium)</b> · Anthropic Cloud · 5 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-17 | Classification | Format error | All four rules were right, but the rule ID was also written in place of the label. |
| L2-12 | Reasoning | Format error | All values were right, but each receipt was returned as a keyed object instead of an array. |
| L4-23 | Classification | Wrong answer | For one of six photos it confused the person to check with the one to skip, so both media judgments were wrong. |
| L5-08 | Reasoning | Wrong answer | Both orders and maximum peaks were right, but one intermediate peak was understated. |
| L5-23 | Classification | Format error | All 12 rules and automatic assignments were right, but the request text was copied into the label field. |

</details>

<details>
<summary><b>DeepSeek V4.1 Flash 12.14</b> · llama.cpp · 5 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L4-07 | Reasoning | Wrong answer | For some dates, confused an absent aggregate row with an aggregate row containing null values. The other aggregate column matched. |
| L4-23 | Classification | Format error | The rows lacked a top-level array, so the response was not one valid JSON value. |
| L5-01 | Coding | No answer | Did not finish within the 600,000-token output cap. |
| L5-23 | Classification | No answer | Stopped manually at 286,190 tokens with no final answer. |
| L5-32 | Reasoning | Wrong answer | The minimum length and last string were right, but it missed one possible original, so the count and first string were wrong. |

</details>

<details>
<summary><b>Claude Sonnet 5.6 (medium)</b> · Anthropic Cloud · 8 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-17 | Classification | Format error | All four rules were right, but the rule ID was also written in place of the label. |
| L4-04 | Coding | Format error | An explanation before the code broke the submission format. The code alone passes 7/7 cases. |
| L4-12 | Coding | Format error | An explanation before the code broke the submission format. The code alone passes 7/7 cases. |
| L4-13 | Coding | Format error | An explanation before the code broke the submission format. The code alone passes 8/8 cases. |
| L5-17 | Reasoning | Wrong answer | The minimum corrections, possible readings, and first permutation were right, but the number of valid permutations was one too low. |
| L5-28 | Coding | Format error | An explanation before the code broke the submission format. The code alone passes 8/8 cases. |
| L5-33 | Reasoning | Wrong answer | The game without passes was right, but the score difference and move order with passes were wrong. |
| L5-35 | Coding | Format error | An explanation before the code broke the submission format. The code alone passes 7/7 cases. |

</details>

<details>
<summary><b>GPT-6.1 Terra (medium)</b> · OpenAI Cloud · 8 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L3-12 | Reasoning | Wrong answer | Ran one job longer than its remaining work, so later slices and the completion order were wrong. |
| L3-23 | Classification | Format error | All judgments were right, but it wrote rule IDs and numbers instead of labels and rule IDs. |
| L4-15 | Reasoning | Wrong answer | The minimum depth and first question were right, but the fixed question set was not the smallest. |
| L5-16 | Reasoning | Wrong answer | The smallest counterexample was right, but the history counts were left empty. |
| L5-30 | Reasoning | Wrong answer | Only stated that it could not compute the answer. |
| L5-31 | Reasoning | Wrong answer | Only stated that it could not compute the answer. |
| L5-32 | Reasoning | Wrong answer | Only stated that it could not compute the answer. |
| L5-33 | Reasoning | Wrong answer | Only stated that it could not compute the answer. |

</details>

<details>
<summary><b>GPT-6.1 Terra (high)</b> · OpenAI Cloud · 9 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L3-23 | Classification | Format error | All judgments were right, but the label and rule ID were written in swapped order. |
| L4-02 | Coding | Wrong answer | A call was written without parentheses, causing a syntax error. |
| L5-16 | Reasoning | Wrong answer | The smallest counterexample was right, but the history counts were left empty. |
| L5-17 | Reasoning | Wrong answer | The correction count, records, and first ordering were right, but the number of orderings was wrong. |
| L5-23 | Classification | Format error | All judgments were right, but the request text was written in place of the label. |
| L5-30 | Reasoning | Wrong answer | Only stated that it could not compute the answer. |
| L5-31 | Reasoning | Wrong answer | The number of optimal eviction strings and the first one were right, but the minimum cost was understated. |
| L5-32 | Reasoning | Wrong answer | Only stated that it could not compute the answer. |
| L5-33 | Reasoning | Wrong answer | The no-pass case was right, but the case with passes was left empty. |

</details>

<details>
<summary><b>Mistral 5 Flash</b> · llama.cpp · 9 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-17 | Classification | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |
| L2-16 | Classification | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |
| L2-19 | Classification | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |
| L2-20 | Classification | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |
| L3-20 | Classification | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |
| L3-23 | Classification | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |
| L4-07 | Reasoning | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |
| L4-19 | Classification | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |
| L5-22 | Classification | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |

</details>

<details>
<summary><b>Qwen3.8 Flash Next</b> · llama.cpp · 10 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L2-02 | Coding | No answer | Did not finish within the 261,738-token output cap. |
| L2-03 | Coding | Wrong answer | With zero recorded readings it returned an empty list even when queries existed; each query still needs a result. (6 of 7 tests passed) |
| L2-07 | Coding | No answer | Did not finish within the 261,691-token output cap. |
| L3-16 | Coding | No answer | Did not finish within the 261,778-token output cap. |
| L3-23 | Classification | Format error | All six judgments were right, but the rule ID was also written in place of the label. |
| L5-03 | Coding | No answer | Did not finish within the 261,661-token output cap. |
| L5-11 | Coding | No answer | Did not finish within the 261,755-token output cap. |
| L5-14 | Reasoning | No answer | Did not finish within the 261,749-token output cap. |
| L5-16 | Reasoning | Wrong answer | The minimal counterexample was right, but the final strings and history counts for the long input were wrong. |
| L5-29 | Reasoning | No answer | Did not finish within the 261,823-token output cap. |

</details>

<details>
<summary><b>GPT-6 Luna (xhigh)</b> · OpenAI Cloud · 16 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-11 | Coding | Wrong answer | Counted BAB as well as ABA. (4 of 6 tests passed) |
| L2-10 | Reasoning | Wrong answer | Missed that the first preview row is the same object as the selected row. |
| L2-20 | Classification | Format error | All judgments were right, but an item name was added to each pair. |
| L3-07 | Coding | Wrong answer | Returned the unserved count without subtracting what the root itself processed. (1 of 7 tests passed) |
| L3-13 | Reasoning | Wrong answer | Reported too low a minimum fare for one endpoint and overcounted paths for the other. |
| L3-23 | Classification | Format error | All judgments were right, but the rule ID was also written in place of the label. |
| L4-22 | Classification | Format error | All judgments were right, but an extra closing bracket made the output invalid JSON. |
| L5-08 | Reasoning | Wrong answer | The order and maximum peak were right, but one step's peak was understated. |
| L5-16 | Reasoning | Wrong answer | The smallest counterexample was right, but it listed an unreachable terminal string and wrong history counts. |
| L5-17 | Reasoning | Wrong answer | The correction count and records were right, but the number of orderings and the first one were wrong. |
| L5-19 | Classification | Format error | All judgments were right, but an extra closing bracket made the output invalid JSON. |
| L5-23 | Classification | Wrong answer | Wrote request numbers in place of labels and misjudged two later requests. |
| L5-24 | Coding | Wrong answer | An off-by-one in the range update counted a repeated artist twice, failing on some inputs. (5 of 7 tests passed) |
| L5-29 | Reasoning | Wrong answer | The proposed input was not a counterexample at all. |
| L5-30 | Reasoning | Wrong answer | The worst-case cost and cost sum were right, but the first column and per-column sums were wrong. |
| L5-33 | Reasoning | Wrong answer | Both score differences were right, but the move string with passes was not the lexicographically smallest. |

</details>

<details>
<summary><b>GPT-6 Luna (high)</b> · OpenAI Cloud · 20 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L3-07 | Coding | Wrong answer | Returned the unserved count without subtracting what the root itself processed. (1 of 7 tests passed) |
| L3-13 | Reasoning | Wrong answer | Reported a lower minimum fare than possible for one endpoint with last color B. |
| L3-23 | Classification | Format error | All judgments were right, but the rule ID was also written in place of the label. |
| L4-09 | Reasoning | Wrong answer | The chosen tests were right, but a suppressed row was listed among the emitted rows of one test. |
| L4-13 | Coding | Wrong answer | Binary-searched a list that was not sorted by end time, failing on some inputs. (7 of 8 tests passed) |
| L4-15 | Reasoning | Wrong answer | The fixed question set was right, but the minimum number of adaptive questions was overstated. |
| L4-16 | Reasoning | Wrong answer | The second-move direction was right, but both score differences by first move were wrong. |
| L4-22 | Classification | Wrong answer | Judged one resolution notice for an open case as unrelated. |
| L4-23 | Classification | Format error | All judgments were right, but an extra closing bracket made the output invalid JSON. |
| L5-07 | Reasoning | Wrong answer | Left out one changed group from the notifications. |
| L5-14 | Reasoning | Wrong answer | Overstated the minimum maximum regret by one; scores and the final assignment were also wrong. |
| L5-16 | Reasoning | Wrong answer | The smallest counterexample was right, but non-terminal strings were counted, giving wrong history counts. |
| L5-17 | Reasoning | Wrong answer | Included a read record not achievable with the minimum correction and miscounted the orderings. |
| L5-19 | Classification | Format error | All judgments were right, but an extra closing bracket made the output invalid JSON. |
| L5-24 | Coding | Wrong answer | Passed the other tests but timed out on one long input. (6 of 7 tests passed) |
| L5-29 | Reasoning | Wrong answer | The proposed input was not a counterexample at all, and the JSON shape was also wrong. |
| L5-30 | Reasoning | Wrong answer | The worst-case cost was right, but the cost sum and first column were wrong. |
| L5-31 | Reasoning | Wrong answer | The minimum cost was right, but the number of optimal eviction strings and the first one were wrong. |
| L5-32 | Reasoning | Wrong answer | Overstated the minimum length by one and gave no other values. |
| L5-33 | Reasoning | Wrong answer | The move strings were not the lexicographically smallest, and the score difference without passes was wrong. |

</details>

<details>
<summary><b>Qwen4 35B A3B + LoRA</b> · llama.cpp · 20 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-18 | Classification | Format error | All judgments were right, but it wrote rule IDs and item numbers instead of labels and rule IDs. |
| L2-19 | Classification | Wrong answer | Returned four results for five requests, with none classified as a cancellation. |
| L2-20 | Classification | Wrong answer | Used item names as labels and applied the unopened-food rule to an item with an opened piece. |
| L3-21 | Summary | Format error | All content was right, but the recovery action was returned as an array instead of a single string. |
| L4-09 | Reasoning | Wrong answer | The selected suite, row count, emitted events, and mutant detections all differed. |
| L4-23 | Classification | Format error | All judgments were right, but the answer was an object keyed by photo instead of an array. |
| L5-01 | Coding | No answer | Did not finish within the 393,216-token output cap. |
| L5-03 | Coding | Wrong answer | The reverse traversal used to compute the upper optimal recovery bound followed the wrong edge direction. (5 of 6 tests passed) |
| L5-09 | Reasoning | Wrong answer | The submitted minimum counterexample and both of its summary values were wrong. |
| L5-10 | Coding | Wrong answer | All areas were right, but the perimeter was overstated for overlapping or duplicate rectangles. (3 of 8 tests passed) |
| L5-11 | Coding | Wrong answer | Marked edges required by every optimal design as optional, and also timed out on a large input. (4 of 7 tests passed) |
| L5-13 | Coding | Wrong answer | Returned more than the minimum cost for some queries after partial range flips. (7 of 9 tests passed) |
| L5-14 | Reasoning | Format error | All five values were right, but without the enclosing array the output was not a single JSON value. |
| L5-15 | Reasoning | Wrong answer | Eliminated too many tickets after the second statement. The other three answers were right. |
| L5-16 | Reasoning | Wrong answer | The minimum counterexample was right, but the terminal strings and history counts for the longer input were wrong. |
| L5-19 | Classification | Format error | All ten rules and notice numbers were right, but the rule ID was also written in place of the label. |
| L5-25 | Coding | Format error | Added an explanation before the code, violating the submission format. The code alone passes 8/8 cases. |
| L5-26 | Coding | Wrong answer | Miscalculated both area and perimeter for partly touching rectangles and layouts with holes. (4 of 8 tests passed) |
| L5-29 | Reasoning | No answer | Did not finish within the 393,216-token output cap. |
| L5-30 | Reasoning | No answer | Did not finish within the 393,216-token output cap. |

</details>

<details>
<summary><b>GPT-6 Luna (medium)</b> · OpenAI Cloud · 24 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L2-01 | Coding | Wrong answer | Removed newlines and non-breaking spaces, although only spaces and tabs should be normalized. (4 of 5 tests passed) |
| L2-19 | Classification | Format error | All five rules were right, but the rule ID was also written in place of the label. |
| L3-12 | Reasoning | Wrong answer | All execution slices were right, but two jobs were swapped in the completion order. |
| L3-23 | Classification | Format error | All judgments were right, but it wrote rule IDs and numbers instead of labels and rule IDs. |
| L4-11 | Reasoning | Wrong answer | Allocated a new block at an address overlapping memory still in use. |
| L4-15 | Reasoning | Wrong answer | The fixed question set was right, but the minimum number of adaptive questions was overstated. |
| L4-23 | Classification | Format error | All judgments were right, but an extra closing bracket made the output invalid JSON. |
| L5-01 | Coding | Wrong answer | Correct on the other tests, but timed out on one long input. (6 of 7 tests passed) |
| L5-07 | Reasoning | Wrong answer | Miscalculated the newly added group and missed one group that changed only temporarily. |
| L5-08 | Reasoning | Wrong answer | Both orders and maximum peaks were right, but some intermediate peaks were understated. |
| L5-10 | Coding | Wrong answer | All areas were right, but horizontal edges were left out of the perimeter. (1 of 8 tests passed) |
| L5-12 | Coding | Wrong answer | Did not fall back to overlapping prefixes when a banned-word match broke, so it allowed forbidden strings. (4 of 9 tests passed) |
| L5-14 | Reasoning | Wrong answer | The first four values were right, but the final max-min assignment was wrong. |
| L5-15 | Reasoning | Wrong answer | Did not narrow the candidates after the second statement. The other three answers were right. |
| L5-16 | Reasoning | Wrong answer | The minimum counterexample was right, but the terminal strings and history counts for the longer input were wrong. |
| L5-17 | Reasoning | Wrong answer | The minimum correction count and first order were right, but it missed half of the possible readings and miscounted the orders. |
| L5-22 | Classification | Wrong answer | Rejected one authorized request as unauthorized. The rules for the other eight were right. |
| L5-23 | Classification | Wrong answer | Copied the request text into the label field and also applied the wrong rule to two of twelve requests. |
| L5-24 | Coding | Wrong answer | Undercounted even on the public example, and also timed out on a large input. (0 of 7 tests passed) |
| L5-29 | Reasoning | Wrong answer | Found no counterexample and returned an empty array. |
| L5-30 | Reasoning | Wrong answer | The optimal cost, first test column, and per-column costs were all wrong. |
| L5-31 | Reasoning | Wrong answer | The total cost, number of optimal solutions, and eviction order were all wrong. |
| L5-32 | Reasoning | Wrong answer | Overestimated the minimum length, so the count and both boundary strings were also wrong. |
| L5-33 | Reasoning | Wrong answer | The score differences and move sequences were wrong for both games. |

</details>

<details>
<summary><b>Qwen4 35B A3B + LoRA + DFlash</b> · Splash 1.8.1 · 32 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-12 | Reasoning | No answer | Did not finish within the 393,216-token output cap. |
| L1-16 | Summary | Wrong answer | The task and location were right, but the item name contained a corrupted character and was incomplete. |
| L1-17 | Classification | Format error | All classifications were right, but each pair was emitted as one string instead of an array of two strings. |
| L1-18 | Classification | Wrong answer | Classified one reply that declined the invitation as attending. |
| L2-03 | Coding | Wrong answer | With zero recorded readings it returned an empty list even when queries existed; each query still needs a result. (6 of 7 tests passed) |
| L2-14 | Reasoning | Format error | Both probabilities were right, but the four numbers were flattened into one array instead of one array per fraction. |
| L2-18 | Summary | Wrong answer | Listed an item that had actually been received as missing. |
| L2-19 | Classification | Wrong answer | Returned four results for five requests, with none classified as a cancellation. |
| L3-14 | Reasoning | Wrong answer | Physical reads and final cache contents matched, but the per-request hit flags did not. |
| L3-17 | Reasoning | Wrong answer | Missed one possible outcome and miscounted the interleavings for another. |
| L3-21 | Summary | Format error | All content was right, but the recovery action was returned as an array instead of a single string. |
| L3-23 | Classification | Wrong answer | Swapped the label and rule ID order, and judged one undetermined claim as supported. |
| L4-01 | Coding | Wrong answer | The branching-ledger submission went outside a list's valid range and raised `IndexError` on the public example. (5 of 6 tests passed) |
| L4-02 | Coding | Wrong answer | After a partial return, a later refund still included the price of items that had already been returned. (4 of 6 tests passed) |
| L4-08 | Reasoning | Wrong answer | The snapshot and duplicate-skip record matched, but the replay log and final balances differed. |
| L4-09 | Reasoning | Wrong answer | The selected suite, emitted events, and mutant detections differed even though the row count matched. |
| L4-10 | Reasoning | Wrong answer | Required snapshots and valid copy combinations matched, but it mis-traced the observed state of shared objects. |
| L4-13 | Coding | Wrong answer | Counted the rows in one optimal selection instead of the number of optimal selections. The maximum sums were right. (1 of 8 tests passed) |
| L4-23 | Classification | Wrong answer | It output two separate arrays grouped by medium instead of one array by photo, and one print judgment was also wrong. |
| L5-01 | Coding | No answer | Did not finish within the 393,216-token output cap. |
| L5-04 | Coding | Wrong answer | After constraint deletions it retained connections and conflicts that no longer existed. (4 of 7 tests passed) |
| L5-09 | Reasoning | Wrong answer | The downstream aggregates matched, but it chose the wrong pair of pieces for the minimum counterexample. |
| L5-10 | Coding | Format error | Added an explanation before the code, violating the submission format. The code alone passes 8/8 cases. |
| L5-16 | Reasoning | Wrong answer | The minimum counterexample was right, but the terminal strings and history counts for the longer input were wrong. |
| L5-19 | Classification | Wrong answer | Used item IDs in place of labels and treated some cancelled notices as active. |
| L5-23 | Classification | Format error | All 12 rule IDs and automatic assignments were right, but the request text was copied into the label field. |
| L5-24 | Coding | Wrong answer | Added an explanation before the code, violating the submission format. The code alone still passes only 6/7 cases because it overcounts repeated cuts. |
| L5-25 | Coding | Format error | Added an explanation before the code, violating the submission format. The code alone passes 8/8 cases. |
| L5-26 | Coding | Wrong answer | All areas were right, but the perimeter was overstated for partially overlapping or duplicate rectangles. (5 of 8 tests passed) |
| L5-29 | Reasoning | Wrong answer | Found a valid counterexample, but not the lexicographically smallest one. |
| L5-32 | Reasoning | Wrong answer | The minimum length and both boundary strings were right, but the number of possible originals was wrong. |
| L5-33 | Reasoning | Wrong answer | Both score differences were right, but the move sequence for the game with same-color permits was wrong. |

</details>

In classification questions, an answer that used only the bare item names (such as 가, ①, a, or 1) in order as labels passes when the rules and all other values are right, because “label” could be read either way. The same rule applies to every configuration. In summary question L1-16, the source text uses both a full and a short name for the same item, so either name is accepted.
