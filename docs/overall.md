한국어 · [English](overall.en.md)

# 전체 순위 (클라우드 포함)

[← 메인](../README.md) · [Open Weight 순위](open-weight.md) · **전체 순위 (클라우드 포함)** · [코딩 순위](coding.md) · [추론 순위](reasoning.md) · [요약 순위](summary.md) · [분류 순위](classification.md) · [모델별 상세](models.md) · [난이도·속도·메모리](performance.md) · [v4.3 회차별 점수](../ROUND_RESULTS.md) · [시험 내용과 측정 방법](method.md)

비교용 클라우드 모델까지 모두 넣은 순위입니다. 로컬 구성의 메모리와 설정값은 [Open Weight 순위](open-weight.md)에 있습니다.

점수는 **3회 평균 통과 문항 수**이고, 순위는 **평균 통과 수 → 형식만 틀린 정답의 평균 수 → 소요시간(짧은 순) → tok/s(빠른 순)**입니다. `(+1.3)`은 내용은 정답인데 제출 형식만 틀린 답이 회차당 평균 1.3개라는 뜻입니다. 통과 수에는 넣지 않습니다.

이름 아래 **v4.3** 표시가 있는 구성은 v4.3에서 문구가 바뀐 59문항을 새로 풀고, 문구가 같은 111문항은 v4.2 결과를 그대로 쓴 점수입니다. 표시가 없는 구성은 v4.2 점수라 조건이 조금 다릅니다.

## 종합 순위

