한국어 · [English](cloud.en.md)

# 클라우드 포함 순위

[← 메인](../README.md) · [오픈웨이트 전체 순위](ranking.md) · **클라우드 포함 순위** · [난이도·속도·메모리](performance.md) · [문항별 결과](questions.md) · [틀린 이유](failures.md) · [시험 내용과 측정 방법](method.md)

비교용 클라우드 모델까지 모두 넣은 순위입니다.

[종합 순위](#종합-순위) · [모델별 점수표](#모델별-점수표) · [코딩 순위](#코딩-순위) · [추론 순위](#추론-순위) · [요약 순위](#요약-순위) · [분류 순위](#분류-순위) · [형식 오류를 정답으로 인정한 순위](#형식-오류를-정답으로-인정한-순위)

## 종합 순위

| 순⁠위 | 모⁠델 | 추⁠론 강⁠도 | 엔⁠진 | 추⁠가⁠<br>⁠기⁠능 | 통⁠과⁠<br>/ 123 | 총 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Claude**<br>**Opus 5.6** | high | Anthropic<br>Cloud | — | **123** | 15⁠분 | 67.7 ‡ | — |
| 🥈 | **GPT‑6.2**<br>**Sol** | high | OpenAI<br>Cloud | — | **123** | 20⁠분 | 25.4 ‡ | — |
| 🥉 | **Claude**<br>**Sonnet 5.6** | xhigh | Anthropic<br>Cloud | — | **123** | 21⁠분 | 136.2 ‡ | — |
| 4 | **Claude**<br>**Opus 5.6** | medium | Anthropic<br>Cloud | — | **122** | 13⁠분 | 63.7 ‡ | — |
| 5 | **GPT‑6.1**<br>**Terra** | xhigh | OpenAI<br>Cloud | — | **121** | 24⁠분 | 30.7 ‡ | — |
| 6 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | **121** | 5⁠시⁠간<br>29⁠분 | 46.1 | 39.2 GiB<br>(7.7%) |
| 7 | **GPT‑6.2**<br>**Sol** | medium | OpenAI<br>Cloud | — | **120** | 15⁠분 | 26.2 ‡ | — |
| 8 | **Mistral**<br>**5 Nano**<br>MXFP4 | max | llama.cpp | — | **120** | 8⁠시⁠간<br>58⁠분 | 78.6 | 67.8 GiB<br>(13.2%) |
| 9 | **Claude**<br>**Haiku 5.5** | high | Anthropic<br>Cloud | — | **119** | 42⁠분 | 179.7 ‡ | — |
| 10 | **Claude**<br>**Haiku 5.5** | xhigh | Anthropic<br>Cloud | — | **119** | 59⁠분 | 194.2 ‡ | — |
| 11 | **Muse**<br>**Glimmer 1.5**<br>INT4 · KV 4bit | xhigh | muse‑<br>inference | DFlash | **119** | 2⁠시⁠간<br>43⁠분 | 108.3 ‡ | 19.4 GiB<br>(3.8%) |
| 12 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | DFlash | **119** | 5⁠시⁠간<br>1⁠분 | 79.9 | 40.9 GiB<br>(8.0%) |
| 13 | **Claude**<br>**Sonnet 5.6** | high | Anthropic<br>Cloud | — | **118** | 14⁠분 | 116.6 ‡ | — |
| 14 | **Claude**<br>**Haiku 5.5** | medium | Anthropic<br>Cloud | — | **118** | 34⁠분 | 198.4 ‡ | — |
| 15 | **DeepSeek**<br>**V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | **118** | 7⁠시⁠간<br>58⁠분 | 44.4 | 271.3 GiB<br>(53.0%) |
| 16 | **Claude**<br>**Sonnet 5.6** | medium | Anthropic<br>Cloud | — | **115** | 11⁠분 | 103.5 ‡ | — |
| 17 | **GPT‑6.1**<br>**Terra** | medium | OpenAI<br>Cloud | — | **115** | 13⁠분 | 28.5 ‡ | — |
| 18 | **GPT‑6.1**<br>**Terra** | high | OpenAI<br>Cloud | — | **114** | 16⁠분 | 31.5 ‡ | — |
| 19 | **Mistral**<br>**5 Flash**<br>MXFP4 | max | llama.cpp | — | **114** | 11⁠시⁠간<br>36⁠분 | 31.3 | 238.4 GiB<br>(46.6%) |
| 20 | **Qwen3.8**<br>**Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | **113** | 18⁠시⁠간<br>32⁠분 | 58.4 | 162.7 GiB<br>(31.8%) |
| 21 | **GPT‑6**<br>**Luna** | xhigh | OpenAI<br>Cloud | — | **107** | 1⁠시⁠간<br>4⁠분 | 39.8 ‡ | — |
| 22 | **GPT‑6**<br>**Luna** | high | OpenAI<br>Cloud | — | **103** | 33⁠분 | 38.1 ‡ | — |
| 23 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | llama.cpp | LoRA | **103** | 8⁠시⁠간<br>54⁠분 | 95.1 | 51.3 GiB<br>(10.0%) |
| 24 | **GPT‑6**<br>**Luna** | medium | OpenAI<br>Cloud | — | **99** | 25⁠분 | 37.9 ‡ | — |
| 25 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | Splash<br>1.8.1 | LoRA<br>DFlash | **91** | 1⁠시⁠간<br>16⁠분 | 361.8 | 15.8 GiB<br>(3.1%) |

통과 문항이 많은 순서이고, 같으면 총 소요시간이 짧은 쪽, 그다음은 tok/s가 빠른 쪽이 위입니다. 메모리는 서버 프로세스가 차지한 RSS와 전체 512 GiB 대비 비율입니다. 총 소요시간은 푼 문항의 응답 시간 합이며, 모델을 불러오는 시간과 수동으로 중단한 DeepSeek의 L5-23은 뺐습니다. 추론 강도는 모델에 보낸 설정값이며, 모델마다 이름과 의미가 달라 그대로 비교할 수는 없습니다. ‡는 출력 토큰 수를 전체 응답 시간으로 나눈 속도입니다. 클라우드 모델은 대기와 네트워크 시간, muse-inference는 입력 처리 시간이 포함돼 다른 로컬 구성의 생성 속도와 직접 비교할 수 없습니다.

## 모델별 점수표

영역 제목 아래 숫자는 문항 수입니다. 분류의 `14 (+1)`은 15문항 중 14문항 통과, 그 밖에 내용은 정답인데 형식만 틀린 답이 1개라는 뜻입니다. 인정 합계는 이를 통과로 더한 값이며, 순위는 통과 수 기준입니다.

| 순⁠위 | 구⁠성 | 추⁠론 강⁠도 | 코⁠딩⁠<br>53 | 추⁠론⁠<br>40 | 요⁠약⁠<br>15 | 분⁠류⁠<br>15 | 전⁠체⁠<br>123 | 인⁠정 합⁠계 |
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

## 코딩 순위

| 순⁠위 | 구⁠성 | 엔⁠진 | 통⁠과 / 53 | 소⁠요⁠시⁠간 |
| --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (medium) | Anthropic Cloud | **53** | 6⁠분 |
| 🥈 | GPT‑6.1 Terra (medium) | OpenAI Cloud | **53** | 6⁠분 |
| 🥉 | GPT‑6.2 Sol (medium) | OpenAI Cloud | **53** | 7⁠분 |
| 4 | Claude Opus 5.6 (high) | Anthropic Cloud | **53** | 7⁠분 |
| 5 | Claude Haiku 5.5 (medium) | Anthropic Cloud | **53** | 9⁠분 |
| 6 | Claude Sonnet 5.6 (xhigh) | Anthropic Cloud | **53** | 9⁠분 |
| 7 | GPT‑6.2 Sol (high) | OpenAI Cloud | **53** | 10⁠분 |
| 8 | GPT‑6.1 Terra (xhigh) | OpenAI Cloud | **53** | 10⁠분 |
| 9 | Claude Haiku 5.5 (high) | Anthropic Cloud | **53** | 11⁠분 |
| 10 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | **53** | 22⁠분 |
| 11 | Muse Glimmer 1.5 | llama.cpp | **53** | 2⁠시⁠간 45⁠분 |
| 12 | Mistral 5 Nano | llama.cpp | **53** | 4⁠시⁠간 59⁠분 |
| 13 | Mistral 5 Flash | llama.cpp | **53** | 6⁠시⁠간 45⁠분 |
| 14 | GPT‑6.1 Terra (high) | OpenAI Cloud | **52** | 7⁠분 |
| 15 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **52** | 6⁠시⁠간 16⁠분 |
| 16 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **51** | 1⁠시⁠간 29⁠분 |
| 17 | Claude Sonnet 5.6 (high) | Anthropic Cloud | **50** (+3) | 5⁠분 |
| 18 | GPT‑6 Luna (high) | OpenAI Cloud | **50** | 13⁠분 |
| 19 | GPT‑6 Luna (xhigh) | OpenAI Cloud | **50** | 23⁠분 |
| 20 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **50** | 1⁠시⁠간 37⁠분 |
| 21 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | **48** (+5) | 4⁠분 |
| 22 | GPT‑6 Luna (medium) | OpenAI Cloud | **48** | 11⁠분 |
| 23 | Qwen3.8 Flash Next | llama.cpp | **47** | 13⁠시⁠간 23⁠분 |
| 24 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **46** (+1) | 4⁠시⁠간 13⁠분 |
| 25 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **43** (+2) | 36⁠분 |

## 추론 순위

| 순⁠위 | 구⁠성 | 엔⁠진 | 통⁠과 / 40 | 소⁠요⁠시⁠간 |
| --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (high) | Anthropic Cloud | **40** | 6⁠분 |
| 🥈 | Claude Sonnet 5.6 (high) | Anthropic Cloud | **40** | 7⁠분 |
| 🥉 | GPT‑6.2 Sol (high) | OpenAI Cloud | **40** | 8⁠분 |
| 4 | Claude Sonnet 5.6 (xhigh) | Anthropic Cloud | **40** | 10⁠분 |
| 5 | GPT‑6.1 Terra (xhigh) | OpenAI Cloud | **40** | 11⁠분 |
| 6 | Claude Opus 5.6 (medium) | Anthropic Cloud | **39** | 5⁠분 |
| 7 | Muse Glimmer 1.5 | llama.cpp | **39** | 2⁠시⁠간 24⁠분 |
| 8 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **39** | 3⁠시⁠간 12⁠분 |
| 9 | Mistral 5 Nano | llama.cpp | **39** | 3⁠시⁠간 39⁠분 |
| 10 | Mistral 5 Flash | llama.cpp | **39** (+1) | 4⁠시⁠간 31⁠분 |
| 11 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | **38** | 5⁠분 |
| 12 | GPT‑6.2 Sol (medium) | OpenAI Cloud | **38** | 6⁠분 |
| 13 | Claude Haiku 5.5 (medium) | Anthropic Cloud | **38** (+1) | 23⁠분 |
| 14 | Claude Haiku 5.5 (high) | Anthropic Cloud | **38** (+1) | 28⁠분 |
| 15 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | **38** | 33⁠분 |
| 16 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **38** | 1⁠시⁠간 6⁠분 |
| 17 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **38** | 1⁠시⁠간 28⁠분 |
| 18 | Qwen3.8 Flash Next | llama.cpp | **37** | 4⁠시⁠간 46⁠분 |
| 19 | GPT‑6.1 Terra (high) | OpenAI Cloud | **34** | 6⁠분 |
| 20 | GPT‑6.1 Terra (medium) | OpenAI Cloud | **33** | 5⁠분 |
| 21 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **33** (+1) | 4⁠시⁠간 26⁠분 |
| 22 | GPT‑6 Luna (xhigh) | OpenAI Cloud | **32** | 36⁠분 |
| 23 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **28** (+1) | 36⁠분 |
| 24 | GPT‑6 Luna (high) | OpenAI Cloud | **27** | 15⁠분 |
| 25 | GPT‑6 Luna (medium) | OpenAI Cloud | **26** | 10⁠분 |

## 요약 순위

| 순⁠위 | 구⁠성 | 엔⁠진 | 통⁠과 / 15 | 소⁠요⁠시⁠간 |
| --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (medium) | Anthropic Cloud | **15** | 32⁠초 |
| 🥈 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | **15** | 33⁠초 |
| 🥉 | Claude Opus 5.6 (high) | Anthropic Cloud | **15** | 34⁠초 |
| 4 | Claude Sonnet 5.6 (high) | Anthropic Cloud | **15** | 39⁠초 |
| 5 | GPT‑6.1 Terra (medium) | OpenAI Cloud | **15** | 48⁠초 |
| 6 | GPT‑6.2 Sol (medium) | OpenAI Cloud | **15** | 48⁠초 |
| 7 | Claude Sonnet 5.6 (xhigh) | Anthropic Cloud | **15** | 53⁠초 |
| 8 | GPT‑6.2 Sol (high) | OpenAI Cloud | **15** | 58⁠초 |
| 9 | Claude Haiku 5.5 (medium) | Anthropic Cloud | **15** | 60⁠초 |
| 10 | GPT‑6.1 Terra (high) | OpenAI Cloud | **15** | 1⁠분 |
| 11 | Claude Haiku 5.5 (high) | Anthropic Cloud | **15** | 1⁠분 |
| 12 | GPT‑6.1 Terra (xhigh) | OpenAI Cloud | **15** | 1⁠분 |
| 13 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | **15** | 2⁠분 |
| 14 | GPT‑6 Luna (high) | OpenAI Cloud | **15** | 2⁠분 |
| 15 | GPT‑6 Luna (medium) | OpenAI Cloud | **15** | 2⁠분 |
| 16 | GPT‑6 Luna (xhigh) | OpenAI Cloud | **15** | 3⁠분 |
| 17 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **15** | 3⁠분 |
| 18 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **15** | 5⁠분 |
| 19 | Mistral 5 Nano | llama.cpp | **15** | 5⁠분 |
| 20 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **15** | 6⁠분 |
| 21 | Muse Glimmer 1.5 | llama.cpp | **15** | 8⁠분 |
| 22 | Qwen3.8 Flash Next | llama.cpp | **15** | 8⁠분 |
| 23 | Mistral 5 Flash | llama.cpp | **15** | 9⁠분 |
| 24 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **14** (+1) | 5⁠분 |
| 25 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **12** (+1) | 1⁠분 |

## 분류 순위

| 순⁠위 | 구⁠성 | 엔⁠진 | 통⁠과 / 15 | 소⁠요⁠시⁠간 |
| --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (medium) | Anthropic Cloud | **15** | 38⁠초 |
| 🥈 | Claude Opus 5.6 (high) | Anthropic Cloud | **15** | 42⁠초 |
| 🥉 | Claude Sonnet 5.6 (xhigh) | Anthropic Cloud | **15** | 1⁠분 |
| 4 | GPT‑6.2 Sol (high) | OpenAI Cloud | **15** | 1⁠분 |
| 5 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **15** | 5⁠분 |
| 6 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **15** | 7⁠분 |
| 7 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | **14** (+1) | 48⁠초 |
| 8 | GPT‑6.2 Sol (medium) | OpenAI Cloud | **14** (+1) | 49⁠초 |
| 9 | GPT‑6.1 Terra (medium) | OpenAI Cloud | **14** (+1) | 1⁠분 |
| 10 | Muse Glimmer 1.5 | llama.cpp | **14** | 12⁠분 |
| 11 | Qwen3.8 Flash Next | llama.cpp | **14** (+1) | 14⁠분 |
| 12 | Claude Sonnet 5.6 (high) | Anthropic Cloud | **13** | 56⁠초 |
| 13 | GPT‑6.1 Terra (high) | OpenAI Cloud | **13** (+2) | 1⁠분 |
| 14 | GPT‑6.1 Terra (xhigh) | OpenAI Cloud | **13** | 2⁠분 |
| 15 | Claude Haiku 5.5 (high) | Anthropic Cloud | **13** (+1) | 2⁠분 |
| 16 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | **13** (+1) | 3⁠분 |
| 17 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **13** (+1) | 8⁠분 |
| 18 | Mistral 5 Nano | llama.cpp | **13** (+1) | 16⁠분 |
| 19 | Claude Haiku 5.5 (medium) | Anthropic Cloud | **12** (+2) | 1⁠분 |
| 20 | GPT‑6 Luna (high) | OpenAI Cloud | **11** (+3) | 2⁠분 |
| 21 | GPT‑6 Luna (medium) | OpenAI Cloud | **10** (+3) | 2⁠분 |
| 22 | GPT‑6 Luna (xhigh) | OpenAI Cloud | **10** (+4) | 3⁠분 |
| 23 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **10** (+3) | 10⁠분 |
| 24 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **8** (+2) | 3⁠분 |
| 25 | Mistral 5 Flash | llama.cpp | **7** (+8) | 11⁠분 |

영역 순위는 그 영역의 통과 수가 많은 순이고, 같으면 그 영역 문항의 응답 시간이 짧은 쪽이 위입니다. `(+1)`은 내용은 정답인데 형식만 틀려 통과에서 빠진 답의 수입니다.

## 형식 오류를 정답으로 인정한 순위

내용은 정답과 같고 제출 형식만 틀린 답을 통과로 바꿔 다시 매긴 참고 순위입니다. 공식 순위는 종합 순위입니다.

| 순⁠위 | 모⁠델 | 추⁠론 강⁠도 | 엔⁠진 | 추⁠가⁠<br>⁠기⁠능 | 통⁠과⁠<br>/ 123 | 총 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Claude**<br>**Opus 5.6** | high | Anthropic<br>Cloud | — | **123** | 15⁠분 | 67.7 ‡ | — |
| 🥈 | **GPT‑6.2**<br>**Sol** | high | OpenAI<br>Cloud | — | **123** | 20⁠분 | 25.4 ‡ | — |
| 🥉 | **Claude**<br>**Sonnet 5.6** | xhigh | Anthropic<br>Cloud | — | **123** | 21⁠분 | 136.2 ‡ | — |
| 4 | **Mistral**<br>**5 Flash**<br>MXFP4 | max | llama.cpp | — | **123** | 11⁠시⁠간<br>36⁠분 | 31.3 | 238.4 GiB<br>(46.6%) |
| 5 | **Claude**<br>**Opus 5.6** | medium | Anthropic<br>Cloud | — | **122** | 13⁠분 | 63.7 ‡ | — |
| 6 | **Claude**<br>**Sonnet 5.6** | medium | Anthropic<br>Cloud | — | **121** | 11⁠분 | 103.5 ‡ | — |
| 7 | **Claude**<br>**Sonnet 5.6** | high | Anthropic<br>Cloud | — | **121** | 14⁠분 | 116.6 ‡ | — |
| 8 | **GPT‑6.2**<br>**Sol** | medium | OpenAI<br>Cloud | — | **121** | 15⁠분 | 26.2 ‡ | — |
| 9 | **GPT‑6.1**<br>**Terra** | xhigh | OpenAI<br>Cloud | — | **121** | 24⁠분 | 30.7 ‡ | — |
| 10 | **Claude**<br>**Haiku 5.5** | medium | Anthropic<br>Cloud | — | **121** | 34⁠분 | 198.4 ‡ | — |
| 11 | **Claude**<br>**Haiku 5.5** | high | Anthropic<br>Cloud | — | **121** | 42⁠분 | 179.7 ‡ | — |
| 12 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | **121** | 5⁠시⁠간<br>29⁠분 | 46.1 | 39.2 GiB<br>(7.7%) |
| 13 | **Mistral**<br>**5 Nano**<br>MXFP4 | max | llama.cpp | — | **121** | 8⁠시⁠간<br>58⁠분 | 78.6 | 67.8 GiB<br>(13.2%) |
| 14 | **Claude**<br>**Haiku 5.5** | xhigh | Anthropic<br>Cloud | — | **120** | 59⁠분 | 194.2 ‡ | — |
| 15 | **Muse**<br>**Glimmer 1.5**<br>INT4 · KV 4bit | xhigh | muse‑<br>inference | DFlash | **119** | 2⁠시⁠간<br>43⁠분 | 108.3 ‡ | 19.4 GiB<br>(3.8%) |
| 16 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | DFlash | **119** | 5⁠시⁠간<br>1⁠분 | 79.9 | 40.9 GiB<br>(8.0%) |
| 17 | **DeepSeek**<br>**V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | **119** | 7⁠시⁠간<br>58⁠분 | 44.4 | 271.3 GiB<br>(53.0%) |
| 18 | **GPT‑6.1**<br>**Terra** | medium | OpenAI<br>Cloud | — | **116** | 13⁠분 | 28.5 ‡ | — |
| 19 | **GPT‑6.1**<br>**Terra** | high | OpenAI<br>Cloud | — | **116** | 16⁠분 | 31.5 ‡ | — |
| 20 | **Qwen3.8**<br>**Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | **114** | 18⁠시⁠간<br>32⁠분 | 58.4 | 162.7 GiB<br>(31.8%) |
| 21 | **GPT‑6**<br>**Luna** | xhigh | OpenAI<br>Cloud | — | **111** | 1⁠시⁠간<br>4⁠분 | 39.8 ‡ | — |
| 22 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | llama.cpp | LoRA | **109** | 8⁠시⁠간<br>54⁠분 | 95.1 | 51.3 GiB<br>(10.0%) |
| 23 | **GPT‑6**<br>**Luna** | high | OpenAI<br>Cloud | — | **106** | 33⁠분 | 38.1 ‡ | — |
| 24 | **GPT‑6**<br>**Luna** | medium | OpenAI<br>Cloud | — | **102** | 25⁠분 | 37.9 ‡ | — |
| 25 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | Splash<br>1.8.1 | LoRA<br>DFlash | **97** | 1⁠시⁠간<br>16⁠분 | 361.8 | 15.8 GiB<br>(3.1%) |
