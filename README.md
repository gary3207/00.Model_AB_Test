한국어 · [English](README.en.md)

# 로컬 AI 모델 한국어 코딩·추론 시험

Mac Studio 한 대에서 돌린 오픈웨이트 모델이 한국어 문제 123개를 얼마나 맞히는지 비교합니다. 모델이 같아도 엔진, LoRA, DFlash 사용 여부에 따라 따로 측정합니다. 비교를 위해 클라우드 모델 Claude Opus 5.6, Claude Sonnet 5.6, Claude Haiku 5.5, GPT-6 Luna, GPT-6.1 Terra, GPT-6.2 Sol도 같은 문제로 측정했습니다.

## 시험 결과

**1위는 Claude Opus 5.6 (high), 123문항 중 123문항 통과입니다.** Claude Sonnet 5.6 (xhigh)도 같은 점수지만 총 소요시간이 더 길어 2위입니다. 이 Mac에서 돌린 오픈웨이트 모델 중에서는 Muse Glimmer 1.5 (121문항)이 1위, Mistral 5 Nano (120문항)이 2위입니다.

| 순⁠위 | 모⁠델 | 추⁠론 강⁠도 | 엔⁠진 | LoRA | DFlash | 통⁠과⁠<br>/ 푼 문⁠항 | 총 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Claude**<br>**Opus 5.6** | high | Anthropic<br>Cloud | — | — | **123** / 123 | 15⁠분 | 67.7 ‡ | — |
| 🥈 | **Claude**<br>**Sonnet 5.6** | xhigh | Anthropic<br>Cloud | — | — | **123** / 123 | 21⁠분 | 136.2 ‡ | — |
| 🥉 | **Claude**<br>**Opus 5.6** | medium | Anthropic<br>Cloud | — | — | **122** / 123 | 13⁠분 | 63.7 ‡ | — |
| 4 | **GPT‑6.1**<br>**Terra** | xhigh | OpenAI<br>Cloud | — | — | **121** / 123 | 24⁠분 | 30.7 ‡ | — |
| 5 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | — | **121** / 123 | 5⁠시⁠간<br>29⁠분 | 46.1 | 39.2 GiB<br>(7.7%) |
| 6 | **GPT‑6.2**<br>**Sol** | medium | OpenAI<br>Cloud | — | — | **120** / 123 | 15⁠분 | 26.2 ‡ | — |
| 7 | **Mistral**<br>**5 Nano**<br>MXFP4 | max | llama.cpp | — | — | **120** / 123 | 8⁠시⁠간<br>58⁠분 | 78.6 | 67.8 GiB<br>(13.2%) |
| 8 | **Claude**<br>**Haiku 5.5** | high | Anthropic<br>Cloud | — | — | **119** / 123 | 42⁠분 | 179.7 ‡ | — |
| 9 | **Claude**<br>**Haiku 5.5** | xhigh | Anthropic<br>Cloud | — | — | **119** / 123 | 59⁠분 | 194.2 ‡ | — |
| 10 | **Muse**<br>**Glimmer 1.5**<br>INT4 · KV 4bit | xhigh | muse‑inference | — | ✅ | **119** / 123 | 2⁠시⁠간<br>43⁠분 | 108.3 ‡ | 19.4 GiB<br>(3.8%) |
| 11 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | ✅ | **119** / 123 | 5⁠시⁠간<br>1⁠분 | 79.9 | 40.9 GiB<br>(8.0%) |
| 12 | **Claude**<br>**Sonnet 5.6** | high | Anthropic<br>Cloud | — | — | **118** / 123 | 14⁠분 | 116.6 ‡ | — |
| 13 | **Claude**<br>**Haiku 5.5** | medium | Anthropic<br>Cloud | — | — | **118** / 123 | 34⁠분 | 198.4 ‡ | — |
| 14 | **DeepSeek**<br>**V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | — | **118** / 123 | 7⁠시⁠간<br>58⁠분 | 44.4 | 271.3 GiB<br>(53.0%) |
| 15 | **Claude**<br>**Sonnet 5.6** | medium | Anthropic<br>Cloud | — | — | **115** / 123 | 11⁠분 | 103.5 ‡ | — |
| 16 | **GPT‑6.1**<br>**Terra** | medium | OpenAI<br>Cloud | — | — | **115** / 123 | 13⁠분 | 28.5 ‡ | — |
| 17 | **GPT‑6.1**<br>**Terra** | high | OpenAI<br>Cloud | — | — | **114** / 123 | 16⁠분 | 31.5 ‡ | — |
| 18 | **Mistral**<br>**5 Flash**<br>MXFP4 | max | llama.cpp | — | — | **114** / 123 | 11⁠시⁠간<br>36⁠분 | 31.3 | 238.4 GiB<br>(46.6%) |
| 19 | **Qwen3.8**<br>**Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | — | **113** / 123 | 18⁠시⁠간<br>32⁠분 | 58.4 | 162.7 GiB<br>(31.8%) |
| 20 | **GPT‑6**<br>**Luna** | xhigh | OpenAI<br>Cloud | — | — | **107** / 123 | 1⁠시⁠간<br>4⁠분 | 39.8 ‡ | — |
| 21 | **GPT‑6**<br>**Luna** | high | OpenAI<br>Cloud | — | — | **103** / 123 | 33⁠분 | 38.1 ‡ | — |
| 22 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | llama.cpp | ✅ | — | **103** / 123 | 8⁠시⁠간<br>54⁠분 | 95.1 | 51.3 GiB<br>(10.0%) |
| 23 | **GPT‑6**<br>**Luna** | medium | OpenAI<br>Cloud | — | — | **99** / 123 | 25⁠분 | 37.9 ‡ | — |
| 24 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | Splash<br>1.8.1 | ✅ | ✅ | **91** / 123 | 1⁠시⁠간<br>16⁠분 | 361.8 | 15.8 GiB<br>(3.1%) |

