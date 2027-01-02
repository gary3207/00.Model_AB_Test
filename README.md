한국어 · [English](README.en.md)

# 로컬 AI 모델 한국어 코딩·추론 시험 (v4.3)

Mac Studio M5 Ultra(512 GiB) 한 대에서 돌린 오픈웨이트 모델이 한국어 문제 170개를 얼마나 맞히는지 비교합니다. 모델이 같아도 엔진, LoRA, DFlash 사용 여부에 따라 따로 측정하고, 비교용으로 클라우드 모델도 함께 풉니다. 구성마다 3회 풀고, 통과 문항 수의 3회 평균을 점수로 씁니다. 3회를 마친 구성만 순위에 올리며, 지금은 로컬 4/9개, 클라우드 21/21개입니다.

- **Open Weight 1위:** [Muse Glimmer 1.5 + DFlash](docs/models/glimmer-dflash.md), 170문항 중 평균 166.0문항 통과
- **전체 1위(클라우드 포함):** [GPT-6.3 Astra (xhigh)](docs/models/gpt63-astra-xhigh.md), 170문항 중 평균 170.0문항 통과

점수는 **3회 평균 통과 문항 수**이고, 순위는 **평균 통과 수 → 형식만 틀린 정답의 평균 수 → 소요시간(짧은 순) → tok/s(빠른 순)**입니다. `(+1.3)`은 내용은 정답인데 제출 형식만 틀린 답이 회차당 평균 1.3개라는 뜻입니다. 통과 수에는 넣지 않습니다.

이름 아래 **v4.3** 표시가 있는 구성은 v4.3에서 문구가 바뀐 59문항을 새로 풀고, 문구가 같은 111문항은 v4.2 결과를 그대로 쓴 점수입니다. 표시가 없는 구성은 v4.2 점수라 조건이 조금 다릅니다.

## 종합 순위

### Open Weight Top 5

| 순⁠위 | 구⁠성 | 코⁠딩⁠<br>60 | 추⁠론⁠<br>50 | 요⁠약⁠<br>30 | 분⁠류⁠<br>30 | 전⁠체⁠<br>170 | 총 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](docs/models/glimmer-dflash.md)<br><sup>v4.3</sup> | 58.7 | 47.7 | 30.0 | 29.7 (+0.3) | **166.0** (+0.3) | 20⁠시⁠간 24⁠분 | 72.2 | 41.2 GiB<br>(8.1%) |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 58.0 | 47.3 | 29.3 | 28.7 | **163.3** | 21⁠시⁠간 0⁠분 | 79.7 ‡ | 19.6 GiB<br>(3.8%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.md)<br><sup>v4.3</sup> | 49.3 (+0.3) | 35.3 (+0.3) | 26.7 (+1.3) | 23.7 (+0.7) | **135.0** (+2.7) | 10⁠시⁠간 54⁠분 | 278.7 | 38.5 GiB<br>(7.5%) |
| 4 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.md)<br><sup>v4.3</sup> | 47.7 (+0.7) | 34.7 (+1.3) | 25.7 (+2.3) | 23.7 | **131.7** (+4.3) | 32⁠시⁠간 14⁠분 | 95.3 | 51.7 GiB<br>(10.1%) |

→ [종합 Open Weight 상세 보기](docs/open-weight.md)

### 전체 Top 5 (클라우드 포함)

