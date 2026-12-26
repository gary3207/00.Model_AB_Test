[한국어](overall.md) · English

# Overall rankings (cloud included)

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · **Overall rankings (cloud included)** · [Difficulty, speed and memory](performance.en.md) · [Results by question](questions.en.md) · [Why answers failed](failures.en.md) · [Benchmark and method](method.en.md)

Every configuration, including the cloud models measured for comparison.

Ranked by **fully correct answers → correct answers in the wrong format → shorter time → higher tok/s**. `(+9)` means nine more answers had the right content but the wrong format; they do not count as passed. Area ranks use the counts and time for that area.

[Overall ranking](#overall-ranking) · [Scores by model](#scores-by-model) · [Coding ranking](#coding-ranking) · [Reasoning ranking](#reasoning-ranking) · [Summary ranking](#summary-ranking) · [Classification ranking](#classification-ranking)

## Overall ranking

| Rank | Model | Effort | Engine | Add-ons | Passed<br>/ 123 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Claude**<br>**Opus 5.6** | high | Anthropic<br>Cloud | — | **123** | 15 min | 67.7 ‡ | — |
| 🥈 | **GPT‑6.2**<br>**Sol** | high | OpenAI<br>Cloud | — | **123** | 20 min | 25.4 ‡ | — |
| 🥉 | **Claude**<br>**Sonnet 5.6** | xhigh | Anthropic<br>Cloud | — | **123** | 21 min | 136.2 ‡ | — |
| 4 | **GPT‑6.3**<br>**Astra** | high | OpenAI<br>Cloud | — | **123** | 26 min | 17.3 ‡ | — |
| 5 | **Claude**<br>**Opus 5.6** | medium | Anthropic<br>Cloud | — | **122** | 13 min | 63.7 ‡ | — |
| 6 | **GPT‑6.3**<br>**Astra** | medium | OpenAI<br>Cloud | — | **121** | 18 min | 15.9 ‡ | — |
| 7 | **GPT‑6.1**<br>**Terra** | xhigh | OpenAI<br>Cloud | — | **121** | 24 min | 30.7 ‡ | — |
| 8 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | **121** | 5 h<br>29 min | 46.1 | 39.2 GiB<br>(7.7%) |
| 9 | **GPT‑6.2**<br>**Sol** | medium | OpenAI<br>Cloud | — | **120** (+1) | 15 min | 26.2 ‡ | — |
| 10 | **Mistral**<br>**5 Nano**<br>MXFP4 | max | llama.cpp | — | **120** (+1) | 8 h<br>58 min | 78.6 | 67.8 GiB<br>(13.2%) |
| 11 | **Claude**<br>**Haiku 5.5** | high | Anthropic<br>Cloud | — | **119** (+2) | 42 min | 179.7 ‡ | — |
| 12 | **Claude**<br>**Haiku 5.5** | xhigh | Anthropic<br>Cloud | — | **119** (+1) | 59 min | 194.2 ‡ | — |
| 13 | **Muse**<br>**Glimmer 1.5**<br>INT4 · KV 4bit | xhigh | muse‑<br>inference | DFlash | **119** | 2 h<br>43 min | 108.3 ‡ | 19.4 GiB<br>(3.8%) |
| 14 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | DFlash | **119** | 5 h<br>1 min | 79.9 | 40.9 GiB<br>(8.0%) |
| 15 | **Claude**<br>**Sonnet 5.6** | high | Anthropic<br>Cloud | — | **118** (+3) | 14 min | 116.6 ‡ | — |
| 16 | **Claude**<br>**Haiku 5.5** | medium | Anthropic<br>Cloud | — | **118** (+3) | 34 min | 198.4 ‡ | — |
| 17 | **DeepSeek**<br>**V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | **118** (+1) | 7 h<br>58 min | 44.4 | 271.3 GiB<br>(53.0%) |
| 18 | **Claude**<br>**Sonnet 5.6** | medium | Anthropic<br>Cloud | — | **115** (+6) | 11 min | 103.5 ‡ | — |
| 19 | **GPT‑6.1**<br>**Terra** | medium | OpenAI<br>Cloud | — | **115** (+1) | 13 min | 28.5 ‡ | — |
| 20 | **Mistral**<br>**5 Flash**<br>MXFP4 | max | llama.cpp | — | **114** (+9) | 11 h<br>36 min | 31.3 | 238.4 GiB<br>(46.6%) |
| 21 | **GPT‑6.1**<br>**Terra** | high | OpenAI<br>Cloud | — | **114** (+2) | 16 min | 31.5 ‡ | — |
| 22 | **Qwen3.8**<br>**Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | **113** (+1) | 18 h<br>32 min | 58.4 | 162.7 GiB<br>(31.8%) |
| 23 | **GPT‑6**<br>**Luna** | xhigh | OpenAI<br>Cloud | — | **107** (+4) | 1 h<br>4 min | 39.8 ‡ | — |
| 24 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | llama.cpp | LoRA | **103** (+6) | 8 h<br>54 min | 95.1 | 51.3 GiB<br>(10.0%) |
| 25 | **GPT‑6**<br>**Luna** | high | OpenAI<br>Cloud | — | **103** (+3) | 33 min | 38.1 ‡ | — |
| 26 | **GPT‑6**<br>**Luna** | medium | OpenAI<br>Cloud | — | **99** (+3) | 25 min | 37.9 ‡ | — |
| 27 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | Splash<br>1.8.1 | LoRA<br>DFlash | **91** (+6) | 1 h<br>16 min | 361.8 | 15.8 GiB<br>(3.1%) |

Memory is the server process RSS and its share of 512 GiB. Total time sums the response times of attempted questions, excluding model loading and DeepSeek's manually stopped L5-23. Effort is the reasoning setting sent to the model; names and meanings differ by model, so they are not directly comparable. ‡ Output tokens divided by total response time: it includes queueing and network time for cloud models and prompt processing for muse-inference, so it is not directly comparable with the decode speed of the other local configurations.

## Scores by model

The number under each heading is the question count.

| Rank | Configuration | Effort | Coding<br>53 | Reasoning<br>40 | Summary<br>15 | Classification<br>15 | Overall<br>123 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 | high | 53 | 40 | 15 | 15 | **123** | 67.7 ‡ |
| 🥈 | GPT‑6.2 Sol | high | 53 | 40 | 15 | 15 | **123** | 25.4 ‡ |
| 🥉 | Claude Sonnet 5.6 | xhigh | 53 | 40 | 15 | 15 | **123** | 136.2 ‡ |
| 4 | GPT‑6.3 Astra | high | 53 | 40 | 15 | 15 | **123** | 17.3 ‡ |
| 5 | Claude Opus 5.6 | medium | 53 | 39 | 15 | 15 | **122** | 63.7 ‡ |
| 6 | GPT‑6.3 Astra | medium | 53 | 38 | 15 | 15 | **121** | 15.9 ‡ |
| 7 | GPT‑6.1 Terra | xhigh | 53 | 40 | 15 | 13 | **121** | 30.7 ‡ |
| 8 | Muse Glimmer 1.5 | xhigh | 53 | 39 | 15 | 14 | **121** | 46.1 |
| 9 | GPT‑6.2 Sol | medium | 53 | 38 | 15 | 14 (+1) | **120** (+1) | 26.2 ‡ |
| 10 | Mistral 5 Nano | max | 53 | 39 | 15 | 13 (+1) | **120** (+1) | 78.6 |
| 11 | Claude Haiku 5.5 | high | 53 | 38 (+1) | 15 | 13 (+1) | **119** (+2) | 179.7 ‡ |
| 12 | Claude Haiku 5.5 | xhigh | 53 | 38 | 15 | 13 (+1) | **119** (+1) | 194.2 ‡ |
| 13 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | xhigh | 51 | 38 | 15 | 15 | **119** | 108.3 ‡ |
| 14 | Muse Glimmer 1.5<br>+ DFlash | xhigh | 50 | 39 | 15 | 15 | **119** | 79.9 |
| 15 | Claude Sonnet 5.6 | high | 50 (+3) | 40 | 15 | 13 | **118** (+3) | 116.6 ‡ |
| 16 | Claude Haiku 5.5 | medium | 53 | 38 (+1) | 15 | 12 (+2) | **118** (+3) | 198.4 ‡ |
| 17 | DeepSeek V4.1 Flash 12.14 | max | 52 | 38 | 15 | 13 (+1) | **118** (+1) | 44.4 |
| 18 | Claude Sonnet 5.6 | medium | 48 (+5) | 38 | 15 | 14 (+1) | **115** (+6) | 103.5 ‡ |
| 19 | GPT‑6.1 Terra | medium | 53 | 33 | 15 | 14 (+1) | **115** (+1) | 28.5 ‡ |
| 20 | Mistral 5 Flash | max | 53 | 39 (+1) | 15 | 7 (+8) | **114** (+9) | 31.3 |
| 21 | GPT‑6.1 Terra | high | 52 | 34 | 15 | 13 (+2) | **114** (+2) | 31.5 ‡ |
| 22 | Qwen3.8 Flash Next | xhigh | 47 | 37 | 15 | 14 (+1) | **113** (+1) | 58.4 |
| 23 | GPT‑6 Luna | xhigh | 50 | 32 | 15 | 10 (+4) | **107** (+4) | 39.8 ‡ |
| 24 | Qwen4 35B A3B<br>+ LoRA | xhigh | 46 (+1) | 33 (+1) | 14 (+1) | 10 (+3) | **103** (+6) | 95.1 |
| 25 | GPT‑6 Luna | high | 50 | 27 | 15 | 11 (+3) | **103** (+3) | 38.1 ‡ |
| 26 | GPT‑6 Luna | medium | 48 | 26 | 15 | 10 (+3) | **99** (+3) | 37.9 ‡ |
| 27 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | xhigh | 43 (+2) | 28 (+1) | 12 (+1) | 8 (+2) | **91** (+6) | 361.8 |

## Coding ranking

| Rank | Configuration | Engine | Passed / 53 | Time | tok/s |
| --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (medium) | Anthropic Cloud | **53** | 6 min | 82.6 ‡ |
| 🥈 | GPT‑6.1 Terra (medium) | OpenAI Cloud | **53** | 6 min | 45.2 ‡ |
| 🥉 | GPT‑6.2 Sol (medium) | OpenAI Cloud | **53** | 7 min | 38.4 ‡ |
| 4 | Claude Opus 5.6 (high) | Anthropic Cloud | **53** | 7 min | 90.3 ‡ |
| 5 | GPT‑6.3 Astra (medium) | OpenAI Cloud | **53** | 8 min | 30.7 ‡ |
| 6 | Claude Haiku 5.5 (medium) | Anthropic Cloud | **53** | 9 min | 209.3 ‡ |
| 7 | Claude Sonnet 5.6 (xhigh) | Anthropic Cloud | **53** | 9 min | 149.0 ‡ |
| 8 | GPT‑6.2 Sol (high) | OpenAI Cloud | **53** | 10 min | 39.2 ‡ |
| 9 | GPT‑6.1 Terra (xhigh) | OpenAI Cloud | **53** | 10 min | 46.5 ‡ |
| 10 | Claude Haiku 5.5 (high) | Anthropic Cloud | **53** | 11 min | 201.4 ‡ |
| 11 | GPT‑6.3 Astra (high) | OpenAI Cloud | **53** | 14 min | 29.6 ‡ |
| 12 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | **53** | 22 min | 215.1 ‡ |
| 13 | Muse Glimmer 1.5 | llama.cpp | **53** | 2 h 45 min | 46.0 |
| 14 | Mistral 5 Nano | llama.cpp | **53** | 4 h 59 min | 77.5 |
| 15 | Mistral 5 Flash | llama.cpp | **53** | 6 h 45 min | 31.0 |
| 16 | GPT‑6.1 Terra (high) | OpenAI Cloud | **52** | 7 min | 45.5 ‡ |
| 17 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **52** | 6 h 16 min | 44.4 |
| 18 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **51** | 1 h 29 min | 92.7 ‡ |
| 19 | Claude Sonnet 5.6 (high) | Anthropic Cloud | **50** (+3) | 5 min | 129.5 ‡ |
| 20 | GPT‑6 Luna (high) | OpenAI Cloud | **50** | 13 min | 48.6 ‡ |
| 21 | GPT‑6 Luna (xhigh) | OpenAI Cloud | **50** | 23 min | 49.4 ‡ |
| 22 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **50** | 1 h 37 min | 75.5 |
| 23 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | **48** (+5) | 4 min | 123.1 ‡ |
| 24 | GPT‑6 Luna (medium) | OpenAI Cloud | **48** | 11 min | 49.3 ‡ |
| 25 | Qwen3.8 Flash Next | llama.cpp | **47** | 13 h 23 min | 57.8 |
| 26 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **46** (+1) | 4 h 13 min | 95.0 |
| 27 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **43** (+2) | 36 min | 375.1 |

## Reasoning ranking

| Rank | Configuration | Engine | Passed / 40 | Time | tok/s |
| --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (high) | Anthropic Cloud | **40** | 6 min | 77.6 ‡ |
| 🥈 | Claude Sonnet 5.6 (high) | Anthropic Cloud | **40** | 7 min | 122.4 ‡ |
| 🥉 | GPT‑6.2 Sol (high) | OpenAI Cloud | **40** | 8 min | 21.9 ‡ |
| 4 | GPT‑6.3 Astra (high) | OpenAI Cloud | **40** | 9 min | 15.7 ‡ |
| 5 | Claude Sonnet 5.6 (xhigh) | Anthropic Cloud | **40** | 10 min | 136.4 ‡ |
| 6 | GPT‑6.1 Terra (xhigh) | OpenAI Cloud | **40** | 11 min | 31.1 ‡ |
| 7 | Mistral 5 Flash | llama.cpp | **39** (+1) | 4 h 31 min | 31.2 |
| 8 | Claude Opus 5.6 (medium) | Anthropic Cloud | **39** | 5 min | 69.2 ‡ |
| 9 | Muse Glimmer 1.5 | llama.cpp | **39** | 2 h 24 min | 46.1 |
| 10 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **39** | 3 h 12 min | 83.0 |
| 11 | Mistral 5 Nano | llama.cpp | **39** | 3 h 39 min | 78.6 |
| 12 | Claude Haiku 5.5 (medium) | Anthropic Cloud | **38** (+1) | 23 min | 201.6 ‡ |
| 13 | Claude Haiku 5.5 (high) | Anthropic Cloud | **38** (+1) | 28 min | 183.4 ‡ |
| 14 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | **38** | 5 min | 105.6 ‡ |
| 15 | GPT‑6.2 Sol (medium) | OpenAI Cloud | **38** | 6 min | 21.4 ‡ |
| 16 | GPT‑6.3 Astra (medium) | OpenAI Cloud | **38** | 8 min | 12.5 ‡ |
| 17 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | **38** | 33 min | 204.0 ‡ |
| 18 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **38** | 1 h 6 min | 119.6 ‡ |
| 19 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **38** | 1 h 28 min | 44.3 |
| 20 | Qwen3.8 Flash Next | llama.cpp | **37** | 4 h 46 min | 58.7 |
| 21 | GPT‑6.1 Terra (high) | OpenAI Cloud | **34** | 6 min | 30.8 ‡ |
| 22 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **33** (+1) | 4 h 26 min | 95.2 |
| 23 | GPT‑6.1 Terra (medium) | OpenAI Cloud | **33** | 5 min | 24.2 ‡ |
| 24 | GPT‑6 Luna (xhigh) | OpenAI Cloud | **32** | 36 min | 43.5 ‡ |
| 25 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **28** (+1) | 36 min | 317.3 |
| 26 | GPT‑6 Luna (high) | OpenAI Cloud | **27** | 15 min | 39.9 ‡ |
| 27 | GPT‑6 Luna (medium) | OpenAI Cloud | **26** | 10 min | 38.2 ‡ |

## Summary ranking

| Rank | Configuration | Engine | Passed / 15 | Time | tok/s |
| --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (medium) | Anthropic Cloud | **15** | 32 s | 24.6 ‡ |
| 🥈 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | **15** | 33 s | 73.3 ‡ |
| 🥉 | Claude Opus 5.6 (high) | Anthropic Cloud | **15** | 34 s | 25.7 ‡ |
| 4 | Claude Sonnet 5.6 (high) | Anthropic Cloud | **15** | 39 s | 77.4 ‡ |
| 5 | GPT‑6.1 Terra (medium) | OpenAI Cloud | **15** | 48 s | 19.2 ‡ |
| 6 | GPT‑6.2 Sol (medium) | OpenAI Cloud | **15** | 48 s | 19.1 ‡ |
| 7 | Claude Sonnet 5.6 (xhigh) | Anthropic Cloud | **15** | 53 s | 89.1 ‡ |
| 8 | GPT‑6.3 Astra (medium) | OpenAI Cloud | **15** | 56 s | 11.1 ‡ |
| 9 | GPT‑6.2 Sol (high) | OpenAI Cloud | **15** | 58 s | 21.5 ‡ |
| 10 | Claude Haiku 5.5 (medium) | Anthropic Cloud | **15** | 60 s | 147.8 ‡ |
| 11 | GPT‑6.1 Terra (high) | OpenAI Cloud | **15** | 1 min | 17.3 ‡ |
| 12 | Claude Haiku 5.5 (high) | Anthropic Cloud | **15** | 1 min | 119.4 ‡ |
| 13 | GPT‑6.1 Terra (xhigh) | OpenAI Cloud | **15** | 1 min | 14.0 ‡ |
| 14 | GPT‑6.3 Astra (high) | OpenAI Cloud | **15** | 2 min | 9.7 ‡ |
| 15 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | **15** | 2 min | 158.3 ‡ |
| 16 | GPT‑6 Luna (high) | OpenAI Cloud | **15** | 2 min | 18.4 ‡ |
| 17 | GPT‑6 Luna (medium) | OpenAI Cloud | **15** | 2 min | 20.6 ‡ |
| 18 | GPT‑6 Luna (xhigh) | OpenAI Cloud | **15** | 3 min | 19.4 ‡ |
| 19 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **15** | 3 min | 118.8 ‡ |
| 20 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **15** | 5 min | 82.6 |
| 21 | Mistral 5 Nano | llama.cpp | **15** | 5 min | 79.9 |
| 22 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **15** | 6 min | 44.6 |
| 23 | Muse Glimmer 1.5 | llama.cpp | **15** | 8 min | 46.2 |
| 24 | Qwen3.8 Flash Next | llama.cpp | **15** | 8 min | 58.3 |
| 25 | Mistral 5 Flash | llama.cpp | **15** | 9 min | 31.6 |
| 26 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **14** (+1) | 5 min | 95.1 |
| 27 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **12** (+1) | 1 min | 361.4 |

## Classification ranking

| Rank | Configuration | Engine | Passed / 15 | Time | tok/s |
| --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (medium) | Anthropic Cloud | **15** | 38 s | 23.4 ‡ |
| 🥈 | Claude Opus 5.6 (high) | Anthropic Cloud | **15** | 42 s | 36.6 ‡ |
| 🥉 | Claude Sonnet 5.6 (xhigh) | Anthropic Cloud | **15** | 1 min | 110.4 ‡ |
| 4 | GPT‑6.2 Sol (high) | OpenAI Cloud | **15** | 1 min | 18.5 ‡ |
| 5 | GPT‑6.3 Astra (medium) | OpenAI Cloud | **15** | 1 min | 13.0 ‡ |
| 6 | GPT‑6.3 Astra (high) | OpenAI Cloud | **15** | 2 min | 13.2 ‡ |
| 7 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **15** | 5 min | 114.4 ‡ |
| 8 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **15** | 7 min | 81.5 |
| 9 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | **14** (+1) | 48 s | 91.9 ‡ |
| 10 | GPT‑6.2 Sol (medium) | OpenAI Cloud | **14** (+1) | 49 s | 19.7 ‡ |
| 11 | GPT‑6.1 Terra (medium) | OpenAI Cloud | **14** (+1) | 1 min | 22.8 ‡ |
| 12 | Qwen3.8 Flash Next | llama.cpp | **14** (+1) | 14 min | 58.4 |
| 13 | Muse Glimmer 1.5 | llama.cpp | **14** | 12 min | 46.3 |
| 14 | GPT‑6.1 Terra (high) | OpenAI Cloud | **13** (+2) | 1 min | 21.4 ‡ |
| 15 | Claude Haiku 5.5 (high) | Anthropic Cloud | **13** (+1) | 2 min | 135.8 ‡ |
| 16 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | **13** (+1) | 3 min | 161.6 ‡ |
| 17 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **13** (+1) | 8 min | 44.7 |
| 18 | Mistral 5 Nano | llama.cpp | **13** (+1) | 16 min | 79.1 |
| 19 | Claude Sonnet 5.6 (high) | Anthropic Cloud | **13** | 56 s | 97.5 ‡ |
| 20 | GPT‑6.1 Terra (xhigh) | OpenAI Cloud | **13** | 2 min | 20.1 ‡ |
| 21 | Claude Haiku 5.5 (medium) | Anthropic Cloud | **12** (+2) | 1 min | 158.0 ‡ |
| 22 | GPT‑6 Luna (high) | OpenAI Cloud | **11** (+3) | 2 min | 28.8 ‡ |
| 23 | GPT‑6 Luna (xhigh) | OpenAI Cloud | **10** (+4) | 3 min | 26.4 ‡ |
| 24 | GPT‑6 Luna (medium) | OpenAI Cloud | **10** (+3) | 2 min | 26.4 ‡ |
| 25 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **10** (+3) | 10 min | 95.2 |
| 26 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **8** (+2) | 3 min | 316.9 |
| 27 | Mistral 5 Flash | llama.cpp | **7** (+8) | 11 min | 31.6 |
