한국어 · [English](classification.en.md)

# 분류 순위

[← 메인](../README.md) · [Open Weight 순위](open-weight.md) · [전체 순위 (클라우드 포함)](overall.md) · [코딩 순위](coding.md) · [추론 순위](reasoning.md) · [요약 순위](summary.md) · **분류 순위** · [모델별 상세](models.md) · [난이도·속도·메모리](performance.md) · [v4.3 회차별 점수](../ROUND_RESULTS.md) · [시험 내용과 측정 방법](method.md)

점수는 **3회 평균 통과 문항 수**이고, 순위는 **평균 통과 수 → 형식만 틀린 정답의 평균 수 → 소요시간(짧은 순) → tok/s(빠른 순)**입니다. `(+1.3)`은 내용은 정답인데 제출 형식만 틀린 답이 회차당 평균 1.3개라는 뜻입니다. 통과 수에는 넣지 않습니다.

이름 아래 **v4.3** 표시가 있는 구성은 v4.3에서 문구가 바뀐 59문항을 새로 풀고, 문구가 같은 111문항은 v4.2 결과를 그대로 쓴 점수입니다. 표시가 없는 구성은 v4.2 점수라 조건이 조금 다릅니다. 이 페이지의 점수, 시간, 토큰은 이 영역 문항만 센 값입니다.

## Open Weight 순위

### 점수

| 순⁠위 | 구⁠성 | 추⁠론 강⁠도 | 평⁠균 통⁠과 / 30 | 1⁠회 | 2⁠회 | 3⁠회 | 다⁠수⁠결 | 만⁠장⁠일⁠치 (3/3) | 형⁠식⁠만 틀⁠림 | 실⁠제 오⁠답 | 답 미⁠완⁠성 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | xhigh | **29.7** (+0.3) | 29 | 30 | 30 | 30 | 29 | 1 | 0 | 0 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **28.7** | 28 | 29 | 29 | 29 | 28 | 0 | 4 | 0 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | xhigh | **23.7** (+0.7) | 21 | 27 | 23 | 26 | 17 | 2 | 17 | 0 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | xhigh | **23.7** | 25 | 23 | 23 | 26 | 17 | 0 | 19 | 0 |

형식만 틀림·실제 오답·답 미완성은 3회를 더한 횟수입니다.

### 소요시간과 속도

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 1⁠회 | 2⁠회 | 3⁠회 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 가⁠장 긴 문⁠항 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 1⁠시⁠간 48⁠분 | 30⁠분 | 36⁠분 | 42⁠분 | 1⁠분 12⁠초 | 32.4⁠초 | 16⁠분 51⁠초<br>(L6-27) | 77.4 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 1⁠시⁠간 43⁠분 | 39⁠분 | 33⁠분 | 32⁠분 | 1⁠분 9⁠초 | 29.0⁠초 | 16⁠분 18⁠초<br>(L6-27) | 88.6 ‡ |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 48⁠분 | 14⁠분 | 16⁠분 | 17⁠분 | 31.8⁠초 | 14.3⁠초 | 7⁠분 27⁠초<br>(L6-27) | 252.1 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 2⁠시⁠간 36⁠분 | 50⁠분 | 44⁠분 | 1⁠시⁠간 2⁠분 | 1⁠분 44⁠초 | 35.6⁠초 | 27⁠분 41⁠초<br>(L6-27) | 95.9 |

### 출력 토큰

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 최⁠대 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 478,429 | 5,316 | 2,374 | 78,636 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 553,283 | 6,148 | 2,505 | 104,047 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 777,545 | 8,639 | 3,438 | 161,012 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 854,925 | 9,499 | 3,397 | 141,174 |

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

| 구⁠성 | L1 · 하⁠<br>3 | L2 · 중⁠하⁠<br>3 | L3 · 중⁠<br>3 | L4 · 중⁠상⁠<br>7 | L5 · 상⁠<br>7 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 6.7 (+0.3) | 7.0 | 7.0 | 29.7 (+0.3) |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.0 | 6.7 | 28.7 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 2.7 | 2.7 | 3.0 | 4.7 (+0.7) | 6.3 | 4.3 | 23.7 (+0.7) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 3.0 | 1.7 | 2.7 | 5.7 | 5.7 | 5.0 | 23.7 |