| 순⁠위 | 구⁠성 | 코⁠딩⁠<br>60 | 추⁠론⁠<br>50 | 요⁠약⁠<br>30 | 분⁠류⁠<br>30 | 전⁠체⁠<br>170 | 총 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 60.0 | 50.0 | 30.0 | 30.0 | **170.0** | 2⁠시⁠간 47⁠분 | 21.1 ‡ | — |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 60.0 | 49.7 | 30.0 | 30.0 | **169.7** | 1⁠시⁠간 28⁠분 | 89.5 ‡ | — |
| 🥉 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 59.7 | 49.7 | 30.0 | 29.7 | **169.0** | 2⁠시⁠간 29⁠분 | 26.8 ‡ | — |
| 4 | [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 60.0 | 49.7 | 30.0 | 29.0 | **168.7** | 1⁠시⁠간 11⁠분 | 82.3 ‡ | — |
| 5 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 60.0 | 49.0 | 29.3 | 30.0 | **168.3** | 1⁠시⁠간 28⁠분 | 26.7 ‡ | — |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 60.0 | 48.3 | 30.0 | 30.0 | **168.3** | 1⁠시⁠간 55⁠분 | 27.4 ‡ | — |
| 7 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 60.0 | 48.0 | 30.0 | 30.0 | **168.0** | 1⁠시⁠간 58⁠분 | 19.2 ‡ | — |
| 8 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 57.3 (+2.7) | 50.0 | 30.0 | 30.0 | **167.3** (+2.7) | 2⁠시⁠간 9⁠분 | 135.5 ‡ | — |
| 9 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 58.7 | 47.7 | 30.0 | 29.7 (+0.3) | **166.0** (+0.3) | 20⁠시⁠간 24⁠분 | 72.2 | 41.2 GiB<br>(8.1%) |
| 10 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 55.7 (+4.3) | 49.7 | 30.0 | 30.0 | **165.3** (+4.3) | 1⁠시⁠간 32⁠분 | 116.9 ‡ | — |
| 11 | [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 59.3 (+0.7) | 47.7 (+1.0) | 30.0 | 27.3 (+0.3) | **164.3** (+2.0) | 1⁠시⁠간 3⁠분 | 75.1 ‡ | — |
| 12 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 59.7 | 46.7 (+0.3) | 28.3 (+0.7) | 29.3 | **164.0** (+1.0) | 6⁠시⁠간 7⁠분 | 217.1 ‡ | — |
| 13 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 59.3 | 45.3 (+0.7) | 29.0 (+0.3) | 29.7 | **163.3** (+1.0) | 4⁠시⁠간 42⁠분 | 216.2 ‡ | — |
| 14 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 58.0 | 47.3 | 29.3 | 28.7 | **163.3** | 21⁠시⁠간 0⁠분 | 79.7 ‡ | 19.6 GiB<br>(3.8%) |
| 15 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 59.7 | 44.0 | 30.0 | 29.3 | **163.0** | 2⁠시⁠간 8⁠분 | 30.1 ‡ | — |
| 16 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 60.0 | 43.7 | 30.0 | 29.0 | **162.7** | 1⁠시⁠간 11⁠분 | 20.8 ‡ | — |
| 17 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 59.7 | 45.7 (+0.3) | 28.3 (+0.3) | 27.3 | **161.0** (+0.7) | 4⁠시⁠간 3⁠분 | 205.1 ‡ | — |
| 18 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 50.0 (+9.3) | 48.0 | 29.3 | 29.7 | **157.0** (+9.3) | 1⁠시⁠간 7⁠분 | 105.7 ‡ | — |
| 19 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 59.3 | 36.3 | 29.0 (+1.0) | 28.7 | **153.3** (+1.0) | 1⁠시⁠간 27⁠분 | 26.1 ‡ | — |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 59.7 | 35.7 | 29.0 (+0.7) | 26.7 | **151.0** (+0.7) | 1⁠시⁠간 8⁠분 | 25.6 ‡ | — |
| 21 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 57.7 | 34.3 | 27.7 | 21.7 (+2.3) | **141.3** (+2.3) | 7⁠시⁠간 35⁠분 | 41.6 ‡ | — |
| 22 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 49.3 (+0.3) | 35.3 (+0.3) | 26.7 (+1.3) | 23.7 (+0.7) | **135.0** (+2.7) | 10⁠시⁠간 54⁠분 | 278.7 | 38.5 GiB<br>(7.5%) |
| 23 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 47.7 (+0.7) | 34.7 (+1.3) | 25.7 (+2.3) | 23.7 | **131.7** (+4.3) | 32⁠시⁠간 14⁠분 | 95.3 | 51.7 GiB<br>(10.1%) |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 53.7 | 27.7 | 25.0 | 20.0 (+1.7) | **126.3** (+1.7) | 2⁠시⁠간 54⁠분 | 39.0 ‡ | — |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 48.3 | 24.7 | 27.3 | 16.7 (+1.3) | **117.0** (+1.3) | 1⁠시⁠간 55⁠분 | 37.5 ‡ | — |

### 점수

| 순⁠위 | 구⁠성 | 추⁠론 강⁠도 | 평⁠균 통⁠과 / 170 | 1⁠회 | 2⁠회 | 3⁠회 | 다⁠수⁠결 | 만⁠장⁠일⁠치 (3/3) | 형⁠식⁠만 틀⁠림 | 실⁠제 오⁠답 | 답 미⁠완⁠성 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | xhigh | **170.0** | 170 | 170 | 170 | 170 | 170 | 0 | 0 | 0 |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | xhigh | **169.7** | 170 | 170 | 169 | 170 | 169 | 0 | 1 | 0 |
| 🥉 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | xhigh | **169.0** | 168 | 170 | 169 | 170 | 167 | 0 | 3 | 0 |
| 4 | [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | high | **168.7** | 169 | 167 | 170 | 169 | 167 | 0 | 4 | 0 |
| 5 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | medium | **168.3** | 169 | 169 | 167 | 170 | 165 | 0 | 5 | 0 |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | high | **168.3** | 169 | 169 | 167 | 170 | 165 | 0 | 5 | 0 |
| 7 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | high | **168.0** | 167 | 167 | 170 | 170 | 164 | 0 | 6 | 0 |
| 8 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | xhigh | **167.3** (+2.7) | 168 | 168 | 166 | 169 | 164 | 8 | 0 | 0 |
| 9 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | xhigh | **166.0** (+0.3) | 163 | 169 | 166 | 169 | 159 | 1 | 11 | 0 |
| 10 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | high | **165.3** (+4.3) | 164 | 165 | 167 | 166 | 161 | 13 | 1 | 0 |
| 11 | [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | medium | **164.3** (+2.0) | 164 | 164 | 165 | 165 | 160 | 6 | 11 | 0 |
| 12 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | xhigh | **164.0** (+1.0) | 164 | 164 | 164 | 165 | 159 | 3 | 6 | 9 |
| 13 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | high | **163.3** (+1.0) | 163 | 162 | 165 | 165 | 158 | 3 | 8 | 9 |
| 14 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | xhigh | **163.3** | 163 | 163 | 164 | 167 | 155 | 0 | 17 | 3 |
| 15 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | xhigh | **163.0** | 166 | 163 | 160 | 166 | 156 | 0 | 21 | 0 |
| 16 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | medium | **162.7** | 164 | 163 | 161 | 163 | 157 | 0 | 22 | 0 |
| 17 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | medium | **161.0** (+0.7) | 162 | 163 | 158 | 165 | 149 | 2 | 22 | 3 |
| 18 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | medium | **157.0** (+9.3) | 156 | 159 | 156 | 160 | 145 | 28 | 11 | 0 |
| 19 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | high | **153.3** (+1.0) | 155 | 151 | 154 | 156 | 144 | 3 | 47 | 0 |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | medium | **151.0** (+0.7) | 150 | 150 | 153 | 153 | 144 | 2 | 55 | 0 |
| 21 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | xhigh | **141.3** (+2.3) | 139 | 143 | 142 | 140 | 123 | 7 | 79 | 0 |
| 22 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | xhigh | **135.0** (+2.7) | 128 | 139 | 138 | 145 | 99 | 8 | 96 | 1 |
| 23 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | xhigh | **131.7** (+4.3) | 134 | 129 | 132 | 140 | 92 | 13 | 102 | 0 |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | high | **126.3** (+1.7) | 124 | 123 | 132 | 132 | 102 | 5 | 126 | 0 |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | medium | **117.0** (+1.3) | 114 | 119 | 118 | 123 | 87 | 4 | 155 | 0 |

형식만 틀림·실제 오답·답 미완성은 3회를 더한 횟수입니다.

### 소요시간과 속도

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 1⁠회 | 2⁠회 | 3⁠회 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 가⁠장 긴 문⁠항 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 2⁠시⁠간 47⁠분 | 52⁠분 | 57⁠분 | 58⁠분 | 19.6⁠초 | 9.6⁠초 | 4⁠분 56⁠초<br>(L5-01) | 21.1 ‡ |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 1⁠시⁠간 28⁠분 | 29⁠분 | 30⁠분 | 29⁠분 | 10.4⁠초 | 4.8⁠초 | 2⁠분 12⁠초<br>(L6-08) | 89.5 ‡ |
| 🥉 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 2⁠시⁠간 29⁠분 | 48⁠분 | 49⁠분 | 52⁠분 | 17.5⁠초 | 8.4⁠초 | 2⁠분 53⁠초<br>(L6-08) | 26.8 ‡ |
| 4 | [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 1⁠시⁠간 11⁠분 | 23⁠분 | 24⁠분 | 24⁠분 | 8.4⁠초 | 4.5⁠초 | 1⁠분 42⁠초<br>(L6-08) | 82.3 ‡ |
| 5 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 1⁠시⁠간 28⁠분 | 29⁠분 | 30⁠분 | 29⁠분 | 10.4⁠초 | 5.6⁠초 | 2⁠분 14⁠초<br>(L6-08) | 26.7 ‡ |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 1⁠시⁠간 55⁠분 | 39⁠분 | 37⁠분 | 38⁠분 | 13.5⁠초 | 6.9⁠초 | 2⁠분 38⁠초<br>(L6-08) | 27.4 ‡ |
| 7 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 1⁠시⁠간 58⁠분 | 38⁠분 | 39⁠분 | 41⁠분 | 13.9⁠초 | 8.2⁠초 | 3⁠분 3⁠초<br>(L5-28) | 19.2 ‡ |
| 8 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 2⁠시⁠간 9⁠분 | 44⁠분 | 42⁠분 | 43⁠분 | 15.1⁠초 | 6.9⁠초 | 3⁠분 45⁠초<br>(L6-12) | 135.5 ‡ |
| 9 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 20⁠시⁠간 24⁠분 | 6⁠시⁠간 30⁠분 | 6⁠시⁠간 52⁠분 | 7⁠시⁠간 2⁠분 | 2⁠분 24⁠초 | 43.1⁠초 | 31⁠분 27⁠초<br>(L6-12) | 72.2 |
| 10 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 1⁠시⁠간 32⁠분 | 31⁠분 | 30⁠분 | 30⁠분 | 10.8⁠초 | 5.0⁠초 | 2⁠분 49⁠초<br>(L6-08) | 116.9 ‡ |
| 11 | [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 1⁠시⁠간 3⁠분 | 20⁠분 | 21⁠분 | 21⁠분 | 7.4⁠초 | 3.5⁠초 | 1⁠분 24⁠초<br>(L6-08) | 75.1 ‡ |
| 12 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 6⁠시⁠간 7⁠분 | 2⁠시⁠간 4⁠분 | 2⁠시⁠간 7⁠분 | 1⁠시⁠간 56⁠분 | 43.1⁠초 | 12.8⁠초 | 9⁠분 22⁠초<br>(L6-08) | 217.1 ‡ |
| 13 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 4⁠시⁠간 42⁠분 | 1⁠시⁠간 34⁠분 | 1⁠시⁠간 32⁠분 | 1⁠시⁠간 36⁠분 | 33.2⁠초 | 9.1⁠초 | 9⁠분 4⁠초<br>(L5-33) | 216.2 ‡ |
| 14 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 21⁠시⁠간 0⁠분 | 6⁠시⁠간 47⁠분 | 6⁠시⁠간 51⁠분 | 7⁠시⁠간 22⁠분 | 2⁠분 28⁠초 | 41.5⁠초 | 68⁠분 23⁠초<br>(L6-12) | 79.7 ‡ |
| 15 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 2⁠시⁠간 8⁠분 | 42⁠분 | 44⁠분 | 42⁠분 | 15.1⁠초 | 7.9⁠초 | 4⁠분 7⁠초<br>(L6-08) | 30.1 ‡ |
| 16 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 1⁠시⁠간 11⁠분 | 23⁠분 | 24⁠분 | 23⁠분 | 8.3⁠초 | 6.0⁠초 | 1⁠분 0⁠초<br>(L6-08) | 20.8 ‡ |
| 17 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 4⁠시⁠간 3⁠분 | 1⁠시⁠간 19⁠분 | 1⁠시⁠간 18⁠분 | 1⁠시⁠간 26⁠분 | 28.5⁠초 | 7.9⁠초 | 9⁠분 21⁠초<br>(L6-08) | 205.1 ‡ |
| 18 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 1⁠시⁠간 7⁠분 | 21⁠분 | 22⁠분 | 24⁠분 | 7.9⁠초 | 4.0⁠초 | 2⁠분 25⁠초<br>(L6-12) | 105.7 ‡ |
| 19 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 1⁠시⁠간 27⁠분 | 29⁠분 | 30⁠분 | 28⁠분 | 10.3⁠초 | 7.2⁠초 | 1⁠분 0⁠초<br>(L6-27) | 26.1 ‡ |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 1⁠시⁠간 8⁠분 | 23⁠분 | 22⁠분 | 23⁠분 | 8.0⁠초 | 6.3⁠초 | 55.9⁠초<br>(L6-27) | 25.6 ‡ |
| 21 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 7⁠시⁠간 35⁠분 | 2⁠시⁠간 27⁠분 | 2⁠시⁠간 35⁠분 | 2⁠시⁠간 33⁠분 | 53.5⁠초 | 15.4⁠초 | 13⁠분 38⁠초<br>(L5-33) | 41.6 ‡ |
| 22 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 10⁠시⁠간 54⁠분 | 3⁠시⁠간 24⁠분 | 3⁠시⁠간 45⁠분 | 3⁠시⁠간 45⁠분 | 1⁠분 17⁠초 | 15.7⁠초 | 18⁠분 6⁠초<br>(L5-26) | 278.7 |
| 23 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 32⁠시⁠간 14⁠분 | 10⁠시⁠간 0⁠분 | 11⁠시⁠간 19⁠분 | 10⁠시⁠간 55⁠분 | 3⁠분 48⁠초 | 45.1⁠초 | 69⁠분 46⁠초<br>(L5-26) | 95.3 |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 2⁠시⁠간 54⁠분 | 59⁠분 | 58⁠분 | 56⁠분 | 20.4⁠초 | 12.5⁠초 | 2⁠분 27⁠초<br>(L6-27) | 39.0 ‡ |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 1⁠시⁠간 55⁠분 | 38⁠분 | 38⁠분 | 39⁠분 | 13.5⁠초 | 10.8⁠초 | 50.0⁠초<br>(L6-04) | 37.5 ‡ |

### 출력 토큰

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 최⁠대 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 315,970 | 620 | 170 | 7,663 |
| 🥈 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 565,170 | 1,108 | 381 | 16,093 |
| 🥉 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 358,825 | 704 | 178 | 8,475 |
| 4 | [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 432,489 | 848 | 323 | 11,286 |
| 5 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 201,675 | 395 | 135 | 6,344 |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 269,120 | 528 | 152 | 7,607 |
| 7 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 206,551 | 405 | 134 | 4,314 |
| 8 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 1,191,209 | 2,336 | 944 | 37,714 |
| 9 | [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 4,744,350 | 9,303 | 3,068 | 120,931 |
| 10 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 747,789 | 1,466 | 609 | 23,859 |
| 11 | [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 369,106 | 724 | 280 | 9,329 |
| 12 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 5,279,802 | 10,353 | 2,922 | 128,000 |
| 13 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 3,987,344 | 7,818 | 1,932 | 128,000 |
| 14 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 5,121,225 | 10,042 | 3,208 | 226,350 |
| 15 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 321,080 | 630 | 202 | 13,483 |
| 16 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 128,491 | 252 | 112 | 2,744 |
| 17 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 3,346,892 | 6,563 | 1,590 | 128,000 |
| 18 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 491,122 | 963 | 428 | 18,395 |
| 19 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 189,264 | 371 | 162 | 3,020 |
| 20 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 143,967 | 282 | 132 | 2,870 |
| 21 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 1,386,144 | 2,718 | 617 | 45,270 |
| 22 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 10,521,321 | 20,630 | 3,924 | 393,216 |
| 23 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 10,259,861 | 20,117 | 4,286 | 308,616 |
| 24 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 468,457 | 919 | 452 | 7,938 |
| 25 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 288,971 | 567 | 372 | 2,724 |

추론 과정까지 포함한 토큰 수입니다. 모델마다 토큰을 나누는 방식이 달라 글자 수와 비례하지 않습니다.

## 난이도별 평균 통과

통과 문항 수의 3회 평균입니다. 난이도 아래 숫자는 문항 수이며 L1이 가장 쉽고 L6이 가장 어렵습니다.

| 구⁠성 | L1 · 하⁠<br>18 | L2 · 중⁠하⁠<br>20 | L3 · 중⁠<br>24 | L4 · 중⁠상⁠<br>33 | L5 · 상⁠<br>48 | L6 · 최⁠상⁠<br>27 | 합⁠계⁠<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 33.0 | 48.0 | 27.0 | 170.0 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 18.0 | 19.7 | 24.0 | 33.0 | 48.0 | 27.0 | 169.7 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 33.0 | 47.7 | 26.3 | 169.0 |
| [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 18.0 | 19.7 | 24.0 | 32.3 | 48.0 | 26.7 | 168.7 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 33.0 | 48.0 | 25.3 | 168.3 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 32.7 | 47.7 | 26.0 | 168.3 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 32.7 | 47.3 | 26.0 | 168.0 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 33.0 | 46.3 (+1.7) | 26.0 (+1.0) | 167.3 (+2.7) |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 32.3 (+0.3) | 45.7 | 26.0 | 166.0 (+0.3) |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 31.7 (+1.3) | 45.7 (+2.0) | 26.0 (+1.0) | 165.3 (+4.3) |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 18.0 | 19.3 | 22.0 (+0.7) | 31.3 (+0.7) | 46.7 (+0.7) | 27.0 | 164.3 (+2.0) |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 32.7 (+0.3) | 46.3 | 23.0 (+0.7) | 164.0 (+1.0) |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 18.0 | 19.7 (+0.3) | 24.0 | 32.0 (+0.3) | 45.7 | 24.0 (+0.3) | 163.3 (+1.0) |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 18.0 | 20.0 | 23.3 | 33.0 | 44.7 | 24.3 | 163.3 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 23.7 | 32.0 | 45.7 | 23.7 | 163.0 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 33.0 | 46.0 | 21.7 | 162.7 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 18.0 | 19.7 | 23.7 | 29.7 (+0.3) | 45.7 | 24.3 (+0.3) | 161.0 (+0.7) |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 18.0 | 19.7 | 24.0 | 30.0 (+3.0) | 42.3 (+3.7) | 23.0 (+2.7) | 157.0 (+9.3) |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 22.7 | 30.7 | 42.0 | 20.0 (+1.0) | 153.3 (+1.0) |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 24.0 | 31.3 | 40.7 | 17.0 (+0.7) | 151.0 (+0.7) |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 18.0 | 19.7 | 22.0 | 29.3 (+1.3) | 35.7 (+1.0) | 16.7 | 141.3 (+2.3) |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 17.7 | 18.7 | 19.7 (+0.3) | 27.0 (+1.0) | 35.7 (+0.7) | 16.3 (+0.7) | 135.0 (+2.7) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 17.3 | 17.0 | 21.0 (+1.0) | 25.7 (+0.7) | 34.7 (+1.3) | 16.0 (+1.3) | 131.7 (+4.3) |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 18.0 | 20.0 | 20.7 | 26.7 (+0.7) | 29.3 (+1.0) | 11.7 | 126.3 (+1.7) |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 18.0 | 18.0 | 21.0 | 25.3 (+0.7) | 24.3 (+0.7) | 10.3 | 117.0 (+1.3) |

## 난이도별 다수결 통과

3회 중 2회 이상 맞힌 문항 수입니다.

| 구⁠성 | L1 · 하⁠<br>18 | L2 · 중⁠하⁠<br>20 | L3 · 중⁠<br>24 | L4 · 중⁠상⁠<br>33 | L5 · 상⁠<br>48 | L6 · 최⁠상⁠<br>27 | 합⁠계⁠<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 48 | 27 | 169 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 47 | 27 | 169 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 47 | 27 | 169 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 46 | 26 | 166 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 18 | 19 | 22 | 32 | 47 | 27 | 165 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 47 | 23 | 165 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 47 | 24 | 165 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 18 | 20 | 24 | 33 | 46 | 26 | 167 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 46 | 25 | 166 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 47 | 21 | 163 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 31 | 48 | 24 | 165 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 30 | 43 | 25 | 160 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 32 | 42 | 21 | 156 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 42 | 17 | 153 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 28 | 35 | 16 | 140 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 29 | 37 | 18 | 145 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 17 | 19 | 22 | 27 | 38 | 17 | 140 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 18 | 20 | 22 | 28 | 30 | 14 | 132 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 18 | 18 | 22 | 27 | 28 | 10 | 123 |

## 난이도별 만장일치 통과 (3/3)

3회 모두 맞힌 문항 수입니다. 평균보다 많이 낮으면 회차마다 결과가 흔들린다는 뜻입니다.

| 구⁠성 | L1 · 하⁠<br>18 | L2 · 중⁠하⁠<br>20 | L3 · 중⁠<br>24 | L4 · 중⁠상⁠<br>33 | L5 · 상⁠<br>48 | L6 · 최⁠상⁠<br>27 | 합⁠계⁠<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md)<br><sup>v4.3</sup> | 18 | 19 | 24 | 33 | 48 | 27 | 169 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 47 | 25 | 167 |
| [Claude Opus 5.6 (high)](models/opus56-high.md)<br><sup>v4.3</sup> | 18 | 19 | 24 | 32 | 48 | 26 | 167 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 22 | 165 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 47 | 24 | 165 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 46 | 24 | 164 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 45 | 24 | 164 |
| [Muse Glimmer 1.5<br>+ DFlash](models/glimmer-dflash.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 31 | 42 | 24 | 159 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 31 | 43 | 25 | 161 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md)<br><sup>v4.3</sup> | 18 | 19 | 21 | 30 | 45 | 27 | 160 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 44 | 21 | 159 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 18 | 19 | 24 | 31 | 43 | 23 | 158 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | 18 | 20 | 22 | 33 | 41 | 21 | 155 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 30 | 44 | 21 | 156 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 43 | 19 | 157 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 18 | 19 | 23 | 25 | 41 | 23 | 149 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 18 | 19 | 24 | 28 | 37 | 19 | 145 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 18 | 20 | 21 | 28 | 40 | 17 | 144 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 29 | 38 | 15 | 144 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 18 | 19 | 19 | 28 | 27 | 12 | 123 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 17 | 16 | 12 | 20 | 26 | 8 | 99 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 17 | 13 | 18 | 17 | 19 | 8 | 92 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 18 | 20 | 16 | 21 | 21 | 6 | 102 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 18 | 16 | 17 | 20 | 10 | 6 | 87 |

소요시간은 3회 응답 시간의 합이고 tok/s는 문항별 생성 속도의 중앙값입니다. ‡는 출력 토큰 수를 전체 응답 시간으로 나눈 값입니다. 클라우드 모델은 대기·통신 시간, muse-inference는 입력 처리 시간이 들어 있어 다른 로컬 구성과 직접 비교할 수 없습니다. 메모리는 서버 프로세스 RSS의 최댓값과 512 GiB 대비 비율입니다.
