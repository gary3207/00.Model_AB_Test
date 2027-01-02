한국어 · [English](summary.en.md)

# 요약 순위

[← 메인](../README.md) · [Open Weight 순위](open-weight.md) · [전체 순위 (클라우드 포함)](overall.md) · [코딩 순위](coding.md) · [추론 순위](reasoning.md) · **요약 순위** · [분류 순위](classification.md) · [모델별 상세](models.md) · [난이도·속도·메모리](performance.md) · [v4.3 회차별 점수](../ROUND_RESULTS.md) · [시험 내용과 측정 방법](method.md)

점수는 **3회 평균 통과 문항 수**이고, 순위는 **평균 통과 수 → 형식만 틀린 정답의 평균 수 → 소요시간(짧은 순) → tok/s(빠른 순)**입니다. `(+1.3)`은 내용은 정답인데 제출 형식만 틀린 답이 회차당 평균 1.3개라는 뜻입니다. 통과 수에는 넣지 않습니다.

이름 아래 **v4.3** 표시가 있는 구성은 v4.3에서 문구가 바뀐 59문항을 새로 풀고, 문구가 같은 111문항은 v4.2 결과를 그대로 쓴 점수입니다. 표시가 없는 구성은 v4.2 점수라 조건이 조금 다릅니다. 이 페이지의 점수, 시간, 토큰은 이 영역 문항만 센 값입니다.

## Open Weight 순위

### 점수

| 순⁠위 | 구⁠성 | 추⁠론 강⁠도 | 평⁠균 통⁠과 / 30 | 1⁠회 | 2⁠회 | 3⁠회 | 다⁠수⁠결 | 만⁠장⁠일⁠치 (3/3) | 형⁠식⁠만 틀⁠림 | 실⁠제 오⁠답 | 답 미⁠완⁠성 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **29.3** | 30 | 29 | 29 | 29 | 29 | 0 | 2 | 0 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | xhigh | **26.7** (+1.3) | 24 | 27 | 29 | 29 | 21 | 4 | 6 | 0 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | xhigh | **25.7** (+2.3) | 27 | 27 | 23 | 26 | 21 | 7 | 6 | 0 |

형식만 틀림·실제 오답·답 미완성은 3회를 더한 횟수입니다.

### 소요시간과 속도

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 1⁠회 | 2⁠회 | 3⁠회 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 가⁠장 긴 문⁠항 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 54⁠분 | 17⁠분 | 18⁠분 | 19⁠분 | 36.2⁠초 | 25.1⁠초 | 2⁠분 24⁠초<br>(L6-20) | 74.3 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 51⁠분 | 17⁠분 | 18⁠분 | 16⁠분 | 33.9⁠초 | 24.3⁠초 | 2⁠분 0⁠초<br>(L6-20) | 86.3 ‡ |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 26⁠분 | 6⁠분 | 9⁠분 | 10⁠분 | 17.2⁠초 | 10.4⁠초 | 1⁠분 33⁠초<br>(L6-14) | 266.9 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 1⁠시⁠간 12⁠분 | 21⁠분 | 24⁠분 | 27⁠분 | 47.9⁠초 | 30.6⁠초 | 5⁠분 20⁠초<br>(L6-20) | 95.9 |

### 출력 토큰

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 최⁠대 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 228,567 | 2,540 | 1,883 | 9,161 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 228,970 | 2,544 | 1,946 | 7,091 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 387,561 | 4,306 | 2,796 | 23,994 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 411,277 | 4,570 | 2,922 | 30,243 |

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
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.3 | 7.0 | 29.3 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 2.3 (+0.3) | 7.0 | 6.3 (+0.3) | 5.0 (+0.7) | 26.7 (+1.3) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 3.0 | 2.7 | 2.3 (+0.7) | 6.3 (+0.7) | 6.0 (+0.3) | 5.3 (+0.7) | 25.7 (+2.3) |

### 난이도별 다수결 통과

3회 중 2회 이상 맞힌 문항 수입니다.

| 구⁠성 | L1 · 하⁠<br>3 | L2 · 중⁠하⁠<br>3 | L3 · 중⁠<br>3 | L4 · 중⁠상⁠<br>7 | L5 · 상⁠<br>7 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3 | 3 | 3 | 7 | 6 | 7 | 29 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 6 | 6 | 6 | 26 |

### 난이도별 만장일치 통과 (3/3)

3회 모두 맞힌 문항 수입니다. 평균보다 많이 낮으면 회차마다 결과가 흔들린다는 뜻입니다.