| 순⁠위 | 구⁠성 | 코⁠딩⁠<br>60 | 추⁠론⁠<br>50 | 요⁠약⁠<br>30 | 분⁠류⁠<br>30 | 전⁠체⁠<br>170 | 총 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](docs/models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 60.0 | 50.0 | 30.0 | 30.0 | **170.0** | 2⁠시⁠간 47⁠분 | 21.1 ‡ | — |
| 🥈 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.md)<br><sup>v4.3</sup> | 60.0 | 49.7 | 30.0 | 30.0 | **169.7** | 1⁠시⁠간 28⁠분 | 89.5 ‡ | — |
| 🥉 | [GPT‑6.2 Sol (xhigh)](docs/models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 59.7 | 49.7 | 30.0 | 29.7 | **169.0** | 2⁠시⁠간 29⁠분 | 26.8 ‡ | — |
| 4 | [Claude Opus 5.6 (high)](docs/models/opus56-high.md)<br><sup>v4.3</sup> | 60.0 | 49.7 | 30.0 | 29.0 | **168.7** | 1⁠시⁠간 11⁠분 | 82.3 ‡ | — |
| 5 | [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 60.0 | 49.0 | 29.3 | 30.0 | **168.3** | 1⁠시⁠간 28⁠분 | 26.7 ‡ | — |

→ [종합 전체 순위 상세 보기](docs/overall.md)

## 코딩 순위

### Open Weight Top 5

| 순⁠위 | 구⁠성 | 평⁠균 통⁠과 / 60 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](docs/models/glimmer-dflash.md)<br><sup>v4.3</sup> | **58.7** | 8⁠시⁠간 4⁠분 | 64.3 | 41.2 GiB (8.1%) |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | **58.0** | 8⁠시⁠간 52⁠분 | 65.0 ‡ | 19.6 GiB (3.8%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.md)<br><sup>v4.3</sup> | **49.3** (+0.3) | 4⁠시⁠간 50⁠분 | 308.3 | 38.5 GiB (7.5%) |
| 4 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.md)<br><sup>v4.3</sup> | **47.7** (+0.7) | 15⁠시⁠간 6⁠분 | 94.6 | 51.7 GiB (10.1%) |

→ [코딩 Open Weight 상세 보기](docs/coding.md#open-weight-순위)

### 전체 Top 5 (클라우드 포함)

| 순⁠위 | 구⁠성 | 평⁠균 통⁠과 / 60 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (high)](docs/models/opus56-high.md)<br><sup>v4.3</sup> | **60.0** | 23⁠분 | 108.8 ‡ | — |
| 🥈 | [GPT‑6.3 Astra (medium)](docs/models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | **60.0** | 27⁠분 | 34.4 ‡ | — |
| 🥉 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.md)<br><sup>v4.3</sup> | **60.0** | 29⁠분 | 112.9 ‡ | — |
| 4 | [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | **60.0** | 31⁠분 | 39.9 ‡ | — |
| 5 | [GPT‑6.2 Sol (high)](docs/models/gpt62-sol-high.md)<br><sup>v4.3</sup> | **60.0** | 43⁠분 | 41.0 ‡ | — |

→ [코딩 전체 순위 상세 보기](docs/coding.md#전체-순위-클라우드-포함)

## 추론 순위

### Open Weight Top 5

| 순⁠위 | 구⁠성 | 평⁠균 통⁠과 / 50 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](docs/models/glimmer-dflash.md)<br><sup>v4.3</sup> | **47.7** | 9⁠시⁠간 38⁠분 | 75.0 | 41.2 GiB (8.1%) |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | **47.3** | 9⁠시⁠간 34⁠분 | 84.8 ‡ | 19.6 GiB (3.8%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.md)<br><sup>v4.3</sup> | **35.3** (+0.3) | 4⁠시⁠간 50⁠분 | 254.3 | 38.5 GiB (7.5%) |
| 4 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.md)<br><sup>v4.3</sup> | **34.7** (+1.3) | 13⁠시⁠간 21⁠분 | 95.0 | 51.7 GiB (10.1%) |

→ [추론 Open Weight 상세 보기](docs/reasoning.md#open-weight-순위)

### 전체 Top 5 (클라우드 포함)

| 순⁠위 | 구⁠성 | 평⁠균 통⁠과 / 50 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](docs/models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | **50.0** | 53⁠분 | 21.8 ‡ | — |
| 🥈 | [Claude Sonnet 5.6 (xhigh)](docs/models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | **50.0** | 1⁠시⁠간 9⁠분 | 136.3 ‡ | — |
| 🥉 | [Claude Opus 5.6 (high)](docs/models/opus56-high.md)<br><sup>v4.3</sup> | **49.7** | 34⁠분 | 86.8 ‡ | — |
| 4 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.md)<br><sup>v4.3</sup> | **49.7** | 43⁠분 | 95.7 ‡ | — |
| 5 | [Claude Sonnet 5.6 (high)](docs/models/sonnet56-high.md)<br><sup>v4.3</sup> | **49.7** | 53⁠분 | 120.3 ‡ | — |

→ [추론 전체 순위 상세 보기](docs/reasoning.md#전체-순위-클라우드-포함)

## 요약 순위

### Open Weight Top 5

| 순⁠위 | 구⁠성 | 평⁠균 통⁠과 / 30 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](docs/models/glimmer-dflash.md)<br><sup>v4.3</sup> | **30.0** | 54⁠분 | 74.3 | 41.2 GiB (8.1%) |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | **29.3** | 51⁠분 | 86.3 ‡ | 19.6 GiB (3.8%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.md)<br><sup>v4.3</sup> | **26.7** (+1.3) | 26⁠분 | 266.9 | 38.5 GiB (7.5%) |
| 4 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.md)<br><sup>v4.3</sup> | **25.7** (+2.3) | 1⁠시⁠간 12⁠분 | 95.9 | 51.7 GiB (10.1%) |

