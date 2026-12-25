[한국어](cloud.md) · English

# Rankings including cloud models

[← Home](../README.en.md) · [Open-weight rankings](ranking.en.md) · **Rankings including cloud models** · [Difficulty, speed and memory](performance.en.md) · [Results by question](questions.en.md) · [Why answers failed](failures.en.md) · [Benchmark and method](method.en.md)

Every configuration, including the cloud models measured for comparison.

[Overall ranking](#overall-ranking) · [Scores by model](#scores-by-model) · [Coding ranking](#coding-ranking) · [Reasoning ranking](#reasoning-ranking) · [Summary ranking](#summary-ranking) · [Classification ranking](#classification-ranking) · [Ranking with format errors accepted](#ranking-with-format-errors-accepted)

## Overall ranking

| Rank | Model | Effort | Engine | Add-ons | Passed<br>/ 123 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Claude**<br>**Opus 5.6** | high | Anthropic<br>Cloud | — | **123** | 15 min | 67.7 ‡ | — |
| 🥈 | **GPT‑6.2**<br>**Sol** | high | OpenAI<br>Cloud | — | **123** | 20 min | 25.4 ‡ | — |
| 🥉 | **Claude**<br>**Sonnet 5.6** | xhigh | Anthropic<br>Cloud | — | **123** | 21 min | 136.2 ‡ | — |
| 4 | **Claude**<br>**Opus 5.6** | medium | Anthropic<br>Cloud | — | **122** | 13 min | 63.7 ‡ | — |
| 5 | **GPT‑6.1**<br>**Terra** | xhigh | OpenAI<br>Cloud | — | **121** | 24 min | 30.7 ‡ | — |
| 6 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | **121** | 5 h<br>29 min | 46.1 | 39.2 GiB<br>(7.7%) |
| 7 | **GPT‑6.2**<br>**Sol** | medium | OpenAI<br>Cloud | — | **120** | 15 min | 26.2 ‡ | — |
| 8 | **Mistral**<br>**5 Nano**<br>MXFP4 | max | llama.cpp | — | **120** | 8 h<br>58 min | 78.6 | 67.8 GiB<br>(13.2%) |
| 9 | **Claude**<br>**Haiku 5.5** | high | Anthropic<br>Cloud | — | **119** | 42 min | 179.7 ‡ | — |
| 10 | **Claude**<br>**Haiku 5.5** | xhigh | Anthropic<br>Cloud | — | **119** | 59 min | 194.2 ‡ | — |
| 11 | **Muse**<br>**Glimmer 1.5**<br>INT4 · KV 4bit | xhigh | muse‑<br>inference | DFlash | **119** | 2 h<br>43 min | 108.3 ‡ | 19.4 GiB<br>(3.8%) |
| 12 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | DFlash | **119** | 5 h<br>1 min | 79.9 | 40.9 GiB<br>(8.0%) |
| 13 | **Claude**<br>**Sonnet 5.6** | high | Anthropic<br>Cloud | — | **118** | 14 min | 116.6 ‡ | — |
| 14 | **Claude**<br>**Haiku 5.5** | medium | Anthropic<br>Cloud | — | **118** | 34 min | 198.4 ‡ | — |
| 15 | **DeepSeek**<br>**V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | **118** | 7 h<br>58 min | 44.4 | 271.3 GiB<br>(53.0%) |
| 16 | **Claude**<br>**Sonnet 5.6** | medium | Anthropic<br>Cloud | — | **115** | 11 min | 103.5 ‡ | — |
| 17 | **GPT‑6.1**<br>**Terra** | medium | OpenAI<br>Cloud | — | **115** | 13 min | 28.5 ‡ | — |
| 18 | **GPT‑6.1**<br>**Terra** | high | OpenAI<br>Cloud | — | **114** | 16 min | 31.5 ‡ | — |
| 19 | **Mistral**<br>**5 Flash**<br>MXFP4 | max | llama.cpp | — | **114** | 11 h<br>36 min | 31.3 | 238.4 GiB<br>(46.6%) |
| 20 | **Qwen3.8**<br>**Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | **113** | 18 h<br>32 min | 58.4 | 162.7 GiB<br>(31.8%) |
| 21 | **GPT‑6**<br>**Luna** | xhigh | OpenAI<br>Cloud | — | **107** | 1 h<br>4 min | 39.8 ‡ | — |
| 22 | **GPT‑6**<br>**Luna** | high | OpenAI<br>Cloud | — | **103** | 33 min | 38.1 ‡ | — |
| 23 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | llama.cpp | LoRA | **103** | 8 h<br>54 min | 95.1 | 51.3 GiB<br>(10.0%) |
| 24 | **GPT‑6**<br>**Luna** | medium | OpenAI<br>Cloud | — | **99** | 25 min | 37.9 ‡ | — |
| 25 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | Splash<br>1.8.1 | LoRA<br>DFlash | **91** | 1 h<br>16 min | 361.8 | 15.8 GiB<br>(3.1%) |

Sorted by questions passed; ties go to the shorter total time, then the higher tok/s. Memory is the server process RSS and its share of 512 GiB. Total time sums the response times of attempted questions, excluding model loading and DeepSeek's manually stopped L5-23. Effort is the reasoning setting sent to the model; names and meanings differ by model, so they are not directly comparable. ‡ Output tokens divided by total response time: it includes queueing and network time for cloud models and prompt processing for muse-inference, so it is not directly comparable with the decode speed of the other local configurations.

## Scores by model

The number under each heading is the question count. `14 (+1)` under classification means 14 of 15 passed, plus one more answer whose content matched the key but whose format was wrong. The accepted total counts those as passes; ranks follow passes.

| Rank | Configuration | Effort | Coding<br>53 | Reasoning<br>40 | Summary<br>15 | Classification<br>15 | Overall<br>123 | With format errors accepted |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 | high | 53 | 40 | 15 | 15 | **123** | 123 |
| 🥈 | GPT‑6.2 Sol | high | 53 | 40 | 15 | 15 | **123** | 123 |
| 🥉 | Claude Sonnet 5.6 | xhigh | 53 | 40 | 15 | 15 | **123** | 123 |
| 4 | Claude Opus 5.6 | medium | 53 | 39 | 15 | 15 | **122** | 122 |
| 5 | GPT‑6.1 Terra | xhigh | 53 | 40 | 15 | 13 | **121** | 121 |
| 6 | Muse Glimmer 1.5 | xhigh | 53 | 39 | 15 | 14 | **121** | 121 |
| 7 | GPT‑6.2 Sol | medium | 53 | 38 | 15 | 14 (+1) | **120** | 121 |
| 8 | Mistral 5 Nano | max | 53 | 39 | 15 | 13 (+1) | **120** | 121 |
| 9 | Claude Haiku 5.5 | high | 53 | 38 (+1) | 15 | 13 (+1) | **119** | 121 |
| 10 | Claude Haiku 5.5 | xhigh | 53 | 38 | 15 | 13 (+1) | **119** | 120 |
| 11 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | xhigh | 51 | 38 | 15 | 15 | **119** | 119 |
| 12 | Muse Glimmer 1.5<br>+ DFlash | xhigh | 50 | 39 | 15 | 15 | **119** | 119 |
| 13 | Claude Sonnet 5.6 | high | 50 (+3) | 40 | 15 | 13 | **118** | 121 |
| 14 | Claude Haiku 5.5 | medium | 53 | 38 (+1) | 15 | 12 (+2) | **118** | 121 |
| 15 | DeepSeek V4.1 Flash 12.14 | max | 52 | 38 | 15 | 13 (+1) | **118** | 119 |
| 16 | Claude Sonnet 5.6 | medium | 48 (+5) | 38 | 15 | 14 (+1) | **115** | 121 |
| 17 | GPT‑6.1 Terra | medium | 53 | 33 | 15 | 14 (+1) | **115** | 116 |
| 18 | GPT‑6.1 Terra | high | 52 | 34 | 15 | 13 (+2) | **114** | 116 |
| 19 | Mistral 5 Flash | max | 53 | 39 (+1) | 15 | 7 (+8) | **114** | 123 |
| 20 | Qwen3.8 Flash Next | xhigh | 47 | 37 | 15 | 14 (+1) | **113** | 114 |
| 21 | GPT‑6 Luna | xhigh | 50 | 32 | 15 | 10 (+4) | **107** | 111 |
| 22 | GPT‑6 Luna | high | 50 | 27 | 15 | 11 (+3) | **103** | 106 |
| 23 | Qwen4 35B A3B<br>+ LoRA | xhigh | 46 (+1) | 33 (+1) | 14 (+1) | 10 (+3) | **103** | 109 |
| 24 | GPT‑6 Luna | medium | 48 | 26 | 15 | 10 (+3) | **99** | 102 |
| 25 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | xhigh | 43 (+2) | 28 (+1) | 12 (+1) | 8 (+2) | **91** | 97 |

## Coding ranking

| Rank | Configuration | Engine | Passed / 53 | Time |
| --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (medium) | Anthropic Cloud | **53** | 6 min |
| 🥈 | GPT‑6.1 Terra (medium) | OpenAI Cloud | **53** | 6 min |
| 🥉 | GPT‑6.2 Sol (medium) | OpenAI Cloud | **53** | 7 min |
| 4 | Claude Opus 5.6 (high) | Anthropic Cloud | **53** | 7 min |
| 5 | Claude Haiku 5.5 (medium) | Anthropic Cloud | **53** | 9 min |
| 6 | Claude Sonnet 5.6 (xhigh) | Anthropic Cloud | **53** | 9 min |
| 7 | GPT‑6.2 Sol (high) | OpenAI Cloud | **53** | 10 min |
| 8 | GPT‑6.1 Terra (xhigh) | OpenAI Cloud | **53** | 10 min |
| 9 | Claude Haiku 5.5 (high) | Anthropic Cloud | **53** | 11 min |
| 10 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | **53** | 22 min |
| 11 | Muse Glimmer 1.5 | llama.cpp | **53** | 2 h 45 min |
| 12 | Mistral 5 Nano | llama.cpp | **53** | 4 h 59 min |
| 13 | Mistral 5 Flash | llama.cpp | **53** | 6 h 45 min |
| 14 | GPT‑6.1 Terra (high) | OpenAI Cloud | **52** | 7 min |
| 15 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **52** | 6 h 16 min |
| 16 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **51** | 1 h 29 min |
| 17 | Claude Sonnet 5.6 (high) | Anthropic Cloud | **50** (+3) | 5 min |
| 18 | GPT‑6 Luna (high) | OpenAI Cloud | **50** | 13 min |
| 19 | GPT‑6 Luna (xhigh) | OpenAI Cloud | **50** | 23 min |
| 20 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **50** | 1 h 37 min |
| 21 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | **48** (+5) | 4 min |
| 22 | GPT‑6 Luna (medium) | OpenAI Cloud | **48** | 11 min |
| 23 | Qwen3.8 Flash Next | llama.cpp | **47** | 13 h 23 min |
| 24 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **46** (+1) | 4 h 13 min |
| 25 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **43** (+2) | 36 min |

## Reasoning ranking

| Rank | Configuration | Engine | Passed / 40 | Time |
| --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (high) | Anthropic Cloud | **40** | 6 min |
| 🥈 | Claude Sonnet 5.6 (high) | Anthropic Cloud | **40** | 7 min |
| 🥉 | GPT‑6.2 Sol (high) | OpenAI Cloud | **40** | 8 min |
| 4 | Claude Sonnet 5.6 (xhigh) | Anthropic Cloud | **40** | 10 min |
| 5 | GPT‑6.1 Terra (xhigh) | OpenAI Cloud | **40** | 11 min |
| 6 | Claude Opus 5.6 (medium) | Anthropic Cloud | **39** | 5 min |
| 7 | Muse Glimmer 1.5 | llama.cpp | **39** | 2 h 24 min |
| 8 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **39** | 3 h 12 min |
| 9 | Mistral 5 Nano | llama.cpp | **39** | 3 h 39 min |
| 10 | Mistral 5 Flash | llama.cpp | **39** (+1) | 4 h 31 min |
| 11 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | **38** | 5 min |
| 12 | GPT‑6.2 Sol (medium) | OpenAI Cloud | **38** | 6 min |
| 13 | Claude Haiku 5.5 (medium) | Anthropic Cloud | **38** (+1) | 23 min |
| 14 | Claude Haiku 5.5 (high) | Anthropic Cloud | **38** (+1) | 28 min |
| 15 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | **38** | 33 min |
| 16 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **38** | 1 h 6 min |
| 17 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **38** | 1 h 28 min |
| 18 | Qwen3.8 Flash Next | llama.cpp | **37** | 4 h 46 min |
| 19 | GPT‑6.1 Terra (high) | OpenAI Cloud | **34** | 6 min |
| 20 | GPT‑6.1 Terra (medium) | OpenAI Cloud | **33** | 5 min |
| 21 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **33** (+1) | 4 h 26 min |
| 22 | GPT‑6 Luna (xhigh) | OpenAI Cloud | **32** | 36 min |
| 23 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **28** (+1) | 36 min |
| 24 | GPT‑6 Luna (high) | OpenAI Cloud | **27** | 15 min |
| 25 | GPT‑6 Luna (medium) | OpenAI Cloud | **26** | 10 min |

## Summary ranking

| Rank | Configuration | Engine | Passed / 15 | Time |
| --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (medium) | Anthropic Cloud | **15** | 32 s |
| 🥈 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | **15** | 33 s |
| 🥉 | Claude Opus 5.6 (high) | Anthropic Cloud | **15** | 34 s |
| 4 | Claude Sonnet 5.6 (high) | Anthropic Cloud | **15** | 39 s |
| 5 | GPT‑6.1 Terra (medium) | OpenAI Cloud | **15** | 48 s |
| 6 | GPT‑6.2 Sol (medium) | OpenAI Cloud | **15** | 48 s |
| 7 | Claude Sonnet 5.6 (xhigh) | Anthropic Cloud | **15** | 53 s |
| 8 | GPT‑6.2 Sol (high) | OpenAI Cloud | **15** | 58 s |
| 9 | Claude Haiku 5.5 (medium) | Anthropic Cloud | **15** | 60 s |
| 10 | GPT‑6.1 Terra (high) | OpenAI Cloud | **15** | 1 min |
| 11 | Claude Haiku 5.5 (high) | Anthropic Cloud | **15** | 1 min |
| 12 | GPT‑6.1 Terra (xhigh) | OpenAI Cloud | **15** | 1 min |
| 13 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | **15** | 2 min |
| 14 | GPT‑6 Luna (high) | OpenAI Cloud | **15** | 2 min |
| 15 | GPT‑6 Luna (medium) | OpenAI Cloud | **15** | 2 min |
| 16 | GPT‑6 Luna (xhigh) | OpenAI Cloud | **15** | 3 min |
| 17 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **15** | 3 min |
| 18 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **15** | 5 min |
| 19 | Mistral 5 Nano | llama.cpp | **15** | 5 min |
| 20 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **15** | 6 min |
| 21 | Muse Glimmer 1.5 | llama.cpp | **15** | 8 min |
| 22 | Qwen3.8 Flash Next | llama.cpp | **15** | 8 min |
| 23 | Mistral 5 Flash | llama.cpp | **15** | 9 min |
| 24 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **14** (+1) | 5 min |
| 25 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **12** (+1) | 1 min |

## Classification ranking

| Rank | Configuration | Engine | Passed / 15 | Time |
| --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (medium) | Anthropic Cloud | **15** | 38 s |
| 🥈 | Claude Opus 5.6 (high) | Anthropic Cloud | **15** | 42 s |
| 🥉 | Claude Sonnet 5.6 (xhigh) | Anthropic Cloud | **15** | 1 min |
| 4 | GPT‑6.2 Sol (high) | OpenAI Cloud | **15** | 1 min |
| 5 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **15** | 5 min |
| 6 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **15** | 7 min |
| 7 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | **14** (+1) | 48 s |
| 8 | GPT‑6.2 Sol (medium) | OpenAI Cloud | **14** (+1) | 49 s |
| 9 | GPT‑6.1 Terra (medium) | OpenAI Cloud | **14** (+1) | 1 min |
| 10 | Muse Glimmer 1.5 | llama.cpp | **14** | 12 min |
| 11 | Qwen3.8 Flash Next | llama.cpp | **14** (+1) | 14 min |
| 12 | Claude Sonnet 5.6 (high) | Anthropic Cloud | **13** | 56 s |
| 13 | GPT‑6.1 Terra (high) | OpenAI Cloud | **13** (+2) | 1 min |
| 14 | GPT‑6.1 Terra (xhigh) | OpenAI Cloud | **13** | 2 min |
| 15 | Claude Haiku 5.5 (high) | Anthropic Cloud | **13** (+1) | 2 min |
| 16 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | **13** (+1) | 3 min |
| 17 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **13** (+1) | 8 min |
| 18 | Mistral 5 Nano | llama.cpp | **13** (+1) | 16 min |
| 19 | Claude Haiku 5.5 (medium) | Anthropic Cloud | **12** (+2) | 1 min |
| 20 | GPT‑6 Luna (high) | OpenAI Cloud | **11** (+3) | 2 min |
| 21 | GPT‑6 Luna (medium) | OpenAI Cloud | **10** (+3) | 2 min |
| 22 | GPT‑6 Luna (xhigh) | OpenAI Cloud | **10** (+4) | 3 min |
| 23 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **10** (+3) | 10 min |
| 24 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **8** (+2) | 3 min |
| 25 | Mistral 5 Flash | llama.cpp | **7** (+8) | 11 min |

Area ranks go by passes in that area; ties go to the shorter response time on those questions. `(+1)` counts answers whose content matched the key but whose format was wrong, so they did not pass.

## Ranking with format errors accepted

For reference: answers whose content matches the key but whose format was wrong count as passed here. The overall ranking is the official one.

| Rank | Model | Effort | Engine | Add-ons | Passed<br>/ 123 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Claude**<br>**Opus 5.6** | high | Anthropic<br>Cloud | — | **123** | 15 min | 67.7 ‡ | — |
| 🥈 | **GPT‑6.2**<br>**Sol** | high | OpenAI<br>Cloud | — | **123** | 20 min | 25.4 ‡ | — |
| 🥉 | **Claude**<br>**Sonnet 5.6** | xhigh | Anthropic<br>Cloud | — | **123** | 21 min | 136.2 ‡ | — |
| 4 | **Mistral**<br>**5 Flash**<br>MXFP4 | max | llama.cpp | — | **123** | 11 h<br>36 min | 31.3 | 238.4 GiB<br>(46.6%) |
| 5 | **Claude**<br>**Opus 5.6** | medium | Anthropic<br>Cloud | — | **122** | 13 min | 63.7 ‡ | — |
| 6 | **Claude**<br>**Sonnet 5.6** | medium | Anthropic<br>Cloud | — | **121** | 11 min | 103.5 ‡ | — |
| 7 | **Claude**<br>**Sonnet 5.6** | high | Anthropic<br>Cloud | — | **121** | 14 min | 116.6 ‡ | — |
| 8 | **GPT‑6.2**<br>**Sol** | medium | OpenAI<br>Cloud | — | **121** | 15 min | 26.2 ‡ | — |
| 9 | **GPT‑6.1**<br>**Terra** | xhigh | OpenAI<br>Cloud | — | **121** | 24 min | 30.7 ‡ | — |
| 10 | **Claude**<br>**Haiku 5.5** | medium | Anthropic<br>Cloud | — | **121** | 34 min | 198.4 ‡ | — |
| 11 | **Claude**<br>**Haiku 5.5** | high | Anthropic<br>Cloud | — | **121** | 42 min | 179.7 ‡ | — |
| 12 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | **121** | 5 h<br>29 min | 46.1 | 39.2 GiB<br>(7.7%) |
| 13 | **Mistral**<br>**5 Nano**<br>MXFP4 | max | llama.cpp | — | **121** | 8 h<br>58 min | 78.6 | 67.8 GiB<br>(13.2%) |
| 14 | **Claude**<br>**Haiku 5.5** | xhigh | Anthropic<br>Cloud | — | **120** | 59 min | 194.2 ‡ | — |
| 15 | **Muse**<br>**Glimmer 1.5**<br>INT4 · KV 4bit | xhigh | muse‑<br>inference | DFlash | **119** | 2 h<br>43 min | 108.3 ‡ | 19.4 GiB<br>(3.8%) |
| 16 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | DFlash | **119** | 5 h<br>1 min | 79.9 | 40.9 GiB<br>(8.0%) |
| 17 | **DeepSeek**<br>**V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | **119** | 7 h<br>58 min | 44.4 | 271.3 GiB<br>(53.0%) |
| 18 | **GPT‑6.1**<br>**Terra** | medium | OpenAI<br>Cloud | — | **116** | 13 min | 28.5 ‡ | — |
| 19 | **GPT‑6.1**<br>**Terra** | high | OpenAI<br>Cloud | — | **116** | 16 min | 31.5 ‡ | — |
| 20 | **Qwen3.8**<br>**Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | **114** | 18 h<br>32 min | 58.4 | 162.7 GiB<br>(31.8%) |
| 21 | **GPT‑6**<br>**Luna** | xhigh | OpenAI<br>Cloud | — | **111** | 1 h<br>4 min | 39.8 ‡ | — |
| 22 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | llama.cpp | LoRA | **109** | 8 h<br>54 min | 95.1 | 51.3 GiB<br>(10.0%) |
| 23 | **GPT‑6**<br>**Luna** | high | OpenAI<br>Cloud | — | **106** | 33 min | 38.1 ‡ | — |
| 24 | **GPT‑6**<br>**Luna** | medium | OpenAI<br>Cloud | — | **102** | 25 min | 37.9 ‡ | — |
| 25 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | Splash<br>1.8.1 | LoRA<br>DFlash | **97** | 1 h<br>16 min | 361.8 | 15.8 GiB<br>(3.1%) |