### 난이도별 다수결 통과

3회 중 2회 이상 맞힌 문항 수입니다.

| 구⁠성 | L1 · 하⁠<br>3 | L2 · 중⁠하⁠<br>3 | L3 · 중⁠<br>3 | L4 · 중⁠상⁠<br>7 | L5 · 상⁠<br>7 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3 | 3 | 3 | 7 | 6 | 7 | 29 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 5 | 7 | 5 | 26 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 3 | 2 | 3 | 6 | 7 | 5 | 26 |

### 난이도별 만장일치 통과 (3/3)

3회 모두 맞힌 문항 수입니다. 평균보다 많이 낮으면 회차마다 결과가 흔들린다는 뜻입니다.

| 구⁠성 | L1 · 하⁠<br>3 | L2 · 중⁠하⁠<br>3 | L3 · 중⁠<br>3 | L4 · 중⁠상⁠<br>7 | L5 · 상⁠<br>7 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 6 | 7 | 7 | 29 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3 | 3 | 3 | 7 | 6 | 6 | 28 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 2 | 2 | 3 | 3 | 5 | 2 | 17 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 3 | 1 | 2 | 4 | 3 | 4 | 17 |

## 전체 순위 (클라우드 포함)

### 점수

| 순⁠위 | 구⁠성 | 추⁠론 강⁠도 | 평⁠균 통⁠과 / 30 | 1⁠회 | 2⁠회 | 3⁠회 | 다⁠수⁠결 | 만⁠장⁠일⁠치 (3/3) | 형⁠식⁠만 틀⁠림 | 실⁠제 오⁠답 | 답 미⁠완⁠성 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | medium | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 🥉 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | high | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 4 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | high | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 5 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | high | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 6 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 7 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 8 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | xhigh | **29.7** (+0.3) | 29 | 30 | 30 | 30 | 29 | 1 | 0 | 0 |
| 9 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | medium | **29.7** | 29 | 30 | 30 | 30 | 29 | 0 | 1 | 0 |
| 10 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | xhigh | **29.7** | 29 | 30 | 30 | 30 | 29 | 0 | 1 | 0 |
| 11 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | high | **29.7** | 30 | 29 | 30 | 30 | 29 | 0 | 1 | 0 |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | xhigh | **29.3** | 30 | 30 | 28 | 30 | 28 | 0 | 2 | 0 |
| 13 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | xhigh | **29.3** | 30 | 29 | 29 | 30 | 28 | 0 | 2 | 0 |
| 14 | [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | high | **29.0** | 29 | 28 | 30 | 29 | 28 | 0 | 3 | 0 |
| 15 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | medium | **29.0** | 30 | 29 | 28 | 29 | 28 | 0 | 3 | 0 |
| 16 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | high | **28.7** | 29 | 29 | 28 | 30 | 26 | 0 | 4 | 0 |
| 17 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **28.7** | 28 | 29 | 29 | 29 | 28 | 0 | 4 | 0 |
| 18 | [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | medium | **27.3** (+0.3) | 27 | 27 | 28 | 27 | 27 | 1 | 7 | 0 |
| 19 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | medium | **27.3** | 29 | 28 | 25 | 29 | 23 | 0 | 8 | 0 |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | medium | **26.7** | 27 | 26 | 27 | 27 | 25 | 0 | 10 | 0 |
| 21 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | xhigh | **23.7** (+0.7) | 21 | 27 | 23 | 26 | 17 | 2 | 17 | 0 |
| 22 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | xhigh | **23.7** | 25 | 23 | 23 | 26 | 17 | 0 | 19 | 0 |
| 23 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | xhigh | **21.7** (+2.3) | 21 | 21 | 23 | 22 | 16 | 7 | 18 | 0 |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | high | **20.0** (+1.7) | 20 | 19 | 21 | 22 | 13 | 5 | 25 | 0 |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | medium | **16.7** (+1.3) | 17 | 15 | 18 | 16 | 11 | 4 | 36 | 0 |

형식만 틀림·실제 오답·답 미완성은 3회를 더한 횟수입니다.

### 소요시간과 속도

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 1⁠회 | 2⁠회 | 3⁠회 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 가⁠장 긴 문⁠항 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 11⁠분 | 3⁠분 | 4⁠분 | 4⁠분 | 7.1⁠초 | 3.3⁠초 | 43.3⁠초<br>(L6-27) | 22.0 ‡ |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 11⁠분 | 4⁠분 | 4⁠분 | 4⁠분 | 7.3⁠초 | 4.8⁠초 | 50.4⁠초<br>(L6-27) | 61.9 ‡ |
| 🥉 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 13⁠분 | 5⁠분 | 4⁠분 | 4⁠분 | 8.5⁠초 | 4.6⁠초 | 1⁠분 15⁠초<br>(L6-27) | 100.4 ‡ |
| 4 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 14⁠분 | 5⁠분 | 5⁠분 | 5⁠분 | 9.5⁠초 | 6.6⁠초 | 1⁠분 2⁠초<br>(L6-27) | 18.5 ‡ |
| 5 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 15⁠분 | 5⁠분 | 5⁠분 | 5⁠분 | 10.1⁠초 | 8.2⁠초 | 44.7⁠초<br>(L6-27) | 13.7 ‡ |
| 6 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 17⁠분 | 5⁠분 | 6⁠분 | 6⁠분 | 11.5⁠초 | 9.0⁠초 | 1⁠분 7⁠초<br>(L6-27) | 16.8 ‡ |
| 7 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 18⁠분 | 6⁠분 | 5⁠분 | 6⁠분 | 11.9⁠초 | 6.0⁠초 | 2⁠분 12⁠초<br>(L6-27) | 131.1 ‡ |
| 8 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 1⁠시⁠간 48⁠분 | 30⁠분 | 36⁠분 | 42⁠분 | 1⁠분 12⁠초 | 32.4⁠초 | 16⁠분 51⁠초<br>(L6-27) | 77.4 |
| 9 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 10⁠분 | 4⁠분 | 3⁠분 | 3⁠분 | 6.6⁠초 | 3.9⁠초 | 49.0⁠초<br>(L6-27) | 87.6 ‡ |
| 10 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 18⁠분 | 6⁠분 | 6⁠분 | 6⁠분 | 12.1⁠초 | 9.3⁠초 | 1⁠분 41⁠초<br>(L6-27) | 18.2 ‡ |
| 11 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 31⁠분 | 10⁠분 | 11⁠분 | 11⁠분 | 20.5⁠초 | 7.8⁠초 | 3⁠분 41⁠초<br>(L6-26) | 199.1 ‡ |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 17⁠분 | 6⁠분 | 6⁠분 | 6⁠분 | 11.2⁠초 | 7.8⁠초 | 1⁠분 5⁠초<br>(L6-26) | 18.7 ‡ |
| 13 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 45⁠분 | 15⁠분 | 15⁠분 | 14⁠분 | 29.8⁠초 | 9.1⁠초 | 5⁠분 16⁠초<br>(L6-27) | 221.1 ‡ |
| 14 | [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 9⁠분 | 3⁠분 | 3⁠분 | 3⁠분 | 6.3⁠초 | 4.7⁠초 | 41.8⁠초<br>(L6-27) | 52.0 ‡ |
| 15 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 9⁠분 | 3⁠분 | 3⁠분 | 3⁠분 | 6.3⁠초 | 3.8⁠초 | 32.0⁠초<br>(L6-27) | 16.7 ‡ |
| 16 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 16⁠분 | 5⁠분 | 6⁠분 | 5⁠분 | 10.5⁠초 | 7.7⁠초 | 1⁠분 0⁠초<br>(L6-27) | 19.5 ‡ |
| 17 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 1⁠시⁠간 43⁠분 | 39⁠분 | 33⁠분 | 32⁠분 | 1⁠분 9⁠초 | 29.0⁠초 | 16⁠분 18⁠초<br>(L6-27) | 88.6 ‡ |
| 18 | [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 8⁠분 | 3⁠분 | 3⁠분 | 3⁠분 | 5.5⁠초 | 2.2⁠초 | 38.8⁠초<br>(L6-27) | 37.3 ‡ |
| 19 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 29⁠분 | 9⁠분 | 9⁠분 | 11⁠분 | 19.2⁠초 | 6.7⁠초 | 3⁠분 51⁠초<br>(L6-26) | 193.9 ‡ |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 12⁠분 | 5⁠분 | 3⁠분 | 4⁠분 | 7.8⁠초 | 6.5⁠초 | 55.9⁠초<br>(L6-27) | 19.9 ‡ |
| 21 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 48⁠분 | 14⁠분 | 16⁠분 | 17⁠분 | 31.8⁠초 | 14.3⁠초 | 7⁠분 27⁠초<br>(L6-27) | 252.1 |
| 22 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 2⁠시⁠간 36⁠분 | 50⁠분 | 44⁠분 | 1⁠시⁠간 2⁠분 | 1⁠분 44⁠초 | 35.6⁠초 | 27⁠분 41⁠초<br>(L6-27) | 95.9 |
| 23 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 52⁠분 | 14⁠분 | 17⁠분 | 21⁠분 | 34.8⁠초 | 14.5⁠초 | 6⁠분 38⁠초<br>(L6-26) | 31.5 ‡ |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 28⁠분 | 10⁠분 | 9⁠분 | 9⁠분 | 18.4⁠초 | 12.0⁠초 | 2⁠분 27⁠초<br>(L6-27) | 31.0 ‡ |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 18⁠분 | 6⁠분 | 6⁠분 | 6⁠분 | 11.9⁠초 | 10.2⁠초 | 31.1⁠초<br>(L6-23) | 30.0 ‡ |

### 출력 토큰

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 최⁠대 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 17,987 | 200 | 80 | 2,103 |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 60,766 | 675 | 302 | 7,352 |
| 🥉 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 98,221 | 1,091 | 446 | 11,652 |
| 4 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 23,707 | 263 | 96 | 2,968 |
| 5 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 17,680 | 196 | 94 | 1,934 |
| 6 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 24,703 | 274 | 123 | 2,964 |
| 7 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 172,579 | 1,918 | 792 | 27,174 |
| 8 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 478,429 | 5,316 | 2,374 | 78,636 |
| 9 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 65,588 | 729 | 330 | 7,569 |
| 10 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 30,744 | 342 | 126 | 4,896 |
| 11 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 439,800 | 4,887 | 1,615 | 56,685 |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 31,263 | 347 | 140 | 3,408 |
| 13 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 686,599 | 7,629 | 1,862 | 98,266 |
| 14 | [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 47,633 | 529 | 258 | 5,851 |
| 15 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 11,780 | 131 | 69 | 1,162 |
| 16 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 24,842 | 276 | 112 | 2,884 |
| 17 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 553,283 | 6,148 | 2,505 | 104,047 |
| 18 | [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 40,094 | 445 | 80 | 5,208 |
| 19 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 398,669 | 4,430 | 1,280 | 59,856 |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 19,744 | 219 | 90 | 2,870 |
| 21 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 777,545 | 8,639 | 3,438 | 161,012 |
| 22 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 854,925 | 9,499 | 3,397 | 141,174 |
| 23 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 140,821 | 1,565 | 460 | 21,935 |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 64,086 | 712 | 362 | 7,938 |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 37,418 | 416 | 306 | 1,413 |

추론 과정까지 포함한 토큰 수입니다. 모델마다 토큰을 나누는 방식이 달라 글자 수와 비례하지 않습니다.

### 난이도별 평균 통과

통과 문항 수의 3회 평균입니다. 난이도 아래 숫자는 문항 수이며 L1이 가장 쉽고 L6이 가장 어렵습니다.

| 구⁠성 | L1 · 하⁠<br>3 | L2 · 중⁠하⁠<br>3 | L3 · 중⁠<br>3 | L4 · 중⁠상⁠<br>7 | L5 · 상⁠<br>7 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 6.7 (+0.3) | 7.0 | 7.0 | 29.7 (+0.3) |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 3.0 | 2.7 | 3.0 | 7.0 | 7.0 | 7.0 | 29.7 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 6.7 | 29.7 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.7 | 7.0 | 29.7 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 2.7 | 7.0 | 7.0 | 6.7 | 29.3 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.3 | 7.0 | 29.3 |
| [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 6.3 | 7.0 | 6.7 | 29.0 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 6.0 | 29.0 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.7 | 6.0 | 28.7 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.0 | 6.7 | 28.7 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 2.0 (+0.3) | 6.0 | 6.3 | 7.0 | 27.3 (+0.3) |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 3.0 | 2.7 | 2.7 | 5.7 | 6.3 | 7.0 | 27.3 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.7 | 4.0 | 26.7 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 2.7 | 2.7 | 3.0 | 4.7 (+0.7) | 6.3 | 4.3 | 23.7 (+0.7) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 3.0 | 1.7 | 2.7 | 5.7 | 5.7 | 5.0 | 23.7 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 2.7 | 4.7 (+1.3) | 4.7 (+1.0) | 3.7 | 21.7 (+2.3) |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 2.7 | 4.7 (+0.7) | 4.7 (+1.0) | 2.0 | 20.0 (+1.7) |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 2.3 | 3.3 (+0.7) | 3.3 (+0.7) | 1.7 | 16.7 (+1.3) |

### 난이도별 다수결 통과

3회 중 2회 이상 맞힌 문항 수입니다.

| 구⁠성 | L1 · 하⁠<br>3 | L2 · 중⁠하⁠<br>3 | L3 · 중⁠<br>3 | L4 · 중⁠상⁠<br>7 | L5 · 상⁠<br>7 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 6 | 7 | 7 | 29 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3 | 3 | 3 | 7 | 6 | 7 | 29 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 6 | 6 | 7 | 27 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 6 | 7 | 7 | 29 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 4 | 27 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 5 | 7 | 5 | 26 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 3 | 2 | 3 | 6 | 7 | 5 | 26 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 4 | 5 | 4 | 22 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 5 | 5 | 3 | 22 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 3 | 4 | 1 | 16 |

### 난이도별 만장일치 통과 (3/3)

3회 모두 맞힌 문항 수입니다. 평균보다 많이 낮으면 회차마다 결과가 흔들린다는 뜻입니다.

| 구⁠성 | L1 · 하⁠<br>3 | L2 · 중⁠하⁠<br>3 | L3 · 중⁠<br>3 | L4 · 중⁠상⁠<br>7 | L5 · 상⁠<br>7 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 6 | 7 | 7 | 29 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 3 | 2 | 3 | 7 | 7 | 7 | 29 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 6 | 7 | 29 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 7 | 7 | 6 | 28 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 5 | 7 | 28 |
| [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 6 | 7 | 6 | 28 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 6 | 4 | 26 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3 | 3 | 3 | 7 | 6 | 6 | 28 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 6 | 6 | 7 | 27 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 3 | 2 | 2 | 4 | 5 | 7 | 23 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 6 | 3 | 25 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 2 | 2 | 3 | 3 | 5 | 2 | 17 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 3 | 1 | 2 | 4 | 3 | 4 | 17 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 4 | 3 | 1 | 16 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 3 | 2 | 0 | 13 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 2 | 1 | 0 | 11 |

소요시간은 3회 응답 시간의 합이고 tok/s는 문항별 생성 속도의 중앙값입니다. ‡는 출력 토큰 수를 전체 응답 시간으로 나눈 값입니다. 클라우드 모델은 대기·통신 시간, muse-inference는 입력 처리 시간이 들어 있어 다른 로컬 구성과 직접 비교할 수 없습니다. 메모리는 서버 프로세스 RSS의 최댓값과 512 GiB 대비 비율입니다.