→ [요약 Open Weight 상세 보기](docs/summary.md#open-weight-순위)

### 전체 Top 5 (클라우드 포함)

| 순⁠위 | 구⁠성 | 평⁠균 통⁠과 / 30 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (medium)](docs/models/opus56-medium.md)<br><sup>v4.3</sup> | **30.0** | 4⁠분 | 34.5 ‡ | — |
| 🥈 | [Claude Opus 5.6 (high)](docs/models/opus56-high.md)<br><sup>v4.3</sup> | **30.0** | 4⁠분 | 41.9 ‡ | — |
| 🥉 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.md)<br><sup>v4.3</sup> | **30.0** | 5⁠분 | 58.0 ‡ | — |
| 4 | [Claude Sonnet 5.6 (high)](docs/models/sonnet56-high.md)<br><sup>v4.3</sup> | **30.0** | 6⁠분 | 93.0 ‡ | — |
| 5 | [GPT‑6.3 Astra (medium)](docs/models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | **30.0** | 6⁠분 | 14.3 ‡ | — |

→ [요약 전체 순위 상세 보기](docs/summary.md#전체-순위-클라우드-포함)

## 분류 순위

### Open Weight Top 5

| 순⁠위 | 구⁠성 | 평⁠균 통⁠과 / 30 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Muse Glimmer 1.5<br>+ DFlash](docs/models/glimmer-dflash.md)<br><sup>v4.3</sup> | **29.7** (+0.3) | 1⁠시⁠간 48⁠분 | 77.4 | 41.2 GiB (8.1%) |
| 🥈 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | **28.7** | 1⁠시⁠간 43⁠분 | 88.6 ‡ | 19.6 GiB (3.8%) |
| 🥉 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.md)<br><sup>v4.3</sup> | **23.7** (+0.7) | 48⁠분 | 252.1 | 38.5 GiB (7.5%) |
| 4 | [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.md)<br><sup>v4.3</sup> | **23.7** | 2⁠시⁠간 36⁠분 | 95.9 | 51.7 GiB (10.1%) |

→ [분류 Open Weight 상세 보기](docs/classification.md#open-weight-순위)

### 전체 Top 5 (클라우드 포함)

| 순⁠위 | 구⁠성 | 평⁠균 통⁠과 / 30 | 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | **30.0** | 11⁠분 | 22.0 ‡ | — |
| 🥈 | [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.md)<br><sup>v4.3</sup> | **30.0** | 11⁠분 | 61.9 ‡ | — |
| 🥉 | [Claude Sonnet 5.6 (high)](docs/models/sonnet56-high.md)<br><sup>v4.3</sup> | **30.0** | 13⁠분 | 100.4 ‡ | — |
| 4 | [GPT‑6.2 Sol (high)](docs/models/gpt62-sol-high.md)<br><sup>v4.3</sup> | **30.0** | 14⁠분 | 18.5 ‡ | — |
| 5 | [GPT‑6.3 Astra (high)](docs/models/gpt63-astra-high.md)<br><sup>v4.3</sup> | **30.0** | 15⁠분 | 13.7 ‡ | — |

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
- [시험 내용과 측정 방법](docs/method.md): 문항 구성, 채점 기준, 3회 평균과 형식 오류의 뜻, 측정 조건

소요시간은 3회 응답 시간의 합이고 tok/s는 문항별 생성 속도의 중앙값입니다. ‡는 출력 토큰 수를 전체 응답 시간으로 나눈 값입니다. 클라우드 모델은 대기·통신 시간, muse-inference는 입력 처리 시간이 들어 있어 다른 로컬 구성과 직접 비교할 수 없습니다. 메모리는 서버 프로세스 RSS의 최댓값과 512 GiB 대비 비율입니다.
