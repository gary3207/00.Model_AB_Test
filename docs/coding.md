한국어 · [English](coding.en.md)

# 코딩 순위

[← 메인](../README.md) · [Open Weight 순위](open-weight.md) · [전체 순위 (클라우드 포함)](overall.md) · **코딩 순위** · [추론 순위](reasoning.md) · [요약 순위](summary.md) · [분류 순위](classification.md) · [모델별 상세](models.md) · [난이도·속도·메모리](performance.md) · [v4.3 회차별 점수](../ROUND_RESULTS.md) · [시험 내용과 측정 방법](method.md)

점수는 **3회 평균 통과 문항 수**이고, 순위는 **평균 통과 수 → 형식만 틀린 정답의 평균 수 → 소요시간(짧은 순) → tok/s(빠른 순)**입니다. `(+1.3)`은 내용은 정답인데 제출 형식만 틀린 답이 회차당 평균 1.3개라는 뜻입니다. 통과 수에는 넣지 않습니다.

이름 아래 **v4.3** 표시가 있는 구성은 v4.3에서 문구가 바뀐 59문항을 새로 풀고, 문구가 같은 111문항은 v4.2 결과를 그대로 쓴 점수입니다. 표시가 없는 구성은 v4.2 점수라 조건이 조금 다릅니다. 이 페이지의 점수, 시간, 토큰은 이 영역 문항만 센 값입니다.

## Open Weight 순위

### 점수

| 순⁠위 | 구⁠성 | 추⁠론 강⁠도 | 평⁠균 통⁠과 / 60 | 1⁠회 | 2⁠회 | 3⁠회 | 다⁠수⁠결 | 만⁠장⁠일⁠치 (3/3) | 형⁠식⁠만 틀⁠림 | 실⁠제 오⁠답 | 답 미⁠완⁠성 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | xhigh | **58.7** | 58 | 60 | 58 | 60 | 56 | 0 | 4 | 0 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **58.0** | 58 | 58 | 58 | 60 | 54 | 0 | 3 | 3 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | xhigh | **49.3** (+0.3) | 48 | 51 | 49 | 53 | 36 | 1 | 30 | 1 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | xhigh | **47.7** (+0.7) | 49 | 47 | 47 | 52 | 32 | 2 | 35 | 0 |

형식만 틀림·실제 오답·답 미완성은 3회를 더한 횟수입니다.

### 소요시간과 속도

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 1⁠회 | 2⁠회 | 3⁠회 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 가⁠장 긴 문⁠항 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 8⁠시⁠간 4⁠분 | 2⁠시⁠간 39⁠분 | 2⁠시⁠간 41⁠분 | 2⁠시⁠간 44⁠분 | 2⁠분 41⁠초 | 1⁠분 19⁠초 | 12⁠분 42⁠초<br>(L6-06) | 64.3 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 8⁠시⁠간 52⁠분 | 2⁠시⁠간 52⁠분 | 2⁠시⁠간 56⁠분 | 3⁠시⁠간 4⁠분 | 2⁠분 57⁠초 | 1⁠분 23⁠초 | 16⁠분 8⁠초<br>(L6-03) | 65.0 ‡ |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 4⁠시⁠간 50⁠분 | 1⁠시⁠간 27⁠분 | 1⁠시⁠간 39⁠분 | 1⁠시⁠간 44⁠분 | 1⁠분 37⁠초 | 17.2⁠초 | 18⁠분 6⁠초<br>(L5-26) | 308.3 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 15⁠시⁠간 6⁠분 | 4⁠시⁠간 54⁠분 | 5⁠시⁠간 15⁠분 | 4⁠시⁠간 57⁠분 | 5⁠분 2⁠초 | 1⁠분 9⁠초 | 69⁠분 46⁠초<br>(L5-26) | 94.6 |

### 출력 토큰

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 최⁠대 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 1,775,019 | 9,861 | 5,140 | 47,672 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 1,922,084 | 10,678 | 5,457 | 56,001 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 5,020,791 | 27,893 | 4,952 | 393,216 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 4,737,399 | 26,319 | 6,552 | 308,616 |

추론 과정까지 포함한 토큰 수입니다. 모델마다 토큰을 나누는 방식이 달라 글자 수와 비례하지 않습니다.