통과 문항이 많은 순서이고, 같으면 총 소요시간이 짧은 쪽, 그다음은 tok/s가 빠른 쪽이 위입니다. 메모리는 서버 프로세스가 차지한 RSS와 전체 512 GiB 대비 비율입니다. 총 소요시간은 푼 문항의 응답 시간 합이며, 모델을 불러오는 시간과 수동으로 중단한 DeepSeek의 L5-23은 뺐습니다. 추론 강도는 모델에 보낸 설정값이며, 모델마다 이름과 의미가 달라 그대로 비교할 수는 없습니다. ‡는 출력 토큰 수를 전체 응답 시간으로 나눈 속도입니다. 클라우드 모델은 대기와 네트워크 시간, muse-inference는 입력 처리 시간이 포함돼 다른 로컬 구성의 생성 속도와 직접 비교할 수 없습니다.

### 형식 오류를 정답으로 인정한 순위

내용은 정답과 같고 제출 형식만 틀린 답을 통과로 바꿔 다시 매긴 참고 순위입니다. 공식 순위는 위의 표입니다.

| 순⁠위 | 모⁠델 | 추⁠론 강⁠도 | 엔⁠진 | LoRA | DFlash | 통⁠과⁠<br>/ 푼 문⁠항 | 총 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Claude**<br>**Opus 5.6** | high | Anthropic<br>Cloud | — | — | **123** / 123 | 15⁠분 | 67.7 ‡ | — |
| 🥈 | **Claude**<br>**Sonnet 5.6** | xhigh | Anthropic<br>Cloud | — | — | **123** / 123 | 21⁠분 | 136.2 ‡ | — |
| 🥉 | **Mistral**<br>**5 Flash**<br>MXFP4 | max | llama.cpp | — | — | **123** / 123 | 11⁠시⁠간<br>36⁠분 | 31.3 | 238.4 GiB<br>(46.6%) |
| 4 | **Claude**<br>**Opus 5.6** | medium | Anthropic<br>Cloud | — | — | **122** / 123 | 13⁠분 | 63.7 ‡ | — |
| 5 | **Claude**<br>**Sonnet 5.6** | medium | Anthropic<br>Cloud | — | — | **121** / 123 | 11⁠분 | 103.5 ‡ | — |
| 6 | **Claude**<br>**Sonnet 5.6** | high | Anthropic<br>Cloud | — | — | **121** / 123 | 14⁠분 | 116.6 ‡ | — |
| 7 | **GPT‑6.2**<br>**Sol** | medium | OpenAI<br>Cloud | — | — | **121** / 123 | 15⁠분 | 26.2 ‡ | — |
| 8 | **GPT‑6.1**<br>**Terra** | xhigh | OpenAI<br>Cloud | — | — | **121** / 123 | 24⁠분 | 30.7 ‡ | — |
| 9 | **Claude**<br>**Haiku 5.5** | medium | Anthropic<br>Cloud | — | — | **121** / 123 | 34⁠분 | 198.4 ‡ | — |
| 10 | **Claude**<br>**Haiku 5.5** | high | Anthropic<br>Cloud | — | — | **121** / 123 | 42⁠분 | 179.7 ‡ | — |
| 11 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | — | **121** / 123 | 5⁠시⁠간<br>29⁠분 | 46.1 | 39.2 GiB<br>(7.7%) |
| 12 | **Mistral**<br>**5 Nano**<br>MXFP4 | max | llama.cpp | — | — | **121** / 123 | 8⁠시⁠간<br>58⁠분 | 78.6 | 67.8 GiB<br>(13.2%) |
| 13 | **Claude**<br>**Haiku 5.5** | xhigh | Anthropic<br>Cloud | — | — | **120** / 123 | 59⁠분 | 194.2 ‡ | — |
| 14 | **Muse**<br>**Glimmer 1.5**<br>INT4 · KV 4bit | xhigh | muse‑inference | — | ✅ | **119** / 123 | 2⁠시⁠간<br>43⁠분 | 108.3 ‡ | 19.4 GiB<br>(3.8%) |
| 15 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | ✅ | **119** / 123 | 5⁠시⁠간<br>1⁠분 | 79.9 | 40.9 GiB<br>(8.0%) |
| 16 | **DeepSeek**<br>**V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | — | **119** / 123 | 7⁠시⁠간<br>58⁠분 | 44.4 | 271.3 GiB<br>(53.0%) |
| 17 | **GPT‑6.1**<br>**Terra** | medium | OpenAI<br>Cloud | — | — | **116** / 123 | 13⁠분 | 28.5 ‡ | — |
| 18 | **GPT‑6.1**<br>**Terra** | high | OpenAI<br>Cloud | — | — | **116** / 123 | 16⁠분 | 31.5 ‡ | — |
| 19 | **Qwen3.8**<br>**Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | — | **114** / 123 | 18⁠시⁠간<br>32⁠분 | 58.4 | 162.7 GiB<br>(31.8%) |
| 20 | **GPT‑6**<br>**Luna** | xhigh | OpenAI<br>Cloud | — | — | **111** / 123 | 1⁠시⁠간<br>4⁠분 | 39.8 ‡ | — |
| 21 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | llama.cpp | ✅ | — | **109** / 123 | 8⁠시⁠간<br>54⁠분 | 95.1 | 51.3 GiB<br>(10.0%) |
| 22 | **GPT‑6**<br>**Luna** | high | OpenAI<br>Cloud | — | — | **106** / 123 | 33⁠분 | 38.1 ‡ | — |
| 23 | **GPT‑6**<br>**Luna** | medium | OpenAI<br>Cloud | — | — | **102** / 123 | 25⁠분 | 37.9 ‡ | — |
| 24 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | Splash<br>1.8.1 | ✅ | ✅ | **97** / 123 | 1⁠시⁠간<br>16⁠분 | 361.8 | 15.8 GiB<br>(3.1%) |