| 구⁠성 | L1 · 하⁠<br>3 | L2 · 중⁠하⁠<br>3 | L3 · 중⁠<br>3 | L4 · 중⁠상⁠<br>7 | L5 · 상⁠<br>7 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3 | 3 | 3 | 7 | 6 | 7 | 29 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 3 | 3 | 1 | 7 | 5 | 2 | 21 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 3 | 2 | 2 | 6 | 5 | 3 | 21 |

## 전체 순위 (클라우드 포함)

### 점수

| 순⁠위 | 구⁠성 | 추⁠론 강⁠도 | 평⁠균 통⁠과 / 30 | 1⁠회 | 2⁠회 | 3⁠회 | 다⁠수⁠결 | 만⁠장⁠일⁠치 (3/3) | 형⁠식⁠만 틀⁠림 | 실⁠제 오⁠답 | 답 미⁠완⁠성 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | medium | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 🥈 | [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | high | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 🥉 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 4 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | high | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 5 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | medium | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | high | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 7 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 8 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 9 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 10 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | high | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 11 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 12 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | xhigh | **30.0** | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 |
| 13 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | medium | **29.3** | 30 | 29 | 29 | 30 | 28 | 0 | 2 | 0 |
| 14 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | medium | **29.3** | 30 | 30 | 28 | 30 | 28 | 0 | 2 | 0 |
| 15 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **29.3** | 30 | 29 | 29 | 29 | 29 | 0 | 2 | 0 |
| 16 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | high | **29.0** (+1.0) | 29 | 29 | 29 | 29 | 29 | 3 | 0 | 0 |
| 17 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | medium | **29.0** (+0.7) | 29 | 29 | 29 | 29 | 28 | 2 | 1 | 0 |
| 18 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | high | **29.0** (+0.3) | 28 | 30 | 29 | 29 | 28 | 1 | 2 | 0 |
| 19 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | xhigh | **28.3** (+0.7) | 29 | 27 | 29 | 28 | 27 | 2 | 3 | 0 |
| 20 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | medium | **28.3** (+0.3) | 28 | 28 | 29 | 28 | 28 | 1 | 4 | 0 |
| 21 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | xhigh | **27.7** | 28 | 28 | 27 | 27 | 26 | 0 | 7 | 0 |
| 22 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | medium | **27.3** | 27 | 28 | 27 | 29 | 23 | 0 | 8 | 0 |
| 23 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | xhigh | **26.7** (+1.3) | 24 | 27 | 29 | 29 | 21 | 4 | 6 | 0 |
| 24 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | xhigh | **25.7** (+2.3) | 27 | 27 | 23 | 26 | 21 | 7 | 6 | 0 |
| 25 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | high | **25.0** | 26 | 24 | 25 | 25 | 23 | 0 | 15 | 0 |

형식만 틀림·실제 오답·답 미완성은 3회를 더한 횟수입니다.

### 소요시간과 속도

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 1⁠회 | 2⁠회 | 3⁠회 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 가⁠장 긴 문⁠항 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 4⁠분 | 1⁠분 | 1⁠분 | 1⁠분 | 2.5⁠초 | 1.8⁠초 | 6.4⁠초<br>(L5-20) | 34.5 ‡ |
| 🥈 | [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 4⁠분 | 1⁠분 | 1⁠분 | 1⁠분 | 2.8⁠초 | 1.8⁠초 | 7.0⁠초<br>(L6-19) | 41.9 ‡ |
| 🥉 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 5⁠분 | 2⁠분 | 2⁠분 | 2⁠분 | 3.4⁠초 | 3.2⁠초 | 8.4⁠초<br>(L6-19) | 58.0 ‡ |
| 4 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 6⁠분 | 2⁠분 | 2⁠분 | 2⁠분 | 4.2⁠초 | 3.8⁠초 | 10.2⁠초<br>(L6-19) | 93.0 ‡ |
| 5 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 6⁠분 | 2⁠분 | 2⁠분 | 2⁠분 | 4.3⁠초 | 3.5⁠초 | 13.9⁠초<br>(L5-43) | 14.3 ‡ |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 7⁠분 | 2⁠분 | 2⁠분 | 2⁠분 | 4.8⁠초 | 4.5⁠초 | 13.7⁠초<br>(L6-17) | 20.5 ‡ |
| 7 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 9⁠분 | 3⁠분 | 3⁠분 | 3⁠분 | 6.2⁠초 | 5.0⁠초 | 15.4⁠초<br>(L6-19) | 113.7 ‡ |
| 8 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 10⁠분 | 3⁠분 | 3⁠분 | 3⁠분 | 6.8⁠초 | 6.8⁠초 | 15.0⁠초<br>(L5-43) | 16.4 ‡ |
| 9 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 11⁠분 | 3⁠분 | 3⁠분 | 4⁠분 | 7.1⁠초 | 7.1⁠초 | 13.0⁠초<br>(L6-19) | 14.9 ‡ |
| 10 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 11⁠분 | 3⁠분 | 4⁠분 | 4⁠분 | 7.6⁠초 | 6.2⁠초 | 32.4⁠초<br>(L4-20) | 10.7 ‡ |
| 11 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 14⁠분 | 4⁠분 | 4⁠분 | 5⁠분 | 9.2⁠초 | 8.3⁠초 | 32.5⁠초<br>(L4-29) | 11.8 ‡ |
| 12 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 54⁠분 | 17⁠분 | 18⁠분 | 19⁠분 | 36.2⁠초 | 25.1⁠초 | 2⁠분 24⁠초<br>(L6-20) | 74.3 |
| 13 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 5⁠분 | 2⁠분 | 2⁠분 | 2⁠분 | 3.3⁠초 | 3.3⁠초 | 7.6⁠초<br>(L6-19) | 79.9 ‡ |
| 14 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 6⁠분 | 2⁠분 | 2⁠분 | 2⁠분 | 3.7⁠초 | 2.5⁠초 | 13.9⁠초<br>(L6-14) | 23.0 ‡ |
| 15 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 51⁠분 | 17⁠분 | 18⁠분 | 16⁠분 | 33.9⁠초 | 24.3⁠초 | 2⁠분 0⁠초<br>(L6-20) | 86.3 ‡ |
| 16 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 8⁠분 | 3⁠분 | 3⁠분 | 3⁠분 | 5.5⁠초 | 5.7⁠초 | 10.3⁠초<br>(L6-19) | 16.5 ‡ |
| 17 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 7⁠분 | 2⁠분 | 2⁠분 | 2⁠분 | 4.9⁠초 | 5.2⁠초 | 10.9⁠초<br>(L6-14) | 18.5 ‡ |
| 18 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 11⁠분 | 4⁠분 | 4⁠분 | 4⁠분 | 7.7⁠초 | 5.7⁠초 | 21.4⁠초<br>(L6-14) | 190.4 ‡ |
| 19 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 18⁠분 | 6⁠분 | 6⁠분 | 6⁠분 | 12.2⁠초 | 8.3⁠초 | 38.0⁠초<br>(L6-20) | 189.7 ‡ |
| 20 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 10⁠분 | 3⁠분 | 3⁠분 | 3⁠분 | 6.7⁠초 | 5.7⁠초 | 17.0⁠초<br>(L6-19) | 166.8 ‡ |
| 21 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 22⁠분 | 7⁠분 | 7⁠분 | 8⁠분 | 14.4⁠초 | 11.4⁠초 | 48.7⁠초<br>(L6-20) | 27.1 ‡ |
| 22 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 15⁠분 | 5⁠분 | 5⁠분 | 5⁠분 | 9.9⁠초 | 9.4⁠초 | 28.6⁠초<br>(L6-19) | 24.7 ‡ |
| 23 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 26⁠분 | 6⁠분 | 9⁠분 | 10⁠분 | 17.2⁠초 | 10.4⁠초 | 1⁠분 33⁠초<br>(L6-14) | 266.9 |
| 24 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 1⁠시⁠간 12⁠분 | 21⁠분 | 24⁠분 | 27⁠분 | 47.9⁠초 | 30.6⁠초 | 5⁠분 20⁠초<br>(L6-20) | 95.9 |
| 25 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 17⁠분 | 5⁠분 | 6⁠분 | 6⁠분 | 11.4⁠초 | 9.6⁠초 | 38.9⁠초<br>(L6-19) | 25.3 ‡ |

### 출력 토큰

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 최⁠대 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 12,016 | 134 | 60 | 623 |
| 🥈 | [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 15,828 | 176 | 67 | 749 |
| 🥉 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 21,061 | 234 | 176 | 866 |
| 4 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 40,327 | 448 | 339 | 1,377 |
| 5 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 5,727 | 64 | 49 | 160 |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 8,582 | 95 | 81 | 336 |
| 7 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 69,749 | 775 | 534 | 2,332 |
| 8 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 11,403 | 127 | 102 | 552 |
| 9 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 10,934 | 121 | 97 | 440 |
| 10 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 7,476 | 83 | 74 | 216 |
| 11 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 9,774 | 109 | 93 | 332 |
| 12 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 228,567 | 2,540 | 1,883 | 9,161 |
| 13 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 27,895 | 310 | 248 | 1,056 |
| 14 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 7,519 | 84 | 58 | 372 |
| 15 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 228,970 | 2,544 | 1,946 | 7,091 |
| 16 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 8,580 | 95 | 77 | 375 |
| 17 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 7,752 | 86 | 65 | 381 |
| 18 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 140,378 | 1,560 | 1,108 | 5,037 |
| 19 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 223,109 | 2,479 | 1,576 | 8,146 |
| 20 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 110,079 | 1,223 | 947 | 3,736 |
| 21 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 44,012 | 489 | 327 | 2,614 |
| 22 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 26,529 | 295 | 212 | 1,253 |
| 23 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 387,561 | 4,306 | 2,796 | 23,994 |
| 24 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 411,277 | 4,570 | 2,922 | 30,243 |
| 25 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 30,609 | 340 | 234 | 1,999 |

추론 과정까지 포함한 토큰 수입니다. 모델마다 토큰을 나누는 방식이 달라 글자 수와 비례하지 않습니다.

### 난이도별 평균 통과

통과 문항 수의 3회 평균입니다. 난이도 아래 숫자는 문항 수이며 L1이 가장 쉽고 L6이 가장 어렵습니다.

| 구⁠성 | L1 · 하⁠<br>3 | L2 · 중⁠하⁠<br>3 | L3 · 중⁠<br>3 | L4 · 중⁠상⁠<br>7 | L5 · 상⁠<br>7 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 7.0 | 30.0 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 6.3 | 29.3 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 6.3 | 29.3 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.3 | 7.0 | 29.3 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 6.0 (+1.0) | 29.0 (+1.0) |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 6.0 (+0.7) | 29.0 (+0.7) |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 6.0 (+0.3) | 29.0 (+0.3) |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 5.3 (+0.7) | 28.3 (+0.7) |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 7.0 | 5.3 (+0.3) | 28.3 (+0.3) |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 6.3 | 5.3 | 27.7 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 5.3 | 6.0 | 27.3 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 2.3 (+0.3) | 7.0 | 6.3 (+0.3) | 5.0 (+0.7) | 26.7 (+1.3) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 3.0 | 2.7 | 2.3 (+0.7) | 6.3 (+0.7) | 6.0 (+0.3) | 5.3 (+0.7) | 25.7 (+2.3) |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 3.0 | 3.0 | 3.0 | 7.0 | 5.0 | 4.0 | 25.0 |

### 난이도별 다수결 통과

3회 중 2회 이상 맞힌 문항 수입니다.

| 구⁠성 | L1 · 하⁠<br>3 | L2 · 중⁠하⁠<br>3 | L3 · 중⁠<br>3 | L4 · 중⁠상⁠<br>7 | L5 · 상⁠<br>7 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3 | 3 | 3 | 7 | 6 | 7 | 29 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 6 | 5 | 27 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 6 | 7 | 29 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 3 | 3 | 2 | 6 | 6 | 6 | 26 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 5 | 4 | 25 |

### 난이도별 만장일치 통과 (3/3)

3회 모두 맞힌 문항 수입니다. 평균보다 많이 낮으면 회차마다 결과가 흔들린다는 뜻입니다.

| 구⁠성 | L1 · 하⁠<br>3 | L2 · 중⁠하⁠<br>3 | L3 · 중⁠<br>3 | L4 · 중⁠상⁠<br>7 | L5 · 상⁠<br>7 | L6 · 최⁠상⁠<br>7 | 합⁠계⁠<br>30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 7 | 30 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 3 | 3 | 3 | 7 | 6 | 7 | 29 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 6 | 29 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 4 | 27 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 7 | 5 | 28 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 6 | 4 | 26 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 3 | 4 | 23 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 3 | 3 | 1 | 7 | 5 | 2 | 21 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 3 | 2 | 2 | 6 | 5 | 3 | 21 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 3 | 3 | 3 | 7 | 4 | 3 | 23 |

소요시간은 3회 응답 시간의 합이고 tok/s는 문항별 생성 속도의 중앙값입니다. ‡는 출력 토큰 수를 전체 응답 시간으로 나눈 값입니다. 클라우드 모델은 대기·통신 시간, muse-inference는 입력 처리 시간이 들어 있어 다른 로컬 구성과 직접 비교할 수 없습니다. 메모리는 서버 프로세스 RSS의 최댓값과 512 GiB 대비 비율입니다.
