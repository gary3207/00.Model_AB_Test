[한국어](README.md) · English

# Korean coding and reasoning benchmark for local AI models

How many of 123 Korean-language questions can open-weight models solve on a single Mac Studio? Each combination of model, engine, LoRA, and DFlash is measured separately. Six cloud models, Claude Opus 5.6, Claude Sonnet 5.6, Claude Haiku 5.5, GPT-6 Luna, GPT-6.1 Terra, and GPT-6.2 Sol, took the same questions for comparison.

## Results

**First place: Claude Opus 5.6 (high), passing 123 of 123 questions.** Claude Sonnet 5.6 (xhigh) has the same score but took longer, so it is second. Among open-weight models run on this Mac, Muse Glimmer 1.5 (121) is first and Mistral 5 Nano (120) is second.

| Rank | Model | Effort | Engine | LoRA | DFlash | Passed / attempted | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Claude Opus 5.6** | high | Anthropic Cloud | — | — | **123** / 123 | 15 min | 67.7 ‡ | — |
| 🥈 | **Claude Sonnet 5.6** | xhigh | Anthropic Cloud | — | — | **123** / 123 | 21 min | 136.2 ‡ | — |
| 🥉 | **Claude Opus 5.6** | medium | Anthropic Cloud | — | — | **122** / 123 | 13 min | 63.7 ‡ | — |
| 4 | **GPT-6.1 Terra** | xhigh | OpenAI Cloud | — | — | **121** / 123 | 24 min | 30.7 ‡ | — |
| 5 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | — | **121** / 123 | 5 h 29 min | 46.1 | 39.2 GiB (7.7%) |
| 6 | **GPT-6.2 Sol** | medium | OpenAI Cloud | — | — | **120** / 123 | 15 min | 26.2 ‡ | — |
| 7 | **Mistral 5 Nano**<br>MXFP4 | max | llama.cpp | — | — | **120** / 123 | 8 h 58 min | 78.6 | 67.8 GiB (13.2%) |
| 8 | **Claude Haiku 5.5** | high | Anthropic Cloud | — | — | **119** / 123 | 42 min | 179.7 ‡ | — |
| 9 | **Claude Haiku 5.5** | xhigh | Anthropic Cloud | — | — | **119** / 123 | 59 min | 194.2 ‡ | — |
| 10 | **Muse Glimmer 1.5**<br>INT4 · KV 4bit | xhigh | muse-inference | — | ✅ | **119** / 123 | 2 h 43 min | 108.3 ‡ | 19.4 GiB (3.8%) |
| 11 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | ✅ | **119** / 123 | 5 h 1 min | 79.9 | 40.9 GiB (8.0%) |
| 12 | **Claude Sonnet 5.6** | high | Anthropic Cloud | — | — | **118** / 123 | 14 min | 116.6 ‡ | — |
| 13 | **Claude Haiku 5.5** | medium | Anthropic Cloud | — | — | **118** / 123 | 34 min | 198.4 ‡ | — |
| 14 | **DeepSeek V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | — | **118** / 123 | 7 h 58 min | 44.4 | 271.3 GiB (53.0%) |
| 15 | **Claude Sonnet 5.6** | medium | Anthropic Cloud | — | — | **115** / 123 | 11 min | 103.5 ‡ | — |
| 16 | **GPT-6.1 Terra** | medium | OpenAI Cloud | — | — | **115** / 123 | 13 min | 28.5 ‡ | — |
| 17 | **GPT-6.1 Terra** | high | OpenAI Cloud | — | — | **114** / 123 | 16 min | 31.5 ‡ | — |
| 18 | **Mistral 5 Flash**<br>MXFP4 | max | llama.cpp | — | — | **114** / 123 | 11 h 36 min | 31.3 | 238.4 GiB (46.6%) |
| 19 | **Qwen3.8 Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | — | **113** / 123 | 18 h 32 min | 58.4 | 162.7 GiB (31.8%) |
| 20 | **GPT-6 Luna** | xhigh | OpenAI Cloud | — | — | **107** / 123 | 1 h 4 min | 39.8 ‡ | — |
| 21 | **GPT-6 Luna** | high | OpenAI Cloud | — | — | **103** / 123 | 33 min | 38.1 ‡ | — |
| 22 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | llama.cpp | ✅ | — | **103** / 123 | 8 h 54 min | 95.1 | 51.3 GiB (10.0%) |
| 23 | **GPT-6 Luna** | medium | OpenAI Cloud | — | — | **99** / 123 | 25 min | 37.9 ‡ | — |
| 24 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | Splash 1.8.1 | ✅ | ✅ | **91** / 123 | 1 h 16 min | 361.8 | 15.8 GiB (3.1%) |