### 오픈웨이트 모델 순위

클라우드 모델을 빼고 이 Mac에서 직접 돌린 구성만 다시 매긴 순위입니다.

| 순⁠위 | 모⁠델 | 추⁠론 강⁠도 | 엔⁠진 | LoRA | DFlash | 통⁠과⁠<br>/ 푼 문⁠항 | 총 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | — | **121** / 123 | 5⁠시⁠간<br>29⁠분 | 46.1 | 39.2 GiB<br>(7.7%) |
| 🥈 | **Mistral**<br>**5 Nano**<br>MXFP4 | max | llama.cpp | — | — | **120** / 123 | 8⁠시⁠간<br>58⁠분 | 78.6 | 67.8 GiB<br>(13.2%) |
| 🥉 | **Muse**<br>**Glimmer 1.5**<br>INT4 · KV 4bit | xhigh | muse‑inference | — | ✅ | **119** / 123 | 2⁠시⁠간<br>43⁠분 | 108.3 ‡ | 19.4 GiB<br>(3.8%) |
| 4 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | ✅ | **119** / 123 | 5⁠시⁠간<br>1⁠분 | 79.9 | 40.9 GiB<br>(8.0%) |
| 5 | **DeepSeek**<br>**V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | — | **118** / 123 | 7⁠시⁠간<br>58⁠분 | 44.4 | 271.3 GiB<br>(53.0%) |
| 6 | **Mistral**<br>**5 Flash**<br>MXFP4 | max | llama.cpp | — | — | **114** / 123 | 11⁠시⁠간<br>36⁠분 | 31.3 | 238.4 GiB<br>(46.6%) |
| 7 | **Qwen3.8**<br>**Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | — | **113** / 123 | 18⁠시⁠간<br>32⁠분 | 58.4 | 162.7 GiB<br>(31.8%) |
| 8 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | llama.cpp | ✅ | — | **103** / 123 | 8⁠시⁠간<br>54⁠분 | 95.1 | 51.3 GiB<br>(10.0%) |
| 9 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | Splash<br>1.8.1 | ✅ | ✅ | **91** / 123 | 1⁠시⁠간<br>16⁠분 | 361.8 | 15.8 GiB<br>(3.1%) |

