[한국어](ranking.md) · English

# Open-weight rankings

[← Home](../README.en.md) · **Open-weight rankings** · [Rankings including cloud models](cloud.en.md) · [Difficulty, speed and memory](performance.en.md) · [Results by question](questions.en.md) · [Why answers failed](failures.en.md) · [Benchmark and method](method.en.md)

Only configurations run on this Mac; cloud models are excluded.

[Overall ranking](#overall-ranking) · [Scores by model](#scores-by-model) · [Coding ranking](#coding-ranking) · [Reasoning ranking](#reasoning-ranking) · [Summary ranking](#summary-ranking) · [Classification ranking](#classification-ranking) · [Ranking with format errors accepted](#ranking-with-format-errors-accepted)

## Overall ranking

| Rank | Model | Effort | Engine | Add-ons | Passed<br>/ 123 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | **121** | 5 h<br>29 min | 46.1 | 39.2 GiB<br>(7.7%) |
| 🥈 | **Mistral**<br>**5 Nano**<br>MXFP4 | max | llama.cpp | — | **120** | 8 h<br>58 min | 78.6 | 67.8 GiB<br>(13.2%) |
| 🥉 | **Muse**<br>**Glimmer 1.5**<br>INT4 · KV 4bit | xhigh | muse‑<br>inference | DFlash | **119** | 2 h<br>43 min | 108.3 ‡ | 19.4 GiB<br>(3.8%) |
| 4 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | DFlash | **119** | 5 h<br>1 min | 79.9 | 40.9 GiB<br>(8.0%) |
| 5 | **DeepSeek**<br>**V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | **118** | 7 h<br>58 min | 44.4 | 271.3 GiB<br>(53.0%) |
| 6 | **Mistral**<br>**5 Flash**<br>MXFP4 | max | llama.cpp | — | **114** | 11 h<br>36 min | 31.3 | 238.4 GiB<br>(46.6%) |
| 7 | **Qwen3.8**<br>**Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | **113** | 18 h<br>32 min | 58.4 | 162.7 GiB<br>(31.8%) |
| 8 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | llama.cpp | LoRA | **103** | 8 h<br>54 min | 95.1 | 51.3 GiB<br>(10.0%) |
| 9 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | Splash<br>1.8.1 | LoRA<br>DFlash | **91** | 1 h<br>16 min | 361.8 | 15.8 GiB<br>(3.1%) |

Sorted by questions passed; ties go to the shorter total time, then the higher tok/s. Memory is the server process RSS and its share of 512 GiB. Total time sums the response times of attempted questions, excluding model loading and DeepSeek's manually stopped L5-23. Effort is the reasoning setting sent to the model; names and meanings differ by model, so they are not directly comparable. ‡ Output tokens divided by total response time: it includes queueing and network time for cloud models and prompt processing for muse-inference, so it is not directly comparable with the decode speed of the other local configurations.

## Scores by model

The number under each heading is the question count. `14 (+1)` under classification means 14 of 15 passed, plus one more answer whose content matched the key but whose format was wrong. The accepted total counts those as passes; ranks follow passes.

| Rank | Configuration | Effort | Coding<br>53 | Reasoning<br>40 | Summary<br>15 | Classification<br>15 | Overall<br>123 | With format errors accepted |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5 | xhigh | 53 | 39 | 15 | 14 | **121** | 121 |
| 🥈 | Mistral 5 Nano | max | 53 | 39 | 15 | 13 (+1) | **120** | 121 |
| 🥉 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | xhigh | 51 | 38 | 15 | 15 | **119** | 119 |
| 4 | Muse Glimmer 1.5<br>+ DFlash | xhigh | 50 | 39 | 15 | 15 | **119** | 119 |
| 5 | DeepSeek V4.1 Flash 12.14 | max | 52 | 38 | 15 | 13 (+1) | **118** | 119 |
| 6 | Mistral 5 Flash | max | 53 | 39 (+1) | 15 | 7 (+8) | **114** | 123 |
| 7 | Qwen3.8 Flash Next | xhigh | 47 | 37 | 15 | 14 (+1) | **113** | 114 |
| 8 | Qwen4 35B A3B<br>+ LoRA | xhigh | 46 (+1) | 33 (+1) | 14 (+1) | 10 (+3) | **103** | 109 |
| 9 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | xhigh | 43 (+2) | 28 (+1) | 12 (+1) | 8 (+2) | **91** | 97 |

## Coding ranking

| Rank | Configuration | Engine | Passed / 53 | Time |
| --- | --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5 | llama.cpp | **53** | 2 h 45 min |
| 🥈 | Mistral 5 Nano | llama.cpp | **53** | 4 h 59 min |
| 🥉 | Mistral 5 Flash | llama.cpp | **53** | 6 h 45 min |
| 4 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **52** | 6 h 16 min |
| 5 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **51** | 1 h 29 min |
| 6 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **50** | 1 h 37 min |
| 7 | Qwen3.8 Flash Next | llama.cpp | **47** | 13 h 23 min |
| 8 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **46** (+1) | 4 h 13 min |
| 9 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **43** (+2) | 36 min |

## Reasoning ranking

| Rank | Configuration | Engine | Passed / 40 | Time |
| --- | --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5 | llama.cpp | **39** | 2 h 24 min |
| 🥈 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **39** | 3 h 12 min |
| 🥉 | Mistral 5 Nano | llama.cpp | **39** | 3 h 39 min |
| 4 | Mistral 5 Flash | llama.cpp | **39** (+1) | 4 h 31 min |
| 5 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **38** | 1 h 6 min |
| 6 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **38** | 1 h 28 min |
| 7 | Qwen3.8 Flash Next | llama.cpp | **37** | 4 h 46 min |
| 8 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **33** (+1) | 4 h 26 min |
| 9 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **28** (+1) | 36 min |

## Summary ranking

| Rank | Configuration | Engine | Passed / 15 | Time |
| --- | --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **15** | 3 min |
| 🥈 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **15** | 5 min |
| 🥉 | Mistral 5 Nano | llama.cpp | **15** | 5 min |
| 4 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **15** | 6 min |
| 5 | Muse Glimmer 1.5 | llama.cpp | **15** | 8 min |
| 6 | Qwen3.8 Flash Next | llama.cpp | **15** | 8 min |
| 7 | Mistral 5 Flash | llama.cpp | **15** | 9 min |
| 8 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **14** (+1) | 5 min |
| 9 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **12** (+1) | 1 min |

## Classification ranking

| Rank | Configuration | Engine | Passed / 15 | Time |
| --- | --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **15** | 5 min |
| 🥈 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **15** | 7 min |
| 🥉 | Muse Glimmer 1.5 | llama.cpp | **14** | 12 min |
| 4 | Qwen3.8 Flash Next | llama.cpp | **14** (+1) | 14 min |
| 5 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **13** (+1) | 8 min |
| 6 | Mistral 5 Nano | llama.cpp | **13** (+1) | 16 min |
| 7 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **10** (+3) | 10 min |
| 8 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **8** (+2) | 3 min |
| 9 | Mistral 5 Flash | llama.cpp | **7** (+8) | 11 min |

Area ranks go by passes in that area; ties go to the shorter response time on those questions. `(+1)` counts answers whose content matched the key but whose format was wrong, so they did not pass.

## Ranking with format errors accepted

For reference: answers whose content matches the key but whose format was wrong count as passed here. The overall ranking is the official one.

| Rank | Model | Effort | Engine | Add-ons | Passed<br>/ 123 | Total time | tok/s | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Mistral**<br>**5 Flash**<br>MXFP4 | max | llama.cpp | — | **123** | 11 h<br>36 min | 31.3 | 238.4 GiB<br>(46.6%) |
| 🥈 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | **121** | 5 h<br>29 min | 46.1 | 39.2 GiB<br>(7.7%) |
| 🥉 | **Mistral**<br>**5 Nano**<br>MXFP4 | max | llama.cpp | — | **121** | 8 h<br>58 min | 78.6 | 67.8 GiB<br>(13.2%) |
| 4 | **Muse**<br>**Glimmer 1.5**<br>INT4 · KV 4bit | xhigh | muse‑<br>inference | DFlash | **119** | 2 h<br>43 min | 108.3 ‡ | 19.4 GiB<br>(3.8%) |
| 5 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | DFlash | **119** | 5 h<br>1 min | 79.9 | 40.9 GiB<br>(8.0%) |
| 6 | **DeepSeek**<br>**V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | **119** | 7 h<br>58 min | 44.4 | 271.3 GiB<br>(53.0%) |
| 7 | **Qwen3.8**<br>**Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | **114** | 18 h<br>32 min | 58.4 | 162.7 GiB<br>(31.8%) |
| 8 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | llama.cpp | LoRA | **109** | 8 h<br>54 min | 95.1 | 51.3 GiB<br>(10.0%) |
| 9 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | Splash<br>1.8.1 | LoRA<br>DFlash | **97** | 1 h<br>16 min | 361.8 | 15.8 GiB<br>(3.1%) |
