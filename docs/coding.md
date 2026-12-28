한국어 · [English](coding.en.md)

# 코딩 순위

[← 메인](../README.md) · [Open Weight 순위](open-weight.md) · [전체 순위 (클라우드 포함)](overall.md) · **코딩 순위** · [추론 순위](reasoning.md) · [요약 순위](summary.md) · [분류 순위](classification.md) · [모델별 상세](models.md) · [난이도·속도·메모리](performance.md) · [v4.2 회차별 점수](../ROUND_RESULTS.md) · [시험 내용과 측정 방법](method.md)

순위는 **다수결 통과 수 → 형식만 틀린 정답 수 → 소요시간(짧은 순) → tok/s(빠른 순)**입니다. `(+10)`은 내용은 정답인데 제출 형식만 틀려, 형식까지 인정하면 통과할 문항이 10개 더 있다는 뜻입니다. 통과 수에는 넣지 않습니다. 영역 순위는 이 영역 문항의 점수와 소요시간만으로 매깁니다.

## Open Weight 순위

| 순⁠위 | 구⁠성 | 엔⁠진 | 통⁠과 / 60 | 1⁠회 | 2⁠회 | 3⁠회 | 소⁠요⁠시⁠간 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md) | Splash 1.8.1 | **52** (+1) | 48 | 51 | 48 | 4⁠시⁠간 50⁠분 | 308.3 |

## 전체 순위 (클라우드 포함)

| 순⁠위 | 구⁠성 | 엔⁠진 | 통⁠과 / 60 | 1⁠회 | 2⁠회 | 3⁠회 | 소⁠요⁠시⁠간 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md) | OpenAI Cloud | **57** | 51 | 53 | 56 | 56⁠분 | 51.3 ‡ |
| 🥈 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md) | Splash 1.8.1 | **52** (+1) | 48 | 51 | 48 | 4⁠시⁠간 50⁠분 | 308.3 |
| 🥉 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md) | OpenAI Cloud | **50** | 47 | 50 | 46 | 41⁠분 | 48.6 ‡ |

## 난이도별 다수결 통과

| 구⁠성 | L1 · 하⁠<br>7 | L2 · 중⁠하⁠<br>8 | L3 · 중⁠<br>10 | L4 · 중⁠상⁠<br>9 | L5 · 상⁠<br>19 | L6 · 최⁠상⁠<br>7 |
| --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md) | 7 | 8 | 9 | 9 | 17 | 7 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md) | 7 | 8 | 10 | 9 | 13 (+1) | 5 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md) | 7 | 7 | 10 | 9 | 15 | 2 |

소요시간은 3회 응답 시간의 합이고 tok/s는 문항별 생성 속도의 중앙값입니다. ‡는 출력 토큰 수를 전체 응답 시간으로 나눈 값입니다. 클라우드 모델은 대기·통신 시간, muse-inference는 입력 처리 시간이 들어 있어 다른 로컬 구성과 직접 비교할 수 없습니다. 메모리는 서버 프로세스 RSS의 최댓값과 512 GiB 대비 비율입니다.