#### 형식 오류를 정답으로 인정한 오픈웨이트 순위

| 순⁠위 | 모⁠델 | 추⁠론 강⁠도 | 엔⁠진 | LoRA | DFlash | 통⁠과⁠<br>/ 푼 문⁠항 | 총 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Mistral**<br>**5 Flash**<br>MXFP4 | max | llama.cpp | — | — | **123** / 123 | 11⁠시⁠간<br>36⁠분 | 31.3 | 238.4 GiB<br>(46.6%) |
| 🥈 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | — | **121** / 123 | 5⁠시⁠간<br>29⁠분 | 46.1 | 39.2 GiB<br>(7.7%) |
| 🥉 | **Mistral**<br>**5 Nano**<br>MXFP4 | max | llama.cpp | — | — | **121** / 123 | 8⁠시⁠간<br>58⁠분 | 78.6 | 67.8 GiB<br>(13.2%) |
| 4 | **Muse**<br>**Glimmer 1.5**<br>INT4 · KV 4bit | xhigh | muse‑inference | — | ✅ | **119** / 123 | 2⁠시⁠간<br>43⁠분 | 108.3 ‡ | 19.4 GiB<br>(3.8%) |
| 5 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | ✅ | **119** / 123 | 5⁠시⁠간<br>1⁠분 | 79.9 | 40.9 GiB<br>(8.0%) |
| 6 | **DeepSeek**<br>**V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | — | **119** / 123 | 7⁠시⁠간<br>58⁠분 | 44.4 | 271.3 GiB<br>(53.0%) |
| 7 | **Qwen3.8**<br>**Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | — | **114** / 123 | 18⁠시⁠간<br>32⁠분 | 58.4 | 162.7 GiB<br>(31.8%) |
| 8 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | llama.cpp | ✅ | — | **109** / 123 | 8⁠시⁠간<br>54⁠분 | 95.1 | 51.3 GiB<br>(10.0%) |
| 9 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | Splash<br>1.8.1 | ✅ | ✅ | **97** / 123 | 1⁠시⁠간<br>16⁠분 | 361.8 | 15.8 GiB<br>(3.1%) |

### 실제 오답과 형식 오류

- **실제 오답:** 값이나 판정이 틀렸거나, 제출한 코드가 테스트를 통과하지 못했습니다. 형식과 내용이 모두 틀린 답도 여기에 넣었습니다.
- **형식 오류:** 내용은 정답과 같지만 JSON 문법, 배열 구조, 라벨 표기, 불필요한 설명 때문에 실패했습니다. 점수에서는 똑같이 실패입니다.
- **답 미완성:** 출력 한도를 다 쓰거나 수동으로 중단해 답이 없습니다.