### 메모리

| 구⁠성 | 서⁠버 RSS 최⁠대 | 1⁠회 RSS | 2⁠회 RSS | 3⁠회 RSS | 시⁠스⁠템 wired 최⁠대 |
| --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 41.2 GiB (8.1%) | 41.0 | 41.2 | 41.2 | 43.2 GiB (8.4%) |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 19.6 GiB (3.8%) | 19.6 | 19.6 | 19.6 | 27.6 GiB (5.4%) |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 38.5 GiB (7.5%) | 36.5 | 38.5 | 37.1 | 71.9 GiB (14.0%) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 51.7 GiB (10.1%) | 51.4 | 51.7 | 51.6 | 42.5 GiB (8.3%) |

단위는 GiB이고 괄호는 512 GiB 대비 비율입니다. 30초마다 잰 값의 최댓값이며, 영역별로 나눌 수 없어 170문항 전체 실행 기준입니다. wired는 시스템 전체 값이라 RSS와 더하면 안 됩니다.

### 실행 설정

| 구⁠성 | 양⁠자⁠화 | 엔⁠진 | 추⁠론 강⁠도 | 문⁠맥 길⁠이 | 출⁠력 상⁠한 | KV 캐⁠시 | LoRA | DFlash | 메⁠모⁠리 한⁠도 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | UD-Q4_K_XL | llama.cpp b13494 | xhigh | 1,000,192 | 393,216 | 엔⁠진 기⁠본⁠값 | — | 사⁠용 | — |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | INT4 | muse‑inference 0.1.0rc7 | xhigh | 1,000,000 | 393,216 | q4_gs32_zpf16 | — | 사⁠용 | — |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | Q4_K_M | Splash 1.8.1 | xhigh | 1,000,000 | 393,216 | int8 | 사⁠용 | 사⁠용 | 72G |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | Q4_K_M | llama.cpp b13146 | xhigh | 524,288 | 393,216 | 엔⁠진 기⁠본⁠값 | 사⁠용 | — | — |

### 샘플링

| 구⁠성 | temperature | top_p | top_k | min_p | presence_penalty | repeat_penalty | seed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 1.0 | 0.95 | 64 | 0 | 0 | 1.0 | 42/43/44 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 1.0 | 0.95 | 64 | 0 | 0 | 1.0 | 42/43/44 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 1.0 | 0.95 | 20 | 0 | 0 | 1.0 | 42/43/44 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 1.0 | 0.95 | 20 | 0 | 0 | 1.0 | 42/43/44 |

모델 파일 출처와 리비전, 서버 실행 인자는 구성 이름을 눌러 모델 상세 페이지에서 볼 수 있습니다.

### 난이도별 평균 통과

통과 문항 수의 3회 평균입니다. 난이도 아래 숫자는 문항 수이며 L1이 가장 쉽고 L6이 가장 어렵습니다.

| 구⁠성 | L1 · 하⁠<br>7 | L2 · 중⁠하⁠<br>8 | L3 · 중⁠<br>10 | L4 · 중⁠상⁠<br>9 | L5 · 상⁠<br>19 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>60 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 18.0 | 6.7 | 58.7 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 7.0 | 8.0 | 9.3 | 9.0 | 18.3 | 6.3 | 58.0 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 7.0 | 7.7 | 8.3 | 7.7 | 13.7 (+0.3) | 5.0 | 49.3 (+0.3) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 7.0 | 7.3 | 10.0 | 7.0 | 13.0 | 3.3 (+0.7) | 47.7 (+0.7) |

### 난이도별 다수결 통과

3회 중 2회 이상 맞힌 문항 수입니다.

| 구⁠성 | L1 · 하⁠<br>7 | L2 · 중⁠하⁠<br>8 | L3 · 중⁠<br>10 | L4 · 중⁠상⁠<br>9 | L5 · 상⁠<br>19 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>60 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 14 | 5 | 53 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 8 | 15 | 4 | 52 |

### 난이도별 만장일치 통과 (3/3)

3회 모두 맞힌 문항 수입니다. 평균보다 많이 낮으면 회차마다 결과가 흔들린다는 뜻입니다.

