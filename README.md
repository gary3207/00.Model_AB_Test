한국어 · [English](README.en.md)

# 로컬 AI 모델 한국어 코딩·추론 시험 (v4.3)

Mac Studio M5 Ultra(512 GiB) 한 대에서 돌린 오픈웨이트 모델이 한국어 문제 170개를 얼마나 맞히는지 비교합니다. 모델이 같아도 엔진, LoRA, DFlash 사용 여부에 따라 따로 측정하고, 비교용으로 클라우드 모델도 함께 풉니다. 구성마다 3회 풀어 2회 이상 맞힌 문항만 통과로 셉니다. 3회를 마친 구성만 순위에 올리며, 지금은 로컬 3/9개, 클라우드 21/21개입니다.

- **Open Weight 1위:** [Muse Glimmer 1.5 + DFlash (muse-inference)](docs/models/glimmer-muse.md), 170문항 중 167문항 통과
- **전체 1위(클라우드 포함):** [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.md), 170문항 중 170문항 통과

순위는 **다수결 통과 수 → 형식만 틀린 정답 수 → 소요시간(짧은 순) → tok/s(빠른 순)**입니다. `(+10)`은 내용은 정답인데 제출 형식만 틀려, 형식까지 인정하면 통과할 문항이 10개 더 있다는 뜻입니다. 통과 수에는 넣지 않습니다.

이름 아래 **v4.3** 표시가 있는 구성은 v4.3에서 문구가 바뀐 59문항을 새로 풀고, 문구가 같은 111문항은 v4.2 결과를 그대로 쓴 점수입니다. 표시가 없는 구성은 v4.2 점수라 조건이 조금 다릅니다.

## 종합 순위

### Open Weight Top 5

| 순⁠위 | 구⁠성 | 코⁠딩⁠<br>60 | 추⁠론⁠<br>50 | 요⁠약⁠<br>30 | 분⁠류⁠<br>30 | 전⁠체⁠<br>170 | 총 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.md) | 60 | 49 | 29 | 29 | **167** | 21⁠시⁠간 12⁠분 | 77.1 ‡ | 19.6 GiB<br>(3.8%) |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.md)<br><sup>v4.3</sup> | 52 (+1) | 37 (+1) | 29 | 26 (+1) | **144** (+3) | 10⁠시⁠간 54⁠분 | 278.7 | 38.5 GiB<br>(7.5%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.md)<br><sup>v4.3</sup> | 52 (+1) | 36 (+1) | 26 (+4) | 26 | **140** (+6) | 32⁠시⁠간 14⁠분 | 95.3 | 51.7 GiB<br>(10.1%) |

→ [종합 Open Weight 상세 보기](docs/open-weight.md)

### 전체 Top 5 (클라우드 포함)

| 순⁠위 | 구⁠성 | 코⁠딩⁠<br>60 | 추⁠론⁠<br>50 | 요⁠약⁠<br>30 | 분⁠류⁠<br>30 | 전⁠체⁠<br>170 | 총 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.md) | 60 | 50 | 30 | 30 | **170** | 1⁠시⁠간 26⁠분 | 94.9 ‡ | — |
| 🥈 | [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 60 | 50 | 30 | 30 | **170** | 1⁠시⁠간 28⁠분 | 26.7 ‡ | — |
| 🥉 | [GPT‑6.2 Sol (xhigh)](docs/models/gpt62-sol-xhigh.md) | 60 | 50 | 30 | 30 | **170** | 2⁠시⁠간 29⁠분 | 26.6 ‡ | — |
| 4 | [Claude Sonnet 5.6 (xhigh)](docs/models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 59 (+1) | 50 | 30 | 30 | **169** (+1) | 2⁠시⁠간 9⁠분 | 135.5 ‡ | — |
| 5 | [Claude Opus 5.6 (high)](docs/models/opus56-high.md) | 60 | 50 | 30 | 29 | **169** | 1⁠시⁠간 10⁠분 | 85.4 ‡ | — |

→ [종합 전체 순위 상세 보기](docs/overall.md)

## 코딩 순위

### Open Weight Top 5

| 순⁠위 | 구⁠성 | 통⁠과 / 60 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.md) | **60** | 8⁠시⁠간 52⁠분 | 65.0 ‡ | 19.6 GiB (3.8%) |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.md)<br><sup>v4.3</sup> | **52** (+1) | 4⁠시⁠간 50⁠분 | 308.3 | 38.5 GiB (7.5%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.md)<br><sup>v4.3</sup> | **52** (+1) | 15⁠시⁠간 6⁠분 | 94.6 | 51.7 GiB (10.1%) |

→ [코딩 Open Weight 상세 보기](docs/coding.md#open-weight-순위)

### 전체 Top 5 (클라우드 포함)

| 순⁠위 | 구⁠성 | 통⁠과 / 60 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (medium)](docs/models/opus56-medium.md) | **60** | 20⁠분 | 107.3 ‡ | — |
| 🥈 | [Claude Opus 5.6 (high)](docs/models/opus56-high.md) | **60** | 23⁠분 | 108.8 ‡ | — |
| 🥉 | [GPT‑6.3 Astra (medium)](docs/models/gpt63-astra-medium.md) | **60** | 27⁠분 | 34.4 ‡ | — |
| 4 | [GPT‑6.1 Terra (medium)](docs/models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | **60** | 27⁠분 | 44.6 ‡ | — |
| 5 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.md) | **60** | 29⁠분 | 112.9 ‡ | — |