Sorted by questions passed; ties go to the shorter total time, then the higher tok/s. Memory is the server process RSS and its share of 512 GiB. Total time sums the response times of attempted questions, excluding model loading and DeepSeek's manually stopped L5-23. Effort is the reasoning setting sent to the model; names and meanings differ by model, so they are not directly comparable. ‡ Output tokens divided by total response time: it includes queueing and network time for cloud models and prompt processing for muse-inference, so it is not directly comparable with the decode speed of the other local configurations.

### Ranking with format errors accepted

For reference: answers whose content matches the key but whose format was wrong count as passed here. The table above is the official ranking.

| Rank | Model | Effort | Engine | LoRA | DFlash | Passed / attempted | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Claude Opus 5.6** | high | Anthropic Cloud | — | — | **123** / 123 | 15 min | 67.7 ‡ | — |
| 🥈 | **Claude Sonnet 5.6** | xhigh | Anthropic Cloud | — | — | **123** / 123 | 21 min | 136.2 ‡ | — |
| 🥉 | **Mistral 5 Flash**<br>MXFP4 | max | llama.cpp | — | — | **123** / 123 | 11 h 36 min | 31.3 | 238.4 GiB (46.6%) |
| 4 | **Claude Opus 5.6** | medium | Anthropic Cloud | — | — | **122** / 123 | 13 min | 63.7 ‡ | — |
| 5 | **Claude Sonnet 5.6** | medium | Anthropic Cloud | — | — | **121** / 123 | 11 min | 103.5 ‡ | — |
| 6 | **Claude Sonnet 5.6** | high | Anthropic Cloud | — | — | **121** / 123 | 14 min | 116.6 ‡ | — |
| 7 | **GPT-6.2 Sol** | medium | OpenAI Cloud | — | — | **121** / 123 | 15 min | 26.2 ‡ | — |
| 8 | **GPT-6.1 Terra** | xhigh | OpenAI Cloud | — | — | **121** / 123 | 24 min | 30.7 ‡ | — |
| 9 | **Claude Haiku 5.5** | medium | Anthropic Cloud | — | — | **121** / 123 | 34 min | 198.4 ‡ | — |
| 10 | **Claude Haiku 5.5** | high | Anthropic Cloud | — | — | **121** / 123 | 42 min | 179.7 ‡ | — |
| 11 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | — | **121** / 123 | 5 h 29 min | 46.1 | 39.2 GiB (7.7%) |
| 12 | **Mistral 5 Nano**<br>MXFP4 | max | llama.cpp | — | — | **121** / 123 | 8 h 58 min | 78.6 | 67.8 GiB (13.2%) |
| 13 | **Claude Haiku 5.5** | xhigh | Anthropic Cloud | — | — | **120** / 123 | 59 min | 194.2 ‡ | — |
| 14 | **Muse Glimmer 1.5**<br>INT4 · KV 4bit | xhigh | muse-inference | — | ✅ | **119** / 123 | 2 h 43 min | 108.3 ‡ | 19.4 GiB (3.8%) |
| 15 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | ✅ | **119** / 123 | 5 h 1 min | 79.9 | 40.9 GiB (8.0%) |
| 16 | **DeepSeek V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | — | **119** / 123 | 7 h 58 min | 44.4 | 271.3 GiB (53.0%) |
| 17 | **GPT-6.1 Terra** | medium | OpenAI Cloud | — | — | **116** / 123 | 13 min | 28.5 ‡ | — |
| 18 | **GPT-6.1 Terra** | high | OpenAI Cloud | — | — | **116** / 123 | 16 min | 31.5 ‡ | — |
| 19 | **Qwen3.8 Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | — | **114** / 123 | 18 h 32 min | 58.4 | 162.7 GiB (31.8%) |
| 20 | **GPT-6 Luna** | xhigh | OpenAI Cloud | — | — | **111** / 123 | 1 h 4 min | 39.8 ‡ | — |
| 21 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | llama.cpp | ✅ | — | **109** / 123 | 8 h 54 min | 95.1 | 51.3 GiB (10.0%) |
| 22 | **GPT-6 Luna** | high | OpenAI Cloud | — | — | **106** / 123 | 33 min | 38.1 ‡ | — |
| 23 | **GPT-6 Luna** | medium | OpenAI Cloud | — | — | **102** / 123 | 25 min | 37.9 ‡ | — |
| 24 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | Splash 1.8.1 | ✅ | ✅ | **97** / 123 | 1 h 16 min | 361.8 | 15.8 GiB (3.1%) |

