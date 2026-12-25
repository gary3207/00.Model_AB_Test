한국어 · [English](README.en.md)

# 로컬 AI 모델 한국어 코딩·추론 시험

Mac Studio 한 대에서 돌린 오픈웨이트 모델이 한국어 문제 123개를 얼마나 맞히는지 비교합니다. 모델이 같아도 엔진, LoRA, DFlash 사용 여부에 따라 따로 측정합니다.

- **Open Weight 1위:** Muse Glimmer 1.5, 123문항 중 121문항 통과
- **전체 1위(클라우드 포함):** Claude Opus 5.6 (high), 123문항 통과

순위는 **완전 정답 수 → 형식만 틀린 정답 수 → 소요시간(짧은 순) → tok/s(빠른 순)**입니다. `(+9)`는 내용은 정답인데 제출 형식만 틀린 답이 9개라는 뜻이며, 통과 수에는 들어가지 않습니다. 영역 순위는 그 영역의 정답 수와 소요시간으로 매깁니다.

## Open Weight 순위

→ [전체 표 보기](docs/open-weight.md)

### 종합 Top 5

| 순⁠위 | 구⁠성 | 코⁠딩⁠<br>53 | 추⁠론⁠<br>40 | 요⁠약⁠<br>15 | 분⁠류⁠<br>15 | 전⁠체⁠<br>123 | 총 소⁠요⁠시⁠간 | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5 | 53 | 39 | 15 | 14 | **121** | 5⁠시⁠간<br>29⁠분 | 39.2 GiB<br>(7.7%) |
| 🥈 | Mistral 5 Nano | 53 | 39 | 15 | 13 (+1) | **120** (+1) | 8⁠시⁠간<br>58⁠분 | 67.8 GiB<br>(13.2%) |
| 🥉 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | 51 | 38 | 15 | 15 | **119** | 2⁠시⁠간<br>43⁠분 | 19.4 GiB<br>(3.8%) |
| 4 | Muse Glimmer 1.5<br>+ DFlash | 50 | 39 | 15 | 15 | **119** | 5⁠시⁠간<br>1⁠분 | 40.9 GiB<br>(8.0%) |
| 5 | DeepSeek V4.1 Flash 12.14 | 52 | 38 | 15 | 13 (+1) | **118** (+1) | 7⁠시⁠간<br>58⁠분 | 271.3 GiB<br>(53.0%) |

### 코딩 Top 5

| 순⁠위 | 구⁠성 | 통⁠과 / 53 | 소⁠요⁠시⁠간 |
| --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5 | **53** | 2⁠시⁠간 45⁠분 |
| 🥈 | Mistral 5 Nano | **53** | 4⁠시⁠간 59⁠분 |
| 🥉 | Mistral 5 Flash | **53** | 6⁠시⁠간 45⁠분 |
| 4 | DeepSeek V4.1 Flash 12.14 | **52** | 6⁠시⁠간 16⁠분 |
| 5 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | **51** | 1⁠시⁠간 29⁠분 |

