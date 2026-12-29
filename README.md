한국어 · [English](README.en.md)

# 로컬 AI 모델 한국어 코딩·추론 시험 (v4.2)

Mac Studio M5 Ultra(512 GiB) 한 대에서 돌린 오픈웨이트 모델이 한국어 문제 170개를 얼마나 맞히는지 비교합니다. 모델이 같아도 엔진, LoRA, DFlash 사용 여부에 따라 따로 측정하고, 비교용으로 클라우드 모델도 함께 풉니다. 구성마다 3회 풀어 2회 이상 맞힌 문항만 통과로 셉니다. 3회를 마친 구성만 순위에 올리며, 지금은 로컬 2/9개, 클라우드 10/15개입니다.

- **Open Weight 1위:** [Qwen4 35B A3B + LoRA + DFlash](docs/models/qwen4-splash.md), 170문항 중 135문항 통과
- **전체 1위(클라우드 포함):** [GPT-6.1 Terra (xhigh)](docs/models/gpt61-terra-xhigh.md), 170문항 중 164문항 통과

순위는 **다수결 통과 수 → 형식만 틀린 정답 수 → 소요시간(짧은 순) → tok/s(빠른 순)**입니다. `(+10)`은 내용은 정답인데 제출 형식만 틀려, 형식까지 인정하면 통과할 문항이 10개 더 있다는 뜻입니다. 통과 수에는 넣지 않습니다.

## 종합 순위

### Open Weight Top 5

| 순⁠위 | 구⁠성 | 코⁠딩⁠<br>60 | 추⁠론⁠<br>50 | 요⁠약⁠<br>30 | 분⁠류⁠<br>30 | 전⁠체⁠<br>170 | 총 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.md) | 52 (+1) | 28 (+8) | 29 | 26 (+1) | **135** (+10) | 10⁠시⁠간 24⁠분 | 275.9 | 38.5 GiB<br>(7.5%) |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.md) | 52 (+1) | 33 (+5) | 26 (+4) | 23 (+1) | **134** (+11) | 32⁠시⁠간 0⁠분 | 95.3 | 51.7 GiB<br>(10.1%) |

→ [종합 Open Weight 상세 보기](docs/open-weight.md)

### 전체 Top 5 (클라우드 포함)

| 순⁠위 | 구⁠성 | 코⁠딩⁠<br>60 | 추⁠론⁠<br>50 | 요⁠약⁠<br>30 | 분⁠류⁠<br>30 | 전⁠체⁠<br>170 | 총 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.1 Terra (xhigh)](docs/models/gpt61-terra-xhigh.md) | 60 | 44 | 30 | 30 | **164** | 2⁠시⁠간 5⁠분 | 29.2 ‡ | — |
| 🥈 | [Claude Haiku 5.5 (high)](docs/models/haiku55-high.md) | 60 | 45 (+3) | 29 | 29 | **163** (+3) | 4⁠시⁠간 37⁠분 | 218.6 ‡ | — |
| 🥉 | [Claude Haiku 5.5 (xhigh)](docs/models/haiku55-xhigh.md) | 60 | 45 (+2) | 28 (+1) | 29 | **162** (+3) | 6⁠시⁠간 18⁠분 | 214.3 ‡ | — |
| 4 | [Claude Sonnet 5.6 (medium)](docs/models/sonnet56-medium.md) | 51 (+9) | 49 | 30 | 30 | **160** (+9) | 1⁠시⁠간 7⁠분 | 107.6 ‡ | — |
| 5 | [Claude Haiku 5.5 (medium)](docs/models/haiku55-medium.md) | 60 | 43 (+3) | 28 (+1) | 28 | **159** (+4) | 4⁠시⁠간 2⁠분 | 203.8 ‡ | — |

→ [종합 전체 순위 상세 보기](docs/overall.md)

## 코딩 순위

### Open Weight Top 5