### Open-weight ranking

Cloud models removed; only configurations run on this Mac, re-ranked.

| Rank | Model | Effort | Engine | LoRA | DFlash | Passed / attempted | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | — | **121** / 123 | 5 h 29 min | 46.1 | 39.2 GiB (7.7%) |
| 🥈 | **Mistral 5 Nano**<br>MXFP4 | max | llama.cpp | — | — | **120** / 123 | 8 h 58 min | 78.6 | 67.8 GiB (13.2%) |
| 🥉 | **Muse Glimmer 1.5**<br>INT4 · KV 4bit | xhigh | muse-inference | — | ✅ | **119** / 123 | 2 h 43 min | 108.3 ‡ | 19.4 GiB (3.8%) |
| 4 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | ✅ | **119** / 123 | 5 h 1 min | 79.9 | 40.9 GiB (8.0%) |
| 5 | **DeepSeek V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | — | **118** / 123 | 7 h 58 min | 44.4 | 271.3 GiB (53.0%) |
| 6 | **Mistral 5 Flash**<br>MXFP4 | max | llama.cpp | — | — | **114** / 123 | 11 h 36 min | 31.3 | 238.4 GiB (46.6%) |
| 7 | **Qwen3.8 Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | — | **113** / 123 | 18 h 32 min | 58.4 | 162.7 GiB (31.8%) |
| 8 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | llama.cpp | ✅ | — | **103** / 123 | 8 h 54 min | 95.1 | 51.3 GiB (10.0%) |
| 9 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | Splash 1.8.1 | ✅ | ✅ | **91** / 123 | 1 h 16 min | 361.8 | 15.8 GiB (3.1%) |

#### Open-weight ranking with format errors accepted

| Rank | Model | Effort | Engine | LoRA | DFlash | Passed / attempted | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Mistral 5 Flash**<br>MXFP4 | max | llama.cpp | — | — | **123** / 123 | 11 h 36 min | 31.3 | 238.4 GiB (46.6%) |
| 🥈 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | — | **121** / 123 | 5 h 29 min | 46.1 | 39.2 GiB (7.7%) |
| 🥉 | **Mistral 5 Nano**<br>MXFP4 | max | llama.cpp | — | — | **121** / 123 | 8 h 58 min | 78.6 | 67.8 GiB (13.2%) |
| 4 | **Muse Glimmer 1.5**<br>INT4 · KV 4bit | xhigh | muse-inference | — | ✅ | **119** / 123 | 2 h 43 min | 108.3 ‡ | 19.4 GiB (3.8%) |
| 5 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | ✅ | **119** / 123 | 5 h 1 min | 79.9 | 40.9 GiB (8.0%) |
| 6 | **DeepSeek V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | — | **119** / 123 | 7 h 58 min | 44.4 | 271.3 GiB (53.0%) |
| 7 | **Qwen3.8 Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | — | **114** / 123 | 18 h 32 min | 58.4 | 162.7 GiB (31.8%) |
| 8 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | llama.cpp | ✅ | — | **109** / 123 | 8 h 54 min | 95.1 | 51.3 GiB (10.0%) |
| 9 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | Splash 1.8.1 | ✅ | ✅ | **97** / 123 | 1 h 16 min | 361.8 | 15.8 GiB (3.1%) |

### Wrong answers and format errors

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

### Scores by area

Every configuration attempted all 123 questions.