만점 구성이 3개라 순위는 소요시간으로 갈립니다. → [코딩 전체 순위](docs/open-weight.md#코딩-순위)

### 추론 Top 5

| 순⁠위 | 구⁠성 | 통⁠과 / 40 | 소⁠요⁠시⁠간 |
| --- | --- | --- | --- |
| 🥇 | Mistral 5 Flash | **39** (+1) | 4⁠시⁠간 31⁠분 |
| 🥈 | Muse Glimmer 1.5 | **39** | 2⁠시⁠간 24⁠분 |
| 🥉 | Muse Glimmer 1.5<br>+ DFlash | **39** | 3⁠시⁠간 12⁠분 |
| 4 | Mistral 5 Nano | **39** | 3⁠시⁠간 39⁠분 |
| 5 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | **38** | 1⁠시⁠간 6⁠분 |

→ [추론 전체 순위](docs/open-weight.md#추론-순위)

### 요약 Top 5

| 순⁠위 | 구⁠성 | 통⁠과 / 15 | 소⁠요⁠시⁠간 |
| --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | **15** | 3⁠분 |
| 🥈 | Muse Glimmer 1.5<br>+ DFlash | **15** | 5⁠분 |
| 🥉 | Mistral 5 Nano | **15** | 5⁠분 |
| 4 | DeepSeek V4.1 Flash 12.14 | **15** | 6⁠분 |
| 5 | Muse Glimmer 1.5 | **15** | 8⁠분 |

만점 구성이 7개라 순위는 소요시간으로 갈립니다. → [요약 전체 순위](docs/open-weight.md#요약-순위)

### 분류 Top 5

| 순⁠위 | 구⁠성 | 통⁠과 / 15 | 소⁠요⁠시⁠간 |
| --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | **15** | 5⁠분 |
| 🥈 | Muse Glimmer 1.5<br>+ DFlash | **15** | 7⁠분 |
| 🥉 | Qwen3.8 Flash Next | **14** (+1) | 14⁠분 |
| 4 | Muse Glimmer 1.5 | **14** | 12⁠분 |
| 5 | DeepSeek V4.1 Flash 12.14 | **13** (+1) | 8⁠분 |

만점 구성이 2개라 순위는 소요시간으로 갈립니다. → [분류 전체 순위](docs/open-weight.md#분류-순위)

## 전체 순위 (클라우드 포함)

→ [전체 표 보기](docs/overall.md)

### 종합 Top 5

| 순⁠위 | 구⁠성 | 코⁠딩⁠<br>53 | 추⁠론⁠<br>40 | 요⁠약⁠<br>15 | 분⁠류⁠<br>15 | 전⁠체⁠<br>123 | 총 소⁠요⁠시⁠간 | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (high) | 53 | 40 | 15 | 15 | **123** | 15⁠분 | — |
| 🥈 | GPT‑6.2 Sol (high) | 53 | 40 | 15 | 15 | **123** | 20⁠분 | — |
| 🥉 | Claude Sonnet 5.6 (xhigh) | 53 | 40 | 15 | 15 | **123** | 21⁠분 | — |
| 4 | Claude Opus 5.6 (medium) | 53 | 39 | 15 | 15 | **122** | 13⁠분 | — |
| 5 | GPT‑6.1 Terra (xhigh) | 53 | 40 | 15 | 13 | **121** | 24⁠분 | — |

### 코딩 Top 5

| 순⁠위 | 구⁠성 | 통⁠과 / 53 | 소⁠요⁠시⁠간 |
| --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (medium) | **53** | 6⁠분 |
| 🥈 | GPT‑6.1 Terra (medium) | **53** | 6⁠분 |
| 🥉 | GPT‑6.2 Sol (medium) | **53** | 7⁠분 |
| 4 | Claude Opus 5.6 (high) | **53** | 7⁠분 |
| 5 | Claude Haiku 5.5 (medium) | **53** | 9⁠분 |

만점 구성이 13개라 순위는 소요시간으로 갈립니다. → [코딩 전체 순위](docs/overall.md#코딩-순위)

### 추론 Top 5

| 순⁠위 | 구⁠성 | 통⁠과 / 40 | 소⁠요⁠시⁠간 |
| --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (high) | **40** | 6⁠분 |
| 🥈 | Claude Sonnet 5.6 (high) | **40** | 7⁠분 |
| 🥉 | GPT‑6.2 Sol (high) | **40** | 8⁠분 |
| 4 | Claude Sonnet 5.6 (xhigh) | **40** | 10⁠분 |
| 5 | GPT‑6.1 Terra (xhigh) | **40** | 11⁠분 |

만점 구성이 5개라 순위는 소요시간으로 갈립니다. → [추론 전체 순위](docs/overall.md#추론-순위)

### 요약 Top 5

| 순⁠위 | 구⁠성 | 통⁠과 / 15 | 소⁠요⁠시⁠간 |
| --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (medium) | **15** | 32⁠초 |
| 🥈 | Claude Sonnet 5.6 (medium) | **15** | 33⁠초 |
| 🥉 | Claude Opus 5.6 (high) | **15** | 34⁠초 |
| 4 | Claude Sonnet 5.6 (high) | **15** | 39⁠초 |
| 5 | GPT‑6.1 Terra (medium) | **15** | 48⁠초 |

만점 구성이 23개라 순위는 소요시간으로 갈립니다. → [요약 전체 순위](docs/overall.md#요약-순위)

### 분류 Top 5

| 순⁠위 | 구⁠성 | 통⁠과 / 15 | 소⁠요⁠시⁠간 |
| --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (medium) | **15** | 38⁠초 |
| 🥈 | Claude Opus 5.6 (high) | **15** | 42⁠초 |
| 🥉 | Claude Sonnet 5.6 (xhigh) | **15** | 1⁠분 |
| 4 | GPT‑6.2 Sol (high) | **15** | 1⁠분 |
| 5 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | **15** | 5⁠분 |

만점 구성이 6개라 순위는 소요시간으로 갈립니다. → [분류 전체 순위](docs/overall.md#분류-순위)

## 문서

| 문⁠서 | 내⁠용 |
| --- | --- |
| [Open Weight 순위](docs/open-weight.md) | 이 Mac⁠에⁠서 돌⁠린 구⁠성⁠의 종⁠합⁠·⁠영⁠역⁠별 순⁠위 |
| [전체 순위 (클라우드 포함)](docs/overall.md) | 클⁠라⁠우⁠드 모⁠델⁠까⁠지 넣⁠은 종⁠합⁠·⁠영⁠역⁠별 순⁠위 |
| [난이도·속도·메모리](docs/performance.md) | 난이도별 점수, tok/s, 총 소요시간, 메모리, 실행 조건 |
| [문항별 결과](docs/questions.md) | 123⁠문⁠항⁠의 내⁠용⁠과 구⁠성⁠별 통⁠과 여⁠부 |
| [틀린 이유](docs/failures.md) | 실⁠제 오⁠답⁠·⁠형⁠식 오⁠류 집⁠계⁠와 문⁠항⁠별 원⁠인 |
| [시험 내용과 측정 방법](docs/method.md) | 문⁠항 구⁠성⁠, 채⁠점 기⁠준⁠, 측⁠정 조⁠건 |

마지막 갱신: 2026-12-25