| 순⁠위 | 구⁠성 | 통⁠과 / 60 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.md) | **52** (+1) | 4⁠시⁠간 50⁠분 | 308.3 | 38.5 GiB (7.5%) |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.md) | **52** (+1) | 15⁠시⁠간 6⁠분 | 94.6 | 51.7 GiB (10.1%) |

→ [코딩 Open Weight 상세 보기](docs/coding.md#open-weight-순위)

### 전체 Top 5 (클라우드 포함)

| 순⁠위 | 구⁠성 | 통⁠과 / 60 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.1 Terra (medium)](docs/models/gpt61-terra-medium.md) | **60** | 27⁠분 | 44.6 ‡ | — |
| 🥈 | [GPT‑6.1 Terra (high)](docs/models/gpt61-terra-high.md) | **60** | 31⁠분 | 44.8 ‡ | — |
| 🥉 | [Claude Haiku 5.5 (medium)](docs/models/haiku55-medium.md) | **60** | 35⁠분 | 219.8 ‡ | — |
| 4 | [GPT‑6.1 Terra (xhigh)](docs/models/gpt61-terra-xhigh.md) | **60** | 42⁠분 | 46.0 ‡ | — |
| 5 | [Claude Haiku 5.5 (high)](docs/models/haiku55-high.md) | **60** | 44⁠분 | 227.1 ‡ | — |

→ [코딩 전체 순위 상세 보기](docs/coding.md#전체-순위-클라우드-포함)

## 추론 순위

### Open Weight Top 5

| 순⁠위 | 구⁠성 | 통⁠과 / 50 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.md) | **33** (+5) | 13⁠시⁠간 8⁠분 | 95.0 | 51.7 GiB (10.1%) |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.md) | **28** (+8) | 4⁠시⁠간 17⁠분 | 253.6 | 38.5 GiB (7.5%) |

→ [추론 Open Weight 상세 보기](docs/reasoning.md#open-weight-순위)

### 전체 Top 5 (클라우드 포함)

| 순⁠위 | 구⁠성 | 통⁠과 / 50 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Sonnet 5.6 (medium)](docs/models/sonnet56-medium.md) | **49** | 37⁠분 | 109.0 ‡ | — |
| 🥈 | [Claude Haiku 5.5 (high)](docs/models/haiku55-high.md) | **45** (+3) | 3⁠시⁠간 11⁠분 | 219.0 ‡ | — |
| 🥉 | [Claude Haiku 5.5 (xhigh)](docs/models/haiku55-xhigh.md) | **45** (+2) | 3⁠시⁠간 47⁠분 | 216.4 ‡ | — |
| 4 | [GPT‑6.1 Terra (xhigh)](docs/models/gpt61-terra-xhigh.md) | **44** | 54⁠분 | 33.9 ‡ | — |
| 5 | [Claude Haiku 5.5 (medium)](docs/models/haiku55-medium.md) | **43** (+3) | 2⁠시⁠간 46⁠분 | 207.6 ‡ | — |

→ [추론 전체 순위 상세 보기](docs/reasoning.md#전체-순위-클라우드-포함)

## 요약 순위

### Open Weight Top 5

| 순⁠위 | 구⁠성 | 통⁠과 / 30 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.md) | **29** | 26⁠분 | 266.9 | 38.5 GiB (7.5%) |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.md) | **26** (+4) | 1⁠시⁠간 12⁠분 | 95.9 | 51.7 GiB (10.1%) |

→ [요약 Open Weight 상세 보기](docs/summary.md#open-weight-순위)

### 전체 Top 5 (클라우드 포함)

| 순⁠위 | 구⁠성 | 통⁠과 / 30 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Sonnet 5.6 (medium)](docs/models/sonnet56-medium.md) | **30** | 5⁠분 | 79.9 ‡ | — |
| 🥈 | [GPT‑6.1 Terra (xhigh)](docs/models/gpt61-terra-xhigh.md) | **30** | 11⁠분 | 14.9 ‡ | — |
| 🥉 | [GPT‑6.1 Terra (medium)](docs/models/gpt61-terra-medium.md) | **29** (+1) | 7⁠분 | 18.5 ‡ | — |
| 4 | [GPT‑6.1 Terra (high)](docs/models/gpt61-terra-high.md) | **29** (+1) | 8⁠분 | 16.5 ‡ | — |
| 5 | [Claude Haiku 5.5 (high)](docs/models/haiku55-high.md) | **29** | 11⁠분 | 190.4 ‡ | — |

