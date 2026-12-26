한국어 · [English](open-weight.en.md)

# Open Weight 순위

[← 메인](../README.md) · **Open Weight 순위** · [전체 순위 (클라우드 포함)](overall.md) · [난이도·속도·메모리](performance.md) · [문항별 결과](questions.md) · [틀린 이유](failures.md) · [시험 내용과 측정 방법](method.md)

클라우드 모델을 빼고 이 Mac에서 직접 돌린 구성만 매긴 순위입니다.

순위는 **완전 정답 수 → 형식만 틀린 정답 수 → 소요시간(짧은 순) → tok/s(빠른 순)**입니다. `(+9)`는 내용은 정답인데 제출 형식만 틀린 답이 9개라는 뜻이며, 통과 수에는 들어가지 않습니다. 영역 순위는 그 영역의 정답 수와 소요시간으로 매깁니다.

[종합 순위](#종합-순위) · [모델별 점수표](#모델별-점수표) · [코딩 순위](#코딩-순위) · [추론 순위](#추론-순위) · [요약 순위](#요약-순위) · [분류 순위](#분류-순위)

## 종합 순위

| 순⁠위 | 모⁠델 | 추⁠론 강⁠도 | 엔⁠진 | 추⁠가⁠<br>⁠기⁠능 | 통⁠과⁠<br>/ 123 | 총 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | **121** | 5⁠시⁠간<br>29⁠분 | 46.1 | 39.2 GiB<br>(7.7%) |
| 🥈 | **Mistral**<br>**5 Nano**<br>MXFP4 | max | llama.cpp | — | **120** (+1) | 8⁠시⁠간<br>58⁠분 | 78.6 | 67.8 GiB<br>(13.2%) |
| 🥉 | **Muse**<br>**Glimmer 1.5**<br>INT4 · KV 4bit | xhigh | muse‑<br>inference | DFlash | **119** | 2⁠시⁠간<br>43⁠분 | 108.3 ‡ | 19.4 GiB<br>(3.8%) |
| 4 | **Muse**<br>**Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | DFlash | **119** | 5⁠시⁠간<br>1⁠분 | 79.9 | 40.9 GiB<br>(8.0%) |
| 5 | **DeepSeek**<br>**V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | **118** (+1) | 7⁠시⁠간<br>58⁠분 | 44.4 | 271.3 GiB<br>(53.0%) |
| 6 | **Mistral**<br>**5 Flash**<br>MXFP4 | max | llama.cpp | — | **114** (+9) | 11⁠시⁠간<br>36⁠분 | 31.3 | 238.4 GiB<br>(46.6%) |
| 7 | **Qwen3.8**<br>**Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | **113** (+1) | 18⁠시⁠간<br>32⁠분 | 58.4 | 162.7 GiB<br>(31.8%) |
| 8 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | llama.cpp | LoRA | **103** (+6) | 8⁠시⁠간<br>54⁠분 | 95.1 | 51.3 GiB<br>(10.0%) |
| 9 | **Qwen4**<br>**35B A3B**<br>Q4_K_M | xhigh | Splash<br>1.8.1 | LoRA<br>DFlash | **91** (+6) | 1⁠시⁠간<br>16⁠분 | 361.8 | 15.8 GiB<br>(3.1%) |

메모리는 서버 프로세스가 차지한 RSS와 전체 512 GiB 대비 비율입니다. 총 소요시간은 푼 문항의 응답 시간 합이며, 모델을 불러오는 시간과 수동으로 중단한 DeepSeek의 L5-23은 뺐습니다. 추론 강도는 모델에 보낸 설정값이며, 모델마다 이름과 의미가 달라 그대로 비교할 수는 없습니다. ‡는 출력 토큰 수를 전체 응답 시간으로 나눈 속도입니다. 클라우드 모델은 대기와 네트워크 시간, muse-inference는 입력 처리 시간이 포함돼 다른 로컬 구성의 생성 속도와 직접 비교할 수 없습니다.

## 모델별 점수표

영역 제목 아래 숫자는 문항 수입니다.

| 순⁠위 | 구⁠성 | 추⁠론 강⁠도 | 코⁠딩⁠<br>53 | 추⁠론⁠<br>40 | 요⁠약⁠<br>15 | 분⁠류⁠<br>15 | 전⁠체⁠<br>123 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5 | xhigh | 53 | 39 | 15 | 14 | **121** | 46.1 |
| 🥈 | Mistral 5 Nano | max | 53 | 39 | 15 | 13 (+1) | **120** (+1) | 78.6 |
| 🥉 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | xhigh | 51 | 38 | 15 | 15 | **119** | 108.3 ‡ |
| 4 | Muse Glimmer 1.5<br>+ DFlash | xhigh | 50 | 39 | 15 | 15 | **119** | 79.9 |
| 5 | DeepSeek V4.1 Flash 12.14 | max | 52 | 38 | 15 | 13 (+1) | **118** (+1) | 44.4 |
| 6 | Mistral 5 Flash | max | 53 | 39 (+1) | 15 | 7 (+8) | **114** (+9) | 31.3 |
| 7 | Qwen3.8 Flash Next | xhigh | 47 | 37 | 15 | 14 (+1) | **113** (+1) | 58.4 |
| 8 | Qwen4 35B A3B<br>+ LoRA | xhigh | 46 (+1) | 33 (+1) | 14 (+1) | 10 (+3) | **103** (+6) | 95.1 |
| 9 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | xhigh | 43 (+2) | 28 (+1) | 12 (+1) | 8 (+2) | **91** (+6) | 361.8 |

## 코딩 순위

| 순⁠위 | 구⁠성 | 엔⁠진 | 통⁠과 / 53 | 소⁠요⁠시⁠간 | tok/s |
| --- | --- | --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5 | llama.cpp | **53** | 2⁠시⁠간 45⁠분 | 46.0 |
| 🥈 | Mistral 5 Nano | llama.cpp | **53** | 4⁠시⁠간 59⁠분 | 77.5 |
| 🥉 | Mistral 5 Flash | llama.cpp | **53** | 6⁠시⁠간 45⁠분 | 31.0 |
| 4 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **52** | 6⁠시⁠간 16⁠분 | 44.4 |
| 5 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **51** | 1⁠시⁠간 29⁠분 | 92.7 ‡ |
| 6 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **50** | 1⁠시⁠간 37⁠분 | 75.5 |
| 7 | Qwen3.8 Flash Next | llama.cpp | **47** | 13⁠시⁠간 23⁠분 | 57.8 |
| 8 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **46** (+1) | 4⁠시⁠간 13⁠분 | 95.0 |
| 9 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **43** (+2) | 36⁠분 | 375.1 |

## 추론 순위

| 순⁠위 | 구⁠성 | 엔⁠진 | 통⁠과 / 40 | 소⁠요⁠시⁠간 | tok/s |
| --- | --- | --- | --- | --- | --- |
| 🥇 | Mistral 5 Flash | llama.cpp | **39** (+1) | 4⁠시⁠간 31⁠분 | 31.2 |
| 🥈 | Muse Glimmer 1.5 | llama.cpp | **39** | 2⁠시⁠간 24⁠분 | 46.1 |
| 🥉 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **39** | 3⁠시⁠간 12⁠분 | 83.0 |
| 4 | Mistral 5 Nano | llama.cpp | **39** | 3⁠시⁠간 39⁠분 | 78.6 |
| 5 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **38** | 1⁠시⁠간 6⁠분 | 119.6 ‡ |
| 6 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **38** | 1⁠시⁠간 28⁠분 | 44.3 |
| 7 | Qwen3.8 Flash Next | llama.cpp | **37** | 4⁠시⁠간 46⁠분 | 58.7 |
| 8 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **33** (+1) | 4⁠시⁠간 26⁠분 | 95.2 |
| 9 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **28** (+1) | 36⁠분 | 317.3 |

## 요약 순위

| 순⁠위 | 구⁠성 | 엔⁠진 | 통⁠과 / 15 | 소⁠요⁠시⁠간 | tok/s |
| --- | --- | --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **15** | 3⁠분 | 118.8 ‡ |
| 🥈 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **15** | 5⁠분 | 82.6 |
| 🥉 | Mistral 5 Nano | llama.cpp | **15** | 5⁠분 | 79.9 |
| 4 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **15** | 6⁠분 | 44.6 |
| 5 | Muse Glimmer 1.5 | llama.cpp | **15** | 8⁠분 | 46.2 |
| 6 | Qwen3.8 Flash Next | llama.cpp | **15** | 8⁠분 | 58.3 |
| 7 | Mistral 5 Flash | llama.cpp | **15** | 9⁠분 | 31.6 |
| 8 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **14** (+1) | 5⁠분 | 95.1 |
| 9 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **12** (+1) | 1⁠분 | 361.4 |

## 분류 순위

| 순⁠위 | 구⁠성 | 엔⁠진 | 통⁠과 / 15 | 소⁠요⁠시⁠간 | tok/s |
| --- | --- | --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | **15** | 5⁠분 | 114.4 ‡ |
| 🥈 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | **15** | 7⁠분 | 81.5 |
| 🥉 | Qwen3.8 Flash Next | llama.cpp | **14** (+1) | 14⁠분 | 58.4 |
| 4 | Muse Glimmer 1.5 | llama.cpp | **14** | 12⁠분 | 46.3 |
| 5 | DeepSeek V4.1 Flash 12.14 | llama.cpp | **13** (+1) | 8⁠분 | 44.7 |
| 6 | Mistral 5 Nano | llama.cpp | **13** (+1) | 16⁠분 | 79.1 |
| 7 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | **10** (+3) | 10⁠분 | 95.2 |
| 8 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | **8** (+2) | 3⁠분 | 316.9 |
| 9 | Mistral 5 Flash | llama.cpp | **7** (+8) | 11⁠분 | 31.6 |