→ [코딩 전체 순위 상세 보기](docs/coding.md#전체-순위-클라우드-포함)

## 추론 순위

### Open Weight Top 5

| 순⁠위 | 구⁠성 | 통⁠과 / 50 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.md) | **49** | 9⁠시⁠간 26⁠분 | 83.6 ‡ | 19.6 GiB (3.8%) |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.md)<br><sup>v4.3</sup> | **37** (+1) | 4⁠시⁠간 50⁠분 | 254.3 | 38.5 GiB (7.5%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.md)<br><sup>v4.3</sup> | **36** (+1) | 13⁠시⁠간 21⁠분 | 95.0 | 51.7 GiB (10.1%) |

→ [추론 Open Weight 상세 보기](docs/reasoning.md#open-weight-순위)

### 전체 Top 5 (클라우드 포함)

| 순⁠위 | 구⁠성 | 통⁠과 / 50 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (high)](docs/models/opus56-high.md) | **50** | 34⁠분 | 89.8 ‡ | — |
| 🥈 | [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | **50** | 41⁠분 | 23.7 ‡ | — |
| 🥉 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.md) | **50** | 42⁠분 | 99.7 ‡ | — |
| 4 | [Claude Sonnet 5.6 (high)](docs/models/sonnet56-high.md)<br><sup>v4.3</sup> | **50** | 53⁠분 | 120.3 ‡ | — |
| 5 | [GPT‑6.2 Sol (xhigh)](docs/models/gpt62-sol-xhigh.md) | **50** | 1⁠시⁠간 0⁠분 | 27.2 ‡ | — |

→ [추론 전체 순위 상세 보기](docs/reasoning.md#전체-순위-클라우드-포함)

## 요약 순위

### Open Weight Top 5

| 순⁠위 | 구⁠성 | 통⁠과 / 30 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.md)<br><sup>v4.3</sup> | **29** | 26⁠분 | 266.9 | 38.5 GiB (7.5%) |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.md) | **29** | 51⁠분 | 86.3 ‡ | 19.6 GiB (3.8%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.md)<br><sup>v4.3</sup> | **26** (+4) | 1⁠시⁠간 12⁠분 | 95.9 | 51.7 GiB (10.1%) |

→ [요약 Open Weight 상세 보기](docs/summary.md#open-weight-순위)

### 전체 Top 5 (클라우드 포함)

| 순⁠위 | 구⁠성 | 통⁠과 / 30 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (medium)](docs/models/opus56-medium.md) | **30** | 4⁠분 | 34.5 ‡ | — |
| 🥈 | [Claude Opus 5.6 (high)](docs/models/opus56-high.md) | **30** | 4⁠분 | 41.9 ‡ | — |
| 🥉 | [Claude Sonnet 5.6 (medium)](docs/models/sonnet56-medium.md)<br><sup>v4.3</sup> | **30** | 5⁠분 | 79.9 ‡ | — |
| 4 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.md) | **30** | 5⁠분 | 58.0 ‡ | — |
| 5 | [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | **30** | 6⁠분 | 23.0 ‡ | — |

→ [요약 전체 순위 상세 보기](docs/summary.md#전체-순위-클라우드-포함)

## 분류 순위

### Open Weight Top 5

| 순⁠위 | 구⁠성 | 통⁠과 / 30 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.md) | **29** | 2⁠시⁠간 4⁠분 | 84.0 ‡ | 19.6 GiB (3.8%) |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.md)<br><sup>v4.3</sup> | **26** (+1) | 48⁠분 | 252.1 | 38.5 GiB (7.5%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.md)<br><sup>v4.3</sup> | **26** | 2⁠시⁠간 36⁠분 | 95.9 | 51.7 GiB (10.1%) |

→ [분류 Open Weight 상세 보기](docs/classification.md#open-weight-순위)

### 전체 Top 5 (클라우드 포함)

| 순⁠위 | 구⁠성 | 통⁠과 / 30 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Sonnet 5.6 (medium)](docs/models/sonnet56-medium.md)<br><sup>v4.3</sup> | **30** | 10⁠분 | 87.6 ‡ | — |
| 🥈 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.md) | **30** | 10⁠분 | 78.8 ‡ | — |
| 🥉 | [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | **30** | 11⁠분 | 22.0 ‡ | — |
| 4 | [Claude Sonnet 5.6 (high)](docs/models/sonnet56-high.md)<br><sup>v4.3</sup> | **30** | 13⁠분 | 100.4 ‡ | — |
| 5 | [GPT‑6.2 Sol (high)](docs/models/gpt62-sol-high.md) | **30** | 14⁠분 | 18.2 ‡ | — |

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
- [v4.3 회차별 점수](ROUND_RESULTS.md): 진행 중인 구성까지 포함한 회차별 점수
- [시험 내용과 측정 방법](docs/method.md): 문항 구성, 채점 기준, 다수결과 형식 오류의 뜻, 측정 조건

소요시간은 3회 응답 시간의 합이고 tok/s는 문항별 생성 속도의 중앙값입니다. ‡는 출력 토큰 수를 전체 응답 시간으로 나눈 값입니다. 클라우드 모델은 대기·통신 시간, muse-inference는 입력 처리 시간이 들어 있어 다른 로컬 구성과 직접 비교할 수 없습니다. 메모리는 서버 프로세스 RSS의 최댓값과 512 GiB 대비 비율입니다.