| Rank | Configuration | Effort | Coding | Reasoning | Summary | Classification | Overall | Total time | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (high) | high | 53/53 | 40/40 | 15/15 | 15/15 | **123/123** | 15 min | 67.7 ‡ |
| 🥈 | Claude Sonnet 5.6 (xhigh) | xhigh | 53/53 | 40/40 | 15/15 | 15/15 | **123/123** | 21 min | 136.2 ‡ |
| 🥉 | Claude Opus 5.6 (medium) | medium | 53/53 | 39/40 | 15/15 | 15/15 | **122/123** | 13 min | 63.7 ‡ |
| 4 | GPT-6.1 Terra (xhigh) | xhigh | 53/53 | 40/40 | 15/15 | 13/15 | **121/123** | 24 min | 30.7 ‡ |
| 5 | Muse Glimmer 1.5 | xhigh | 53/53 | 39/40 | 15/15 | 14/15 | **121/123** | 5 h 29 min | 46.1 |
| 6 | GPT-6.2 Sol | medium | 53/53 | 38/40 | 15/15 | 14/15 | **120/123** | 15 min | 26.2 ‡ |
| 7 | Mistral 5 Nano | max | 53/53 | 39/40 | 15/15 | 13/15 | **120/123** | 8 h 58 min | 78.6 |
| 8 | Claude Haiku 5.5 (high) | high | 53/53 | 38/40 | 15/15 | 13/15 | **119/123** | 42 min | 179.7 ‡ |
| 9 | Claude Haiku 5.5 (xhigh) | xhigh | 53/53 | 38/40 | 15/15 | 13/15 | **119/123** | 59 min | 194.2 ‡ |
| 10 | Muse Glimmer 1.5 + DFlash (muse-inference) | xhigh | 51/53 | 38/40 | 15/15 | 15/15 | **119/123** | 2 h 43 min | 108.3 ‡ |
| 11 | Muse Glimmer 1.5 + DFlash | xhigh | 50/53 | 39/40 | 15/15 | 15/15 | **119/123** | 5 h 1 min | 79.9 |
| 12 | Claude Sonnet 5.6 (high) | high | 50/53 | 40/40 | 15/15 | 13/15 | **118/123** | 14 min | 116.6 ‡ |
| 13 | Claude Haiku 5.5 (medium) | medium | 53/53 | 38/40 | 15/15 | 12/15 | **118/123** | 34 min | 198.4 ‡ |
| 14 | DeepSeek V4.1 Flash 12.14 | max | 52/53 | 38/40 | 15/15 | 13/15 | **118/123** | 7 h 58 min | 44.4 |
| 15 | Claude Sonnet 5.6 (medium) | medium | 48/53 | 38/40 | 15/15 | 14/15 | **115/123** | 11 min | 103.5 ‡ |
| 16 | GPT-6.1 Terra (medium) | medium | 53/53 | 33/40 | 15/15 | 14/15 | **115/123** | 13 min | 28.5 ‡ |
| 17 | GPT-6.1 Terra (high) | high | 52/53 | 34/40 | 15/15 | 13/15 | **114/123** | 16 min | 31.5 ‡ |
| 18 | Mistral 5 Flash | max | 53/53 | 39/40 | 15/15 | 7/15 | **114/123** | 11 h 36 min | 31.3 |
| 19 | Qwen3.8 Flash Next | xhigh | 47/53 | 37/40 | 15/15 | 14/15 | **113/123** | 18 h 32 min | 58.4 |
| 20 | GPT-6 Luna (xhigh) | xhigh | 50/53 | 32/40 | 15/15 | 10/15 | **107/123** | 1 h 4 min | 39.8 ‡ |
| 21 | GPT-6 Luna (high) | high | 50/53 | 27/40 | 15/15 | 11/15 | **103/123** | 33 min | 38.1 ‡ |
| 22 | Qwen4 35B A3B + LoRA | xhigh | 46/53 | 33/40 | 14/15 | 10/15 | **103/123** | 8 h 54 min | 95.1 |
| 23 | GPT-6 Luna (medium) | medium | 48/53 | 26/40 | 15/15 | 10/15 | **99/123** | 25 min | 37.9 ‡ |
| 24 | Qwen4 35B A3B + LoRA + DFlash | xhigh | 43/53 | 28/40 | 12/15 | 8/15 | **91/123** | 1 h 16 min | 361.8 |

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
- **Cloud models:** Claude Opus 5.6, Sonnet 5.6, and Haiku 5.5 were called through an Anthropic subscription and GPT-6 Luna, GPT-6.1 Terra, and GPT-6.2 Sol through an OpenAI subscription, with no temperature or seed set. The one-line default system prompt that subscription calls require was included. The benchmark requests contained no answers or grading tests.
- **Merging:** configurations tested in several batches are combined without counting any question twice
- **Caveat:** with a single attempt, a gap of one or two questions may be chance. Output caps and context lengths also differ between configurations

The question text, answers, grading tests, and model responses are not published. Questions that leak into training data would make later comparisons unreliable.

Last updated: 2026-12-25