| 구⁠성 | L1 · 하⁠<br>7 | L2 · 중⁠하⁠<br>8 | L3 · 중⁠<br>10 | L4 · 중⁠상⁠<br>9 | L5 · 상⁠<br>19 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>60 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 16 | 6 | 56 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 7 | 8 | 8 | 9 | 17 | 5 | 54 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 7 | 7 | 5 | 5 | 9 | 3 | 36 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 7 | 6 | 10 | 4 | 5 | 0 | 32 |

## 전체 순위 (클라우드 포함)

### 점수

| 순⁠위 | 구⁠성 | 추⁠론 강⁠도 | 평⁠균 통⁠과 / 60 | 1⁠회 | 2⁠회 | 3⁠회 | 다⁠수⁠결 | 만⁠장⁠일⁠치 (3/3) | 형⁠식⁠만 틀⁠림 | 실⁠제 오⁠답 | 답 미⁠완⁠성 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | high | **60.0** | 60 | 60 | 60 | 60 | 60 | 0 | 0 | 0 |
| 🥈 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | medium | **60.0** | 60 | 60 | 60 | 60 | 60 | 0 | 0 | 0 |
| 🥉 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | xhigh | **60.0** | 60 | 60 | 60 | 60 | 60 | 0 | 0 | 0 |
| 4 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | medium | **60.0** | 60 | 60 | 60 | 60 | 60 | 0 | 0 | 0 |
| 5 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | high | **60.0** | 60 | 60 | 60 | 60 | 60 | 0 | 0 | 0 |
| 6 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | high | **60.0** | 60 | 60 | 60 | 60 | 60 | 0 | 0 | 0 |
| 7 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | xhigh | **60.0** | 60 | 60 | 60 | 60 | 60 | 0 | 0 | 0 |
| 8 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | medium | **59.7** | 60 | 60 | 59 | 60 | 59 | 0 | 1 | 0 |
| 9 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | medium | **59.7** | 59 | 60 | 60 | 60 | 59 | 0 | 1 | 0 |
| 10 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | xhigh | **59.7** | 60 | 60 | 59 | 60 | 59 | 0 | 1 | 0 |
| 11 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | xhigh | **59.7** | 60 | 60 | 59 | 60 | 59 | 0 | 1 | 0 |
| 12 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | xhigh | **59.7** | 59 | 60 | 60 | 60 | 59 | 0 | 1 | 0 |
| 13 | [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | medium | **59.3** (+0.7) | 59 | 59 | 60 | 60 | 58 | 2 | 0 | 0 |
| 14 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | high | **59.3** | 59 | 59 | 60 | 60 | 58 | 0 | 2 | 0 |
| 15 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | high | **59.3** | 60 | 58 | 60 | 60 | 58 | 0 | 2 | 0 |
| 16 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | xhigh | **58.7** | 58 | 60 | 58 | 60 | 56 | 0 | 4 | 0 |
| 17 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **58.0** | 58 | 58 | 58 | 60 | 54 | 0 | 3 | 3 |
| 18 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | xhigh | **57.7** | 57 | 58 | 58 | 58 | 56 | 0 | 7 | 0 |
| 19 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | xhigh | **57.3** (+2.7) | 58 | 58 | 56 | 59 | 54 | 8 | 0 | 0 |
| 20 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | high | **55.7** (+4.3) | 55 | 55 | 57 | 56 | 52 | 13 | 0 | 0 |
| 21 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | high | **53.7** | 51 | 54 | 56 | 57 | 45 | 0 | 19 | 0 |
| 22 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | medium | **50.0** (+9.3) | 48 | 52 | 50 | 51 | 42 | 28 | 2 | 0 |
| 23 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | xhigh | **49.3** (+0.3) | 48 | 51 | 49 | 53 | 36 | 1 | 30 | 1 |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | medium | **48.3** | 48 | 51 | 46 | 51 | 38 | 0 | 35 | 0 |
| 25 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | xhigh | **47.7** (+0.7) | 49 | 47 | 47 | 52 | 32 | 2 | 35 | 0 |

형식만 틀림·실제 오답·답 미완성은 3회를 더한 횟수입니다.

### 소요시간과 속도

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 1⁠회 | 2⁠회 | 3⁠회 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 가⁠장 긴 문⁠항 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 23⁠분 | 8⁠분 | 8⁠분 | 8⁠분 | 7.8⁠초 | 4.2⁠초 | 46.5⁠초<br>(L5-28) | 108.8 ‡ |
| 🥈 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 27⁠분 | 9⁠분 | 9⁠분 | 9⁠분 | 9.0⁠초 | 7.2⁠초 | 24.8⁠초<br>(L6-06) | 34.4 ‡ |
| 🥉 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 29⁠분 | 10⁠분 | 10⁠분 | 10⁠분 | 9.7⁠초 | 5.6⁠초 | 1⁠분 6⁠초<br>(L5-01) | 112.9 ‡ |
| 4 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 31⁠분 | 10⁠분 | 10⁠분 | 10⁠분 | 10.2⁠초 | 6.4⁠초 | 41.9⁠초<br>(L6-06) | 39.9 ‡ |
| 5 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 43⁠분 | 15⁠분 | 14⁠분 | 14⁠분 | 14.3⁠초 | 7.1⁠초 | 59.3⁠초<br>(L6-07) | 41.0 ‡ |
| 6 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 52⁠분 | 17⁠분 | 17⁠분 | 18⁠분 | 17.3⁠초 | 9.2⁠초 | 3⁠분 3⁠초<br>(L5-28) | 31.3 ‡ |
| 7 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 1⁠시⁠간 23⁠분 | 26⁠분 | 28⁠분 | 29⁠분 | 27.7⁠초 | 13.0⁠초 | 4⁠분 56⁠초<br>(L5-01) | 33.6 ‡ |
| 8 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 27⁠분 | 9⁠분 | 9⁠분 | 9⁠분 | 9.0⁠초 | 6.2⁠초 | 31.3⁠초<br>(L6-06) | 44.6 ‡ |
| 9 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 35⁠분 | 12⁠분 | 11⁠분 | 12⁠분 | 11.8⁠초 | 9.0⁠초 | 1⁠분 17⁠초<br>(L6-06) | 219.8 ‡ |
| 10 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 42⁠분 | 14⁠분 | 14⁠분 | 14⁠분 | 14.1⁠초 | 8.1⁠초 | 1⁠분 2⁠초<br>(L5-01) | 46.0 ‡ |
| 11 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 1⁠시⁠간 1⁠분 | 19⁠분 | 20⁠분 | 22⁠분 | 20.3⁠초 | 9.7⁠초 | 1⁠분 48⁠초<br>(L6-04) | 43.4 ‡ |
| 12 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 1⁠시⁠간 21⁠분 | 26⁠분 | 29⁠분 | 26⁠분 | 27.1⁠초 | 16.3⁠초 | 4⁠분 50⁠초<br>(L6-06) | 222.9 ‡ |
| 13 | [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 20⁠분 | 7⁠분 | 7⁠분 | 7⁠분 | 6.7⁠초 | 3.5⁠초 | 29.6⁠초<br>(L5-28) | 107.3 ‡ |
| 14 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 31⁠분 | 11⁠분 | 10⁠분 | 10⁠분 | 10.5⁠초 | 6.7⁠초 | 37.0⁠초<br>(L6-06) | 44.8 ‡ |
| 15 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 44⁠분 | 14⁠분 | 15⁠분 | 15⁠분 | 14.5⁠초 | 11.1⁠초 | 1⁠분 48⁠초<br>(L6-06) | 227.1 ‡ |
| 16 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 8⁠시⁠간 4⁠분 | 2⁠시⁠간 39⁠분 | 2⁠시⁠간 41⁠분 | 2⁠시⁠간 44⁠분 | 2⁠분 41⁠초 | 1⁠분 19⁠초 | 12⁠분 42⁠초<br>(L6-06) | 64.3 |
| 17 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 8⁠시⁠간 52⁠분 | 2⁠시⁠간 52⁠분 | 2⁠시⁠간 56⁠분 | 3⁠시⁠간 4⁠분 | 2⁠분 57⁠초 | 1⁠분 23⁠초 | 16⁠분 8⁠초<br>(L6-03) | 65.0 ‡ |
| 18 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 1⁠시⁠간 48⁠분 | 32⁠분 | 38⁠분 | 38⁠분 | 36.0⁠초 | 15.1⁠초 | 4⁠분 58⁠초<br>(L5-26) | 51.6 ‡ |
| 19 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 32⁠분 | 11⁠분 | 10⁠분 | 11⁠분 | 10.7⁠초 | 8.1⁠초 | 42.0⁠초<br>(L6-06) | 146.3 ‡ |
| 20 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 20⁠분 | 7⁠분 | 7⁠분 | 7⁠분 | 6.7⁠초 | 5.4⁠초 | 22.7⁠초<br>(L6-06) | 135.2 ‡ |
| 21 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 56⁠분 | 18⁠분 | 19⁠분 | 19⁠분 | 18.6⁠초 | 12.2⁠초 | 1⁠분 8⁠초<br>(L5-26) | 51.3 ‡ |
| 22 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 16⁠분 | 5⁠분 | 5⁠분 | 5⁠분 | 5.2⁠초 | 4.0⁠초 | 16.9⁠초<br>(L6-06) | 128.8 ‡ |
| 23 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 4⁠시⁠간 50⁠분 | 1⁠시⁠간 27⁠분 | 1⁠시⁠간 39⁠분 | 1⁠시⁠간 44⁠분 | 1⁠분 37⁠초 | 17.2⁠초 | 18⁠분 6⁠초<br>(L5-26) | 308.3 |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 41⁠분 | 14⁠분 | 14⁠분 | 14⁠분 | 13.8⁠초 | 9.5⁠초 | 50.0⁠초<br>(L6-04) | 48.6 ‡ |
| 25 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 15⁠시⁠간 6⁠분 | 4⁠시⁠간 54⁠분 | 5⁠시⁠간 15⁠분 | 4⁠시⁠간 57⁠분 | 5⁠분 2⁠초 | 1⁠분 9⁠초 | 69⁠분 46⁠초<br>(L5-26) | 94.6 |

### 출력 토큰

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 최⁠대 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 155,739 | 865 | 468 | 4,741 |
| 🥈 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 60,815 | 338 | 240 | 1,138 |
| 🥉 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 197,991 | 1,100 | 640 | 7,456 |
| 4 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 79,043 | 439 | 244 | 2,038 |
| 5 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 117,291 | 652 | 288 | 2,896 |
| 6 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 103,799 | 577 | 286 | 3,766 |
| 7 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 171,165 | 951 | 396 | 7,663 |
| 8 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 77,091 | 428 | 266 | 1,689 |
| 9 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 464,626 | 2,581 | 1,980 | 17,754 |
| 10 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 123,080 | 684 | 363 | 3,314 |
| 11 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 168,735 | 937 | 370 | 5,338 |
| 12 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 1,100,982 | 6,117 | 3,664 | 68,720 |
| 13 | [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 131,970 | 733 | 400 | 3,165 |
| 14 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 89,217 | 496 | 288 | 1,989 |
| 15 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 594,427 | 3,302 | 2,492 | 25,162 |
| 16 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 1,775,019 | 9,861 | 5,140 | 47,672 |
| 17 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 1,922,084 | 10,678 | 5,457 | 56,001 |
| 18 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 342,008 | 1,900 | 764 | 16,504 |
| 19 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 282,258 | 1,568 | 1,179 | 6,550 |
| 20 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 166,118 | 923 | 728 | 3,530 |
| 21 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 168,521 | 936 | 599 | 3,722 |
| 22 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 125,790 | 699 | 519 | 2,597 |
| 23 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 5,020,791 | 27,893 | 4,952 | 393,216 |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 123,350 | 685 | 393 | 2,724 |
| 25 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 4,737,399 | 26,319 | 6,552 | 308,616 |

추론 과정까지 포함한 토큰 수입니다. 모델마다 토큰을 나누는 방식이 달라 글자 수와 비례하지 않습니다.

### 난이도별 평균 통과

통과 문항 수의 3회 평균입니다. 난이도 아래 숫자는 문항 수이며 L1이 가장 쉽고 L6이 가장 어렵습니다.

| 구⁠성 | L1 · 하⁠<br>7 | L2 · 중⁠하⁠<br>8 | L3 · 중⁠<br>10 | L4 · 중⁠상⁠<br>9 | L5 · 상⁠<br>19 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>60 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 19.0 | 7.0 | 60.0 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 19.0 | 7.0 | 60.0 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 19.0 | 7.0 | 60.0 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 19.0 | 7.0 | 60.0 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 19.0 | 7.0 | 60.0 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 19.0 | 7.0 | 60.0 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 19.0 | 7.0 | 60.0 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 18.7 | 7.0 | 59.7 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 18.7 | 7.0 | 59.7 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 8.7 | 19.0 | 7.0 | 59.7 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 18.7 | 7.0 | 59.7 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 19.0 | 6.7 | 59.7 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 18.3 (+0.7) | 7.0 | 59.3 (+0.7) |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 8.3 | 19.0 | 7.0 | 59.3 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 18.3 | 7.0 | 59.3 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 18.0 | 6.7 | 58.7 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 7.0 | 8.0 | 9.3 | 9.0 | 18.3 | 6.3 | 58.0 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 9.7 | 9.0 | 17.0 | 7.0 | 57.7 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 9.0 | 17.3 (+1.7) | 6.0 (+1.0) | 57.3 (+2.7) |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 7.7 (+1.3) | 17.0 (+2.0) | 6.0 (+1.0) | 55.7 (+4.3) |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 9.0 | 8.0 | 16.0 | 5.7 | 53.7 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 7.0 | 8.0 | 10.0 | 6.0 (+3.0) | 14.7 (+3.7) | 4.3 (+2.7) | 50.0 (+9.3) |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 7.0 | 7.7 | 8.3 | 7.7 | 13.7 (+0.3) | 5.0 | 49.3 (+0.3) |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 7.0 | 7.3 | 9.7 | 8.3 | 13.3 | 2.7 | 48.3 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 7.0 | 7.3 | 10.0 | 7.0 | 13.0 | 3.3 (+0.7) | 47.7 (+0.7) |

### 난이도별 다수결 통과

3회 중 2회 이상 맞힌 문항 수입니다.

| 구⁠성 | L1 · 하⁠<br>7 | L2 · 중⁠하⁠<br>8 | L3 · 중⁠<br>10 | L4 · 중⁠상⁠<br>9 | L5 · 상⁠<br>19 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>60 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 17 | 7 | 58 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 18 | 7 | 59 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 8 | 17 | 6 | 56 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 7 | 8 | 9 | 9 | 17 | 7 | 57 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 6 | 15 | 5 | 51 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 14 | 5 | 53 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 7 | 7 | 10 | 9 | 16 | 2 | 51 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 8 | 15 | 4 | 52 |

### 난이도별 만장일치 통과 (3/3)

3회 모두 맞힌 문항 수입니다. 평균보다 많이 낮으면 회차마다 결과가 흔들린다는 뜻입니다.

| 구⁠성 | L1 · 하⁠<br>7 | L2 · 중⁠하⁠<br>8 | L3 · 중⁠<br>10 | L4 · 중⁠상⁠<br>9 | L5 · 상⁠<br>19 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>60 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 7 | 60 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 18 | 7 | 59 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 18 | 7 | 59 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 8 | 19 | 7 | 59 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 18 | 7 | 59 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 19 | 6 | 59 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 17 | 7 | 58 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 7 | 19 | 7 | 58 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 17 | 7 | 58 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 16 | 6 | 56 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 7 | 8 | 8 | 9 | 17 | 5 | 54 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 7 | 8 | 9 | 9 | 16 | 7 | 56 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 9 | 16 | 4 | 54 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 7 | 15 | 5 | 52 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 7 | 8 | 8 | 6 | 13 | 3 | 45 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 7 | 8 | 10 | 4 | 10 | 3 | 42 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 7 | 7 | 5 | 5 | 9 | 3 | 36 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 7 | 7 | 9 | 7 | 6 | 2 | 38 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 7 | 6 | 10 | 4 | 5 | 0 | 32 |

소요시간은 3회 응답 시간의 합이고 tok/s는 문항별 생성 속도의 중앙값입니다. ‡는 출력 토큰 수를 전체 응답 시간으로 나눈 값입니다. 클라우드 모델은 대기·통신 시간, muse-inference는 입력 처리 시간이 들어 있어 다른 로컬 구성과 직접 비교할 수 없습니다. 메모리는 서버 프로세스 RSS의 최댓값과 512 GiB 대비 비율입니다.