→ [요약 전체 순위 상세 보기](docs/summary.md#전체-순위-클라우드-포함)

## 분류 순위

### Open Weight Top 5

| 순⁠위 | 구⁠성 | 통⁠과 / 30 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.md) | **26** (+1) | 52⁠분 | 253.2 | 38.5 GiB (7.5%) |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.md) | **23** (+1) | 2⁠시⁠간 34⁠분 | 95.9 | 51.7 GiB (10.1%) |

→ [분류 Open Weight 상세 보기](docs/classification.md#open-weight-순위)

### 전체 Top 5 (클라우드 포함)

| 순⁠위 | 구⁠성 | 통⁠과 / 30 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Sonnet 5.6 (medium)](docs/models/sonnet56-medium.md) | **30** | 10⁠분 | 90.5 ‡ | — |
| 🥈 | [GPT‑6.1 Terra (xhigh)](docs/models/gpt61-terra-xhigh.md) | **30** | 18⁠분 | 20.3 ‡ | — |
| 🥉 | [GPT‑6.1 Terra (high)](docs/models/gpt61-terra-high.md) | **29** | 15⁠분 | 18.1 ‡ | — |
| 4 | [Claude Haiku 5.5 (high)](docs/models/haiku55-high.md) | **29** | 31⁠분 | 207.3 ‡ | — |
| 5 | [Claude Haiku 5.5 (xhigh)](docs/models/haiku55-xhigh.md) | **29** | 52⁠분 | 208.6 ‡ | — |

→ [분류 전체 순위 상세 보기](docs/classification.md#전체-순위-클라우드-포함)

## 자세히 보기

- [Open Weight 순위](docs/open-weight.md): 이 Mac에서 돌린 구성의 종합 순위, 시간, 토큰, 메모리, 설정값
- [전체 순위 (클라우드 포함)](docs/overall.md): 클라우드 모델까지 넣은 종합 순위, 시간, 토큰
- [코딩 순위](docs/coding.md): 코딩 문항만의 Open Weight·전체 순위, 시간, 토큰, 메모리, 설정값
- [추론 순위](docs/reasoning.md): 추론 문항만의 Open Weight·전체 순위, 시간, 토큰, 메모리, 설정값
- [요약 순위](docs/summary.md): 요약 문항만의 Open Weight·전체 순위, 시간, 토큰, 메모리, 설정값
- [분류 순위](docs/classification.md): 분류 문항만의 Open Weight·전체 순위, 시간, 토큰, 메모리, 설정값
- [모델별 상세](docs/models.md): 구성마다 회차별 점수, 틀린 유형, 실행 조건, 문항 번호별 통과 여부
- [난이도·속도·메모리](docs/performance.md): 난이도별 점수, tok/s, 총 소요시간, 메모리
- [v4.2 회차별 점수](ROUND_RESULTS.md): 진행 중인 구성까지 포함한 회차별 점수
- [시험 내용과 측정 방법](docs/method.md): 문항 구성, 채점 기준, 다수결과 형식 오류의 뜻, 측정 조건

소요시간은 3회 응답 시간의 합이고 tok/s는 문항별 생성 속도의 중앙값입니다. ‡는 출력 토큰 수를 전체 응답 시간으로 나눈 값입니다. 클라우드 모델은 대기·통신 시간, muse-inference는 입력 처리 시간이 들어 있어 다른 로컬 구성과 직접 비교할 수 없습니다. 메모리는 서버 프로세스 RSS의 최댓값과 512 GiB 대비 비율입니다.
