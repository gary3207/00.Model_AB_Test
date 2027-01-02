한국어 · [English](reasoning.en.md)

# 추론 순위

[← 메인](../README.md) · [Open Weight 순위](open-weight.md) · [전체 순위 (클라우드 포함)](overall.md) · [코딩 순위](coding.md) · **추론 순위** · [요약 순위](summary.md) · [분류 순위](classification.md) · [모델별 상세](models.md) · [난이도·속도·메모리](performance.md) · [v4.3 회차별 점수](../ROUND_RESULTS.md) · [시험 내용과 측정 방법](method.md)

점수는 **3회 평균 통과 문항 수**이고, 순위는 **평균 통과 수 → 형식만 틀린 정답의 평균 수 → 소요시간(짧은 순) → tok/s(빠른 순)**입니다. `(+1.3)`은 내용은 정답인데 제출 형식만 틀린 답이 회차당 평균 1.3개라는 뜻입니다. 통과 수에는 넣지 않습니다.

이름 아래 **v4.3** 표시가 있는 구성은 v4.3에서 문구가 바뀐 59문항을 새로 풀고, 문구가 같은 111문항은 v4.2 결과를 그대로 쓴 점수입니다. 표시가 없는 구성은 v4.2 점수라 조건이 조금 다릅니다. 이 페이지의 점수, 시간, 토큰은 이 영역 문항만 센 값입니다.

## Open Weight 순위

### 점수

| 순⁠위 | 구⁠성 | 추⁠론 강⁠도 | 평⁠균 통⁠과 / 50 | 1⁠회 | 2⁠회 | 3⁠회 | 다⁠수⁠결 | 만⁠장⁠일⁠치 (3/3) | 형⁠식⁠만 틀⁠림 | 실⁠제 오⁠답 | 답 미⁠완⁠성 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | xhigh | **47.7** | 46 | 49 | 48 | 49 | 44 | 0 | 7 | 0 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **47.3** | 47 | 47 | 48 | 49 | 44 | 0 | 8 | 0 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | xhigh | **35.3** (+0.3) | 35 | 34 | 37 | 37 | 25 | 1 | 43 | 0 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | xhigh | **34.7** (+1.3) | 33 | 32 | 39 | 36 | 22 | 4 | 42 | 0 |

형식만 틀림·실제 오답·답 미완성은 3회를 더한 횟수입니다.

### 소요시간과 속도

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 1⁠회 | 2⁠회 | 3⁠회 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 가⁠장 긴 문⁠항 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 9⁠시⁠간 38⁠분 | 3⁠시⁠간 4⁠분 | 3⁠시⁠간 17⁠분 | 3⁠시⁠간 17⁠분 | 3⁠분 51⁠초 | 53.4⁠초 | 31⁠분 27⁠초<br>(L6-12) | 75.0 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 9⁠시⁠간 34⁠분 | 3⁠시⁠간 0⁠분 | 3⁠시⁠간 4⁠분 | 3⁠시⁠간 30⁠분 | 3⁠분 50⁠초 | 49.6⁠초 | 68⁠분 23⁠초<br>(L6-12) | 84.8 ‡ |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 4⁠시⁠간 50⁠분 | 1⁠시⁠간 37⁠분 | 1⁠시⁠간 40⁠분 | 1⁠시⁠간 34⁠분 | 1⁠분 56⁠초 | 20.0⁠초 | 15⁠분 1⁠초<br>(L6-12) | 254.3 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 13⁠시⁠간 21⁠분 | 3⁠시⁠간 55⁠분 | 4⁠시⁠간 57⁠분 | 4⁠시⁠간 29⁠분 | 5⁠분 20⁠초 | 57.3⁠초 | 38⁠분 35⁠초<br>(L6-10) | 95.0 |

### 출력 토큰

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 최⁠대 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 2,262,335 | 15,082 | 3,886 | 120,931 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 2,416,888 | 16,113 | 4,168 | 226,350 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 4,335,424 | 28,903 | 5,345 | 209,143 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 4,256,260 | 28,375 | 5,410 | 188,833 |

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

