한국어 · [English](open-weight.en.md)

# Open Weight 순위

[← 메인](../README.md) · **Open Weight 순위** · [전체 순위 (클라우드 포함)](overall.md) · [코딩 순위](coding.md) · [추론 순위](reasoning.md) · [요약 순위](summary.md) · [분류 순위](classification.md) · [모델별 상세](models.md) · [난이도·속도·메모리](performance.md) · [v4.3 회차별 점수](../ROUND_RESULTS.md) · [시험 내용과 측정 방법](method.md)

클라우드 모델을 빼고 이 Mac에서 직접 돌린 구성만 매긴 순위입니다. 점수, 소요시간, 토큰, 메모리, 설정값을 모두 싣습니다.

점수는 **3회 평균 통과 문항 수**이고, 순위는 **평균 통과 수 → 형식만 틀린 정답의 평균 수 → 소요시간(짧은 순) → tok/s(빠른 순)**입니다. `(+1.3)`은 내용은 정답인데 제출 형식만 틀린 답이 회차당 평균 1.3개라는 뜻입니다. 통과 수에는 넣지 않습니다.

이름 아래 **v4.3** 표시가 있는 구성은 v4.3에서 문구가 바뀐 59문항을 새로 풀고, 문구가 같은 111문항은 v4.2 결과를 그대로 쓴 점수입니다. 표시가 없는 구성은 v4.2 점수라 조건이 조금 다릅니다.

## 종합 순위

