한국어 · [English](reasoning.en.md)

# 추론 순위

[← 메인](../README.md) · [Open Weight 순위](open-weight.md) · [전체 순위 (클라우드 포함)](overall.md) · [코딩 순위](coding.md) · **추론 순위** · [요약 순위](summary.md) · [분류 순위](classification.md) · [모델별 상세](models.md) · [난이도·속도·메모리](performance.md) · [v4.2 회차별 점수](../ROUND_RESULTS.md) · [시험 내용과 측정 방법](method.md)

순위는 **다수결 통과 수 → 형식만 틀린 정답 수 → 소요시간(짧은 순) → tok/s(빠른 순)**입니다. `(+10)`은 내용은 정답인데 제출 형식만 틀려, 형식까지 인정하면 통과할 문항이 10개 더 있다는 뜻입니다. 통과 수에는 넣지 않습니다. 영역 순위는 이 영역 문항의 점수와 소요시간만으로 매깁니다.

## Open Weight 순위

| 순⁠위 | 구⁠성 | 엔⁠진 | 통⁠과 / 50 | 1⁠회 | 2⁠회 | 3⁠회 | 소⁠요⁠시⁠간 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md) | Splash 1.8.1 | **28** (+8) | 30 | 29 | 31 | 4⁠시⁠간 17⁠분 | 253.6 |

## 전체 순위 (클라우드 포함)

| 순⁠위 | 구⁠성 | 엔⁠진 | 통⁠과 / 50 | 1⁠회 | 2⁠회 | 3⁠회 | 소⁠요⁠시⁠간 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md) | Splash 1.8.1 | **28** (+8) | 30 | 29 | 31 | 4⁠시⁠간 17⁠분 | 253.6 |
| 🥈 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md) | OpenAI Cloud | **27** | 25 | 26 | 29 | 1⁠시⁠간 13⁠분 | 42.8 ‡ |
| 🥉 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md) | OpenAI Cloud | **25** | 22 | 23 | 25 | 40⁠분 | 41.2 ‡ |

## 난이도별 다수결 통과

| 구⁠성 | L1 · 하⁠<br>5 | L2 · 중⁠하⁠<br>6 | L3 · 중⁠<br>8 | L4 · 중⁠상⁠<br>10 | L5 · 상⁠<br>15 | L6 · 최⁠상⁠<br>6 |
| --- | --- | --- | --- | --- | --- | --- |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md) | 5 | 5 (+1) | 6 (+1) | 4 (+4) | 7 (+1) | 1 (+1) |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md) | 5 | 6 | 6 | 7 | 3 | 0 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md) | 5 | 5 | 7 | 7 | 1 | 0 |

소요시간은 3회 응답 시간의 합이고 tok/s는 문항별 생성 속도의 중앙값입니다. ‡는 출력 토큰 수를 전체 응답 시간으로 나눈 값입니다. 클라우드 모델은 대기·통신 시간, muse-inference는 입력 처리 시간이 들어 있어 다른 로컬 구성과 직접 비교할 수 없습니다. 메모리는 서버 프로세스 RSS의 최댓값과 512 GiB 대비 비율입니다.