| 구⁠성 | L1 · 하⁠<br>5 | L2 · 중⁠하⁠<br>6 | L3 · 중⁠<br>8 | L4 · 중⁠상⁠<br>10 | L5 · 상⁠<br>15 | L6 · 최⁠상⁠<br>6 | 합⁠계⁠<br>50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 9.7 | 13.7 | 5.3 | 47.7 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 14.0 | 4.3 | 47.3 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 5.0 | 5.3 | 6.0 | 7.7 (+0.3) | 9.3 | 2.0 | 35.3 (+0.3) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 4.3 | 5.3 | 6.0 (+0.3) | 6.7 | 10.0 (+1.0) | 2.3 | 34.7 (+1.3) |

### 난이도별 다수결 통과

3회 중 2회 이상 맞힌 문항 수입니다.

| 구⁠성 | L1 · 하⁠<br>5 | L2 · 중⁠하⁠<br>6 | L3 · 중⁠<br>8 | L4 · 중⁠상⁠<br>10 | L5 · 상⁠<br>15 | L6 · 최⁠상⁠<br>6 | 합⁠계⁠<br>50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 14 | 6 | 49 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 5 | 6 | 8 | 10 | 15 | 5 | 49 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 5 | 6 | 7 | 8 | 9 | 2 | 37 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 4 | 6 | 7 | 7 | 10 | 2 | 36 |

### 난이도별 만장일치 통과 (3/3)

3회 모두 맞힌 문항 수입니다. 평균보다 많이 낮으면 회차마다 결과가 흔들린다는 뜻입니다.

| 구⁠성 | L1 · 하⁠<br>5 | L2 · 중⁠하⁠<br>6 | L3 · 중⁠<br>8 | L4 · 중⁠상⁠<br>10 | L5 · 상⁠<br>15 | L6 · 최⁠상⁠<br>6 | 합⁠계⁠<br>50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 9 | 12 | 4 | 44 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 5 | 6 | 8 | 10 | 12 | 3 | 44 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 5 | 4 | 3 | 5 | 7 | 1 | 25 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 4 | 4 | 4 | 3 | 6 | 1 | 22 |

## 전체 순위 (클라우드 포함)

### 점수