| 순⁠위 | 구⁠성 | 코⁠딩⁠<br>60 | 추⁠론⁠<br>50 | 요⁠약⁠<br>30 | 분⁠류⁠<br>30 | 전⁠체⁠<br>170 | 총 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 58.7 | 47.7 | 30.0 | 29.7 (+0.3) | **166.0** (+0.3) | 20⁠시⁠간 24⁠분 | 72.2 | 41.2 GiB<br>(8.1%) |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 58.0 | 47.3 | 29.3 | 28.7 | **163.3** | 21⁠시⁠간 0⁠분 | 79.7 ‡ | 19.6 GiB<br>(3.8%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 49.3 (+0.3) | 35.3 (+0.3) | 26.7 (+1.3) | 23.7 (+0.7) | **135.0** (+2.7) | 10⁠시⁠간 54⁠분 | 278.7 | 38.5 GiB<br>(7.5%) |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 47.7 (+0.7) | 34.7 (+1.3) | 25.7 (+2.3) | 23.7 | **131.7** (+4.3) | 32⁠시⁠간 14⁠분 | 95.3 | 51.7 GiB<br>(10.1%) |

### 점수

| 순⁠위 | 구⁠성 | 추⁠론 강⁠도 | 평⁠균 통⁠과 / 170 | 1⁠회 | 2⁠회 | 3⁠회 | 다⁠수⁠결 | 만⁠장⁠일⁠치 (3/3) | 형⁠식⁠만 틀⁠림 | 실⁠제 오⁠답 | 답 미⁠완⁠성 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | xhigh | **166.0** (+0.3) | 163 | 169 | 166 | 169 | 159 | 1 | 11 | 0 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **163.3** | 163 | 163 | 164 | 167 | 155 | 0 | 17 | 3 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | xhigh | **135.0** (+2.7) | 128 | 139 | 138 | 145 | 99 | 8 | 96 | 1 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | xhigh | **131.7** (+4.3) | 134 | 129 | 132 | 140 | 92 | 13 | 102 | 0 |

형식만 틀림·실제 오답·답 미완성은 3회를 더한 횟수입니다.

### 소요시간과 속도

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 1⁠회 | 2⁠회 | 3⁠회 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 가⁠장 긴 문⁠항 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 20⁠시⁠간 24⁠분 | 6⁠시⁠간 30⁠분 | 6⁠시⁠간 52⁠분 | 7⁠시⁠간 2⁠분 | 2⁠분 24⁠초 | 43.1⁠초 | 31⁠분 27⁠초<br>(L6-12) | 72.2 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 21⁠시⁠간 0⁠분 | 6⁠시⁠간 47⁠분 | 6⁠시⁠간 51⁠분 | 7⁠시⁠간 22⁠분 | 2⁠분 28⁠초 | 41.5⁠초 | 68⁠분 23⁠초<br>(L6-12) | 79.7 ‡ |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 10⁠시⁠간 54⁠분 | 3⁠시⁠간 24⁠분 | 3⁠시⁠간 45⁠분 | 3⁠시⁠간 45⁠분 | 1⁠분 17⁠초 | 15.7⁠초 | 18⁠분 6⁠초<br>(L5-26) | 278.7 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 32⁠시⁠간 14⁠분 | 10⁠시⁠간 0⁠분 | 11⁠시⁠간 19⁠분 | 10⁠시⁠간 55⁠분 | 3⁠분 48⁠초 | 45.1⁠초 | 69⁠분 46⁠초<br>(L5-26) | 95.3 |

### 출력 토큰

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 최⁠대 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 4,744,350 | 9,303 | 3,068 | 120,931 |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 5,121,225 | 10,042 | 3,208 | 226,350 |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 10,521,321 | 20,630 | 3,924 | 393,216 |
| 4 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 10,259,861 | 20,117 | 4,286 | 308,616 |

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

## 난이도별 평균 통과

통과 문항 수의 3회 평균입니다. 난이도 아래 숫자는 문항 수이며 L1이 가장 쉽고 L6이 가장 어렵습니다.

| 구⁠성 | L1 · 하⁠<br>18 | L2 · 중⁠하⁠<br>20 | L3 · 중⁠<br>24 | L4 · 중⁠상⁠<br>33 | L5 · 상⁠<br>48 | L6 · 최⁠상⁠<br>27 | 합⁠계⁠<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 32.3 (+0.3) | 45.7 | 26.0 | 166.0 (+0.3) |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 18.0 | 20.0 | 23.3 | 33.0 | 44.7 | 24.3 | 163.3 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 17.7 | 18.7 | 19.7 (+0.3) | 27.0 (+1.0) | 35.7 (+0.7) | 16.3 (+0.7) | 135.0 (+2.7) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 17.3 | 17.0 | 21.0 (+1.0) | 25.7 (+0.7) | 34.7 (+1.3) | 16.0 (+1.3) | 131.7 (+4.3) |

## 난이도별 다수결 통과

3회 중 2회 이상 맞힌 문항 수입니다.

| 구⁠성 | L1 · 하⁠<br>18 | L2 · 중⁠하⁠<br>20 | L3 · 중⁠<br>24 | L4 · 중⁠상⁠<br>33 | L5 · 상⁠<br>48 | L6 · 최⁠상⁠<br>27 | 합⁠계⁠<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 47 | 27 | 169 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 18 | 20 | 24 | 33 | 46 | 26 | 167 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 29 | 37 | 18 | 145 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 17 | 19 | 22 | 27 | 38 | 17 | 140 |

## 난이도별 만장일치 통과 (3/3)

3회 모두 맞힌 문항 수입니다. 평균보다 많이 낮으면 회차마다 결과가 흔들린다는 뜻입니다.

| 구⁠성 | L1 · 하⁠<br>18 | L2 · 중⁠하⁠<br>20 | L3 · 중⁠<br>24 | L4 · 중⁠상⁠<br>33 | L5 · 상⁠<br>48 | L6 · 최⁠상⁠<br>27 | 합⁠계⁠<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 31 | 42 | 24 | 159 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 18 | 20 | 22 | 33 | 41 | 21 | 155 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 17 | 16 | 12 | 20 | 26 | 8 | 99 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 17 | 13 | 18 | 17 | 19 | 8 | 92 |

소요시간은 3회 응답 시간의 합이고 tok/s는 문항별 생성 속도의 중앙값입니다. ‡는 출력 토큰 수를 전체 응답 시간으로 나눈 값입니다. 클라우드 모델은 대기·통신 시간, muse-inference는 입력 처리 시간이 들어 있어 다른 로컬 구성과 직접 비교할 수 없습니다. 메모리는 서버 프로세스 RSS의 최댓값과 512 GiB 대비 비율입니다.