| 순⁠위 | 구⁠성 | 엔⁠진 | 통⁠과 | 실⁠제 오⁠답 | 형⁠식 오⁠류 | 답 미⁠완⁠성 | 실⁠패 합⁠계 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (high) | Anthropic Cloud | 123/123 | 0 | 0 | 0 | **0** |
| 🥈 | Claude Sonnet 5.6 (xhigh) | Anthropic Cloud | 123/123 | 0 | 0 | 0 | **0** |
| 🥉 | Claude Opus 5.6 (medium) | Anthropic Cloud | 122/123 | 1 | 0 | 0 | **1** |
| 4 | GPT‑6.1 Terra (xhigh) | OpenAI Cloud | 121/123 | 2 | 0 | 0 | **2** |
| 5 | Muse Glimmer 1.5 | llama.cpp | 121/123 | 2 | 0 | 0 | **2** |
| 6 | GPT‑6.2 Sol | OpenAI Cloud | 120/123 | 2 | 1 | 0 | **3** |
| 7 | Mistral 5 Nano | llama.cpp | 120/123 | 1 | 1 | 1 | **3** |
| 8 | Claude Haiku 5.5 (high) | Anthropic Cloud | 119/123 | 1 | 2 | 1 | **4** |
| 9 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | 119/123 | 2 | 1 | 1 | **4** |
| 10 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | 119/123 | 4 | 0 | 0 | **4** |
| 11 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | 119/123 | 3 | 0 | 1 | **4** |
| 12 | Claude Sonnet 5.6 (high) | Anthropic Cloud | 118/123 | 2 | 3 | 0 | **5** |
| 13 | Claude Haiku 5.5 (medium) | Anthropic Cloud | 118/123 | 2 | 3 | 0 | **5** |
| 14 | DeepSeek V4.1 Flash 12.14 | llama.cpp | 118/123 | 2 | 1 | 2 | **5** |
| 15 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | 115/123 | 2 | 6 | 0 | **8** |
| 16 | GPT‑6.1 Terra (medium) | OpenAI Cloud | 115/123 | 7 | 1 | 0 | **8** |
| 17 | GPT‑6.1 Terra (high) | OpenAI Cloud | 114/123 | 7 | 2 | 0 | **9** |
| 18 | Mistral 5 Flash | llama.cpp | 114/123 | 0 | 9 | 0 | **9** |
| 19 | Qwen3.8 Flash Next | llama.cpp | 113/123 | 2 | 1 | 7 | **10** |
| 20 | GPT‑6 Luna (xhigh) | OpenAI Cloud | 107/123 | 12 | 4 | 0 | **16** |
| 21 | GPT‑6 Luna (high) | OpenAI Cloud | 103/123 | 17 | 3 | 0 | **20** |
| 22 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | 103/123 | 11 | 6 | 3 | **20** |
| 23 | GPT‑6 Luna (medium) | OpenAI Cloud | 99/123 | 21 | 3 | 0 | **24** |
| 24 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | 91/123 | 24 | 6 | 2 | **32** |

### 영역별 점수

모든 구성이 123문항을 풀었습니다.

영역 제목 아래 숫자는 문항 수입니다. 분류의 `14 (+1)`은 15문항 중 14문항 통과, 그 밖에 내용은 정답인데 형식만 틀린 답이 1개라는 뜻입니다. 인정 합계는 이를 통과로 더한 값이며, 순위는 통과 수 기준입니다.

| 순⁠위 | 구⁠성 | 추⁠론 강⁠도 | 코⁠딩⁠<br>53 | 추⁠론⁠<br>40 | 요⁠약⁠<br>15 | 분⁠류⁠<br>15 | 전⁠체⁠<br>123 | 인⁠정 합⁠계 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 | high | 53 | 40 | 15 | 15 | **123** | 123 |
| 🥈 | Claude Sonnet 5.6 | xhigh | 53 | 40 | 15 | 15 | **123** | 123 |
| 🥉 | Claude Opus 5.6 | medium | 53 | 39 | 15 | 15 | **122** | 122 |
| 4 | GPT‑6.1 Terra | xhigh | 53 | 40 | 15 | 13 | **121** | 121 |
| 5 | Muse Glimmer 1.5 | xhigh | 53 | 39 | 15 | 14 | **121** | 121 |
| 6 | GPT‑6.2 Sol | medium | 53 | 38 | 15 | 14 (+1) | **120** | 121 |
| 7 | Mistral 5 Nano | max | 53 | 39 | 15 | 13 (+1) | **120** | 121 |
| 8 | Claude Haiku 5.5 | high | 53 | 38 (+1) | 15 | 13 (+1) | **119** | 121 |
| 9 | Claude Haiku 5.5 | xhigh | 53 | 38 | 15 | 13 (+1) | **119** | 120 |
| 10 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | xhigh | 51 | 38 | 15 | 15 | **119** | 119 |
| 11 | Muse Glimmer 1.5<br>+ DFlash | xhigh | 50 | 39 | 15 | 15 | **119** | 119 |
| 12 | Claude Sonnet 5.6 | high | 50 (+3) | 40 | 15 | 13 | **118** | 121 |
| 13 | Claude Haiku 5.5 | medium | 53 | 38 (+1) | 15 | 12 (+2) | **118** | 121 |
| 14 | DeepSeek V4.1 Flash 12.14 | max | 52 | 38 | 15 | 13 (+1) | **118** | 119 |
| 15 | Claude Sonnet 5.6 | medium | 48 (+5) | 38 | 15 | 14 (+1) | **115** | 121 |
| 16 | GPT‑6.1 Terra | medium | 53 | 33 | 15 | 14 (+1) | **115** | 116 |
| 17 | GPT‑6.1 Terra | high | 52 | 34 | 15 | 13 (+2) | **114** | 116 |
| 18 | Mistral 5 Flash | max | 53 | 39 (+1) | 15 | 7 (+8) | **114** | 123 |
| 19 | Qwen3.8 Flash Next | xhigh | 47 | 37 | 15 | 14 (+1) | **113** | 114 |
| 20 | GPT‑6 Luna | xhigh | 50 | 32 | 15 | 10 (+4) | **107** | 111 |
| 21 | GPT‑6 Luna | high | 50 | 27 | 15 | 11 (+3) | **103** | 106 |
| 22 | Qwen4 35B A3B<br>+ LoRA | xhigh | 46 (+1) | 33 (+1) | 14 (+1) | 10 (+3) | **103** | 109 |
| 23 | GPT‑6 Luna | medium | 48 | 26 | 15 | 10 (+3) | **99** | 102 |
| 24 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | xhigh | 43 (+2) | 28 (+1) | 12 (+1) | 8 (+2) | **91** | 97 |