| 순⁠위 | 구⁠성 | 추⁠론 강⁠도 | 평⁠균 통⁠과 / 50 | 1⁠회 | 2⁠회 | 3⁠회 | 다⁠수⁠결 | 만⁠장⁠일⁠치 (3/3) | 형⁠식⁠만 틀⁠림 | 실⁠제 오⁠답 | 답 미⁠완⁠성 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | xhigh | **50.0** | 50 | 50 | 50 | 50 | 50 | 0 | 0 | 0 |
| 🥈 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | xhigh | **50.0** | 50 | 50 | 50 | 50 | 50 | 0 | 0 | 0 |
| 🥉 | [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | high | **49.7** | 50 | 49 | 50 | 50 | 49 | 0 | 1 | 0 |
| 4 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | xhigh | **49.7** | 50 | 50 | 49 | 50 | 49 | 0 | 1 | 0 |
| 5 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | high | **49.7** | 49 | 50 | 50 | 50 | 49 | 0 | 1 | 0 |
| 6 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | xhigh | **49.7** | 49 | 50 | 50 | 50 | 49 | 0 | 1 | 0 |
| 7 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | medium | **49.0** | 49 | 49 | 49 | 50 | 47 | 0 | 3 | 0 |
| 8 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | high | **48.3** | 49 | 49 | 47 | 50 | 45 | 0 | 5 | 0 |
| 9 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | medium | **48.0** | 49 | 48 | 47 | 49 | 46 | 0 | 6 | 0 |
| 10 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | high | **48.0** | 47 | 47 | 50 | 50 | 44 | 0 | 6 | 0 |
| 11 | [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | medium | **47.7** (+1.0) | 48 | 48 | 47 | 48 | 45 | 3 | 4 | 0 |
| 12 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | xhigh | **47.7** | 46 | 49 | 48 | 49 | 44 | 0 | 7 | 0 |
| 13 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **47.3** | 47 | 47 | 48 | 49 | 44 | 0 | 8 | 0 |
| 14 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | xhigh | **46.7** (+0.3) | 46 | 48 | 46 | 47 | 45 | 1 | 0 | 9 |
| 15 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | medium | **45.7** (+0.3) | 46 | 47 | 44 | 48 | 39 | 1 | 9 | 3 |
| 16 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | high | **45.3** (+0.7) | 45 | 45 | 46 | 46 | 43 | 2 | 3 | 9 |
| 17 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | xhigh | **44.0** | 46 | 43 | 43 | 46 | 39 | 0 | 18 | 0 |
| 18 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | medium | **43.7** | 44 | 44 | 43 | 44 | 39 | 0 | 19 | 0 |
| 19 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | high | **36.3** | 38 | 34 | 37 | 37 | 31 | 0 | 41 | 0 |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | medium | **35.7** | 34 | 35 | 38 | 37 | 32 | 0 | 43 | 0 |
| 21 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | xhigh | **35.3** (+0.3) | 35 | 34 | 37 | 37 | 25 | 1 | 43 | 0 |
| 22 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | xhigh | **34.7** (+1.3) | 33 | 32 | 39 | 36 | 22 | 4 | 42 | 0 |
| 23 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | xhigh | **34.3** | 33 | 36 | 34 | 33 | 25 | 0 | 47 | 0 |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | high | **27.7** | 27 | 26 | 30 | 28 | 21 | 0 | 67 | 0 |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | medium | **24.7** | 22 | 25 | 27 | 27 | 15 | 0 | 76 | 0 |

형식만 틀림·실제 오답·답 미완성은 3회를 더한 횟수입니다.

### 소요시간과 속도

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 1⁠회 | 2⁠회 | 3⁠회 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 가⁠장 긴 문⁠항 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 53⁠분 | 17⁠분 | 18⁠분 | 18⁠분 | 21.1⁠초 | 10.8⁠초 | 2⁠분 27⁠초<br>(L6-12) | 21.8 ‡ |
| 🥈 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 1⁠시⁠간 9⁠분 | 24⁠분 | 23⁠분 | 23⁠분 | 27.7⁠초 | 8.5⁠초 | 3⁠분 45⁠초<br>(L6-12) | 136.3 ‡ |
| 🥉 | [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 34⁠분 | 11⁠분 | 11⁠분 | 12⁠분 | 13.7⁠초 | 5.6⁠초 | 1⁠분 42⁠초<br>(L6-08) | 86.8 ‡ |
| 4 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 43⁠분 | 14⁠분 | 15⁠분 | 14⁠분 | 17.1⁠초 | 5.6⁠초 | 2⁠분 12⁠초<br>(L6-08) | 95.7 ‡ |
| 5 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 53⁠분 | 18⁠분 | 17⁠분 | 18⁠분 | 21.1⁠초 | 6.6⁠초 | 2⁠분 49⁠초<br>(L6-08) | 120.3 ‡ |
| 6 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 1⁠시⁠간 0⁠분 | 19⁠분 | 20⁠분 | 20⁠분 | 24.0⁠초 | 9.6⁠초 | 2⁠분 53⁠초<br>(L6-08) | 27.6 ‡ |
| 7 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 41⁠분 | 13⁠분 | 14⁠분 | 14⁠분 | 16.6⁠초 | 7.9⁠초 | 2⁠분 14⁠초<br>(L6-08) | 23.7 ‡ |
| 8 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 50⁠분 | 17⁠분 | 16⁠분 | 17⁠분 | 20.0⁠초 | 8.7⁠초 | 2⁠분 38⁠초<br>(L6-08) | 25.4 ‡ |
| 9 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 37⁠분 | 11⁠분 | 12⁠분 | 14⁠분 | 14.6⁠초 | 5.5⁠초 | 2⁠분 25⁠초<br>(L6-12) | 107.6 ‡ |
| 10 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 39⁠분 | 13⁠분 | 13⁠분 | 13⁠분 | 15.7⁠초 | 8.5⁠초 | 1⁠분 45⁠초<br>(L6-12) | 20.3 ‡ |
| 11 | [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 31⁠분 | 10⁠분 | 10⁠분 | 10⁠분 | 12.3⁠초 | 5.5⁠초 | 1⁠분 24⁠초<br>(L6-08) | 80.9 ‡ |
| 12 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 9⁠시⁠간 38⁠분 | 3⁠시⁠간 4⁠분 | 3⁠시⁠간 17⁠분 | 3⁠시⁠간 17⁠분 | 3⁠분 51⁠초 | 53.4⁠초 | 31⁠분 27⁠초<br>(L6-12) | 75.0 |
| 13 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 9⁠시⁠간 34⁠분 | 3⁠시⁠간 0⁠분 | 3⁠시⁠간 4⁠분 | 3⁠시⁠간 30⁠분 | 3⁠분 50⁠초 | 49.6⁠초 | 68⁠분 23⁠초<br>(L6-12) | 84.8 ‡ |
| 14 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 3⁠시⁠간 42⁠분 | 1⁠시⁠간 16⁠분 | 1⁠시⁠간 16⁠분 | 1⁠시⁠간 10⁠분 | 1⁠분 29⁠초 | 18.4⁠초 | 9⁠분 22⁠초<br>(L6-08) | 220.3 ‡ |
| 15 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 2⁠시⁠간 48⁠분 | 54⁠분 | 55⁠분 | 59⁠분 | 1⁠분 7⁠초 | 11.3⁠초 | 9⁠분 21⁠초<br>(L6-08) | 208.0 ‡ |
| 16 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 3⁠시⁠간 16⁠분 | 1⁠시⁠간 6⁠분 | 1⁠시⁠간 4⁠분 | 1⁠시⁠간 6⁠분 | 1⁠분 18⁠초 | 12.7⁠초 | 9⁠분 4⁠초<br>(L5-33) | 217.1 ‡ |
| 17 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 58⁠분 | 18⁠분 | 21⁠분 | 19⁠분 | 23.3⁠초 | 10.6⁠초 | 4⁠분 7⁠초<br>(L6-08) | 34.2 ‡ |
| 18 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 28⁠분 | 9⁠분 | 10⁠분 | 9⁠분 | 11.2⁠초 | 8.0⁠초 | 1⁠분 0⁠초<br>(L6-08) | 19.5 ‡ |
| 19 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 32⁠분 | 11⁠분 | 11⁠분 | 10⁠분 | 12.8⁠초 | 9.6⁠초 | 57.2⁠초<br>(L5-30) | 29.1 ‡ |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 22⁠분 | 8⁠분 | 7⁠분 | 8⁠분 | 8.9⁠초 | 7.4⁠초 | 38.7⁠초<br>(L5-31) | 21.7 ‡ |
| 21 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 4⁠시⁠간 50⁠분 | 1⁠시⁠간 37⁠분 | 1⁠시⁠간 40⁠분 | 1⁠시⁠간 34⁠분 | 1⁠분 56⁠초 | 20.0⁠초 | 15⁠분 1⁠초<br>(L6-12) | 254.3 |
| 22 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 13⁠시⁠간 21⁠분 | 3⁠시⁠간 55⁠분 | 4⁠시⁠간 57⁠분 | 4⁠시⁠간 29⁠분 | 5⁠분 20⁠초 | 57.3⁠초 | 38⁠분 35⁠초<br>(L6-10) | 95.0 |
| 23 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 4⁠시⁠간 33⁠분 | 1⁠시⁠간 33⁠분 | 1⁠시⁠간 33⁠분 | 1⁠시⁠간 27⁠분 | 1⁠분 49⁠초 | 24.1⁠초 | 13⁠분 38⁠초<br>(L5-33) | 44.7 ‡ |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 1⁠시⁠간 13⁠분 | 25⁠분 | 24⁠분 | 23⁠분 | 29.2⁠초 | 19.9⁠초 | 1⁠분 53⁠초<br>(L5-39) | 43.2 ‡ |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 41⁠분 | 13⁠분 | 13⁠분 | 14⁠분 | 16.3⁠초 | 16.4⁠초 | 40.7⁠초<br>(L5-14) | 40.1 ‡ |

### 출력 토큰

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 최⁠대 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 110,328 | 736 | 202 | 6,922 |
| 🥈 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 666,623 | 4,444 | 1,168 | 37,714 |
| 🥉 | [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 213,289 | 1,422 | 494 | 11,286 |
| 4 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 285,352 | 1,902 | 545 | 16,093 |
| 5 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 443,123 | 2,954 | 842 | 23,859 |
| 6 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 147,943 | 986 | 238 | 8,475 |
| 7 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 97,126 | 648 | 163 | 6,344 |
| 8 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 119,540 | 797 | 186 | 7,607 |
| 9 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 271,849 | 1,812 | 614 | 18,395 |
| 10 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 77,596 | 517 | 162 | 4,314 |
| 11 | [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 185,026 | 1,234 | 459 | 9,329 |
| 12 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 2,262,335 | 15,082 | 3,886 | 120,931 |
| 13 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 2,416,888 | 16,113 | 4,168 | 226,350 |
| 14 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 3,269,112 | 21,794 | 3,900 | 128,000 |
| 15 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 2,373,518 | 15,823 | 2,283 | 128,000 |
| 16 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 2,812,739 | 18,752 | 2,716 | 128,000 |
| 17 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 155,803 | 1,039 | 340 | 13,483 |
| 18 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 50,169 | 334 | 122 | 2,744 |
| 19 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 66,625 | 444 | 238 | 3,020 |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 39,380 | 263 | 154 | 1,469 |
| 21 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 4,335,424 | 28,903 | 5,345 | 209,143 |
| 22 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 4,256,260 | 28,375 | 5,410 | 188,833 |
| 23 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 859,303 | 5,729 | 1,020 | 45,270 |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 205,241 | 1,368 | 755 | 6,082 |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 101,674 | 678 | 652 | 1,981 |

추론 과정까지 포함한 토큰 수입니다. 모델마다 토큰을 나누는 방식이 달라 글자 수와 비례하지 않습니다.

### 난이도별 평균 통과

통과 문항 수의 3회 평균입니다. 난이도 아래 숫자는 문항 수이며 L1이 가장 쉽고 L6이 가장 어렵습니다.

| 구⁠성 | L1 · 하⁠<br>5 | L2 · 중⁠하⁠<br>6 | L3 · 중⁠<br>8 | L4 · 중⁠상⁠<br>10 | L5 · 상⁠<br>15 | L6 · 최⁠상⁠<br>6 | 합⁠계⁠<br>50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 15.0 | 6.0 | 50.0 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 15.0 | 6.0 | 50.0 |
| [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 5.0 | 5.7 | 8.0 | 10.0 | 15.0 | 6.0 | 49.7 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 5.0 | 5.7 | 8.0 | 10.0 | 15.0 | 6.0 | 49.7 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 14.7 | 6.0 | 49.7 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 15.0 | 5.7 | 49.7 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 15.0 | 5.0 | 49.0 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 9.7 | 14.7 | 5.0 | 48.3 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 13.7 | 5.3 | 48.0 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 9.7 | 14.3 | 5.0 | 48.0 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 5.0 | 5.3 | 7.0 (+0.3) | 9.3 (+0.7) | 15.0 | 6.0 | 47.7 (+1.0) |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 9.7 | 13.7 | 5.3 | 47.7 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 14.0 | 4.3 | 47.3 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 9.7 (+0.3) | 14.0 | 4.0 | 46.7 (+0.3) |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 8.0 (+0.3) | 13.7 | 5.0 | 45.7 (+0.3) |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 5.0 | 5.7 (+0.3) | 8.0 | 9.0 (+0.3) | 13.7 | 4.0 | 45.3 (+0.7) |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 9.3 | 12.7 | 3.0 | 44.0 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 10.0 | 13.0 | 1.7 | 43.7 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 6.7 | 8.3 | 9.3 | 1.0 | 36.3 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 8.0 | 8.3 | 8.3 | 0.0 | 35.7 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 5.0 | 5.3 | 6.0 | 7.7 (+0.3) | 9.3 | 2.0 | 35.3 (+0.3) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 4.3 | 5.3 | 6.0 (+0.3) | 6.7 | 10.0 (+1.0) | 2.3 | 34.7 (+1.3) |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 5.0 | 5.7 | 6.7 | 8.7 | 7.7 | 0.7 | 34.3 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 5.0 | 6.0 | 6.0 | 7.0 | 3.7 | 0.0 | 27.7 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 5.0 | 4.7 | 6.0 | 6.7 | 2.3 | 0.0 | 24.7 |

### 난이도별 다수결 통과

3회 중 2회 이상 맞힌 문항 수입니다.

| 구⁠성 | L1 · 하⁠<br>5 | L2 · 중⁠하⁠<br>6 | L3 · 중⁠<br>8 | L4 · 중⁠상⁠<br>10 | L5 · 상⁠<br>15 | L6 · 최⁠상⁠<br>6 | 합⁠계⁠<br>50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 14 | 6 | 49 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 5 | 5 | 7 | 10 | 15 | 6 | 48 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 14 | 6 | 49 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 5 | 6 | 8 | 10 | 15 | 5 | 49 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 14 | 4 | 47 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 9 | 15 | 5 | 48 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 9 | 14 | 4 | 46 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 13 | 4 | 46 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 14 | 1 | 44 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 5 | 6 | 7 | 9 | 9 | 1 | 37 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 9 | 9 | 0 | 37 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 5 | 6 | 7 | 8 | 9 | 2 | 37 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 4 | 6 | 7 | 7 | 10 | 2 | 36 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 5 | 6 | 7 | 8 | 7 | 0 | 33 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 5 | 6 | 7 | 7 | 3 | 0 | 28 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 5 | 5 | 7 | 8 | 2 | 0 | 27 |

### 난이도별 만장일치 통과 (3/3)

3회 모두 맞힌 문항 수입니다. 평균보다 많이 낮으면 회차마다 결과가 흔들린다는 뜻입니다.

| 구⁠성 | L1 · 하⁠<br>5 | L2 · 중⁠하⁠<br>6 | L3 · 중⁠<br>8 | L4 · 중⁠상⁠<br>10 | L5 · 상⁠<br>15 | L6 · 최⁠상⁠<br>6 | 합⁠계⁠<br>50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 6 | 50 |
| [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 5 | 5 | 8 | 10 | 15 | 6 | 49 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 5 | 5 | 8 | 10 | 15 | 6 | 49 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 14 | 6 | 49 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 5 | 49 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 15 | 3 | 47 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 9 | 14 | 3 | 45 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 13 | 4 | 46 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 9 | 13 | 3 | 44 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 5 | 5 | 6 | 8 | 15 | 6 | 45 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 9 | 12 | 4 | 44 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 5 | 6 | 8 | 10 | 12 | 3 | 44 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 9 | 13 | 4 | 45 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 5 | 11 | 4 | 39 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 5 | 5 | 8 | 8 | 13 | 4 | 43 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 8 | 11 | 1 | 39 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 10 | 10 | 0 | 39 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 5 | 6 | 5 | 7 | 8 | 0 | 31 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 5 | 6 | 8 | 6 | 7 | 0 | 32 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 5 | 4 | 3 | 5 | 7 | 1 | 25 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 4 | 4 | 4 | 3 | 6 | 1 | 22 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 5 | 5 | 5 | 8 | 2 | 0 | 25 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 5 | 6 | 3 | 5 | 2 | 0 | 21 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 5 | 3 | 3 | 4 | 0 | 0 | 15 |

소요시간은 3회 응답 시간의 합이고 tok/s는 문항별 생성 속도의 중앙값입니다. ‡는 출력 토큰 수를 전체 응답 시간으로 나눈 값입니다. 클라우드 모델은 대기·통신 시간, muse-inference는 입력 처리 시간이 들어 있어 다른 로컬 구성과 직접 비교할 수 없습니다. 메모리는 서버 프로세스 RSS의 최댓값과 512 GiB 대비 비율입니다.