### 자세히 보기

- [문항별 결과](RESULTS.md#문항별-결과): 123문항의 내용과 구성별 통과 여부
- [틀린 이유](RESULTS.md#틀린-이유): 틀린 문항마다 확인한 원인
- [속도와 메모리](RESULTS.md#속도와-메모리): 엔진 버전, 문맥 길이, 출력 한도, 메모리 실측
- [난이도별 점수](RESULTS.md#난이도별-점수): 쉬운 문제부터 어려운 문제까지의 통과 수

## 시험 내용

| 난⁠이⁠도 | 코⁠딩 | 추⁠론 | 요⁠약 | 분⁠류 | 합⁠계 |
| --- | --- | --- | --- | --- | --- |
| L1 · 하 | 7 | 5 | 3 | 3 | 18 |
| L2 · 중⁠하 | 8 | 6 | 3 | 3 | 20 |
| L3 · 중 | 10 | 8 | 3 | 3 | 24 |
| L4 · 중⁠상 | 9 | 8 | 3 | 3 | 23 |
| L5 · 상 | 19 | 13 | 3 | 3 | 38 |
| **⁠합⁠계⁠** | **53** | **40** | **15** | **15** | **123** |

- **코딩:** Python 표준 라이브러리만으로 함수를 작성하거나 버그를 고칩니다. 공개 예시와 비공개 테스트를 모두 통과해야 합니다.
- **추론:** 코드, SQL, 동시 실행, 게임, 최적화 문제의 답을 구합니다.
- **요약:** 대화나 기록에서 확정된 사실만 골라 정해진 항목에 채웁니다.
- **분류:** 우선순위가 있는 규칙을 차례로 적용해 판정합니다.

추론·요약·분류는 정답 JSON과 값과 형식이 모두 같아야 통과입니다. 내용이 맞아도 설명을 덧붙이거나 형식을 어기면 실패입니다.

## 측정 방법

- **장비:** Mac Studio M5 Ultra, 통합 메모리 512 GiB
- **풀이:** 문항마다 새 대화에서 도구 없이 한 번만 풉니다. 로컬 모델은 temperature 0, seed 42입니다.
- **클라우드 모델:** Claude Opus 5.6, Sonnet 5.6, Haiku 5.5는 Anthropic 구독, GPT-6 Luna, GPT-6.1 Terra, GPT-6.2 Sol은 OpenAI 구독으로 호출했습니다. temperature와 seed는 지정하지 않았고, 구독 호출에 필요한 한 줄짜리 기본 시스템 문구가 함께 들어갔습니다. 측정 요청에는 정답이나 채점 테스트를 넣지 않았습니다.
- **합산:** 문항을 나눠 실행한 구성은 겹치는 문항 없이 결과를 더했습니다.
- **해석:** 한 번씩만 풀었으므로 1~2문항 차이는 우연일 수 있습니다. 구성마다 출력 한도와 문맥 길이도 조금씩 다릅니다.

문제 원문, 정답, 채점 테스트, 모델 응답은 공개하지 않습니다. 공개된 문제가 모델 학습에 섞이면 이후 비교를 믿을 수 없기 때문입니다.

마지막 갱신: 2026-12-25
