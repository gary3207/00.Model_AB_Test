한국어 · [English](overall.en.md)

# 전체 순위 (클라우드 포함)

[← 메인](../README.md) · [Open Weight 순위](open-weight.md) · **전체 순위 (클라우드 포함)** · [코딩 순위](coding.md) · [추론 순위](reasoning.md) · [요약 순위](summary.md) · [분류 순위](classification.md) · [모델별 상세](models.md) · [난이도·속도·메모리](performance.md) · [v4.3 회차별 점수](../ROUND_RESULTS.md) · [시험 내용과 측정 방법](method.md)

비교용 클라우드 모델까지 모두 넣은 순위입니다. 로컬 구성의 메모리와 설정값은 [Open Weight 순위](open-weight.md)에 있습니다.

순위는 **다수결 통과 수 → 형식만 틀린 정답 수 → 소요시간(짧은 순) → tok/s(빠른 순)**입니다. `(+10)`은 내용은 정답인데 제출 형식만 틀려, 형식까지 인정하면 통과할 문항이 10개 더 있다는 뜻입니다. 통과 수에는 넣지 않습니다.

이름 아래 **v4.3** 표시가 있는 구성은 v4.3에서 문구가 바뀐 59문항을 새로 풀고, 문구가 같은 111문항은 v4.2 결과를 그대로 쓴 점수입니다. 표시가 없는 구성은 v4.2 점수라 조건이 조금 다릅니다.

## 종합 순위

| 순⁠위 | 구⁠성 | 코⁠딩⁠<br>60 | 추⁠론⁠<br>50 | 요⁠약⁠<br>30 | 분⁠류⁠<br>30 | 전⁠체⁠<br>170 | 총 소⁠요⁠시⁠간 | tok/s | 메⁠모⁠리 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md) | 60 | 50 | 30 | 30 | **170** | 1⁠시⁠간 26⁠분 | 94.9 ‡ | — |
| 🥈 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 60 | 50 | 30 | 30 | **170** | 1⁠시⁠간 28⁠분 | 26.7 ‡ | — |
| 🥉 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md) | 60 | 50 | 30 | 30 | **170** | 2⁠시⁠간 29⁠분 | 26.6 ‡ | — |
| 4 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 59 (+1) | 50 | 30 | 30 | **169** (+1) | 2⁠시⁠간 9⁠분 | 135.5 ‡ | — |
| 5 | [Claude Opus 5.6 (high)](models/opus56-high.md) | 60 | 50 | 30 | 29 | **169** | 1⁠시⁠간 10⁠분 | 85.4 ‡ | — |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md) | 60 | 49 | 30 | 30 | **169** | 1⁠시⁠간 56⁠분 | 26.9 ‡ | — |
| 7 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md) | 60 | 49 | 30 | 30 | **169** | 3⁠시⁠간 0⁠분 | 19.6 ‡ | — |
| 8 | [Claude Opus 5.6 (medium)](models/opus56-medium.md) | 60 | 49 | 30 | 28 | **167** | 1⁠시⁠간 4⁠분 | 77.4 ‡ | — |
| 9 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md) | 60 | 47 | 30 | 30 | **167** | 2⁠시⁠간 8⁠분 | 18.9 ‡ | — |
| 10 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md) | 60 | 49 | 29 | 29 | **167** | 21⁠시⁠간 12⁠분 | 77.1 ‡ | 19.6 GiB<br>(3.8%) |
| 11 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 56 (+4) | 50 | 30 | 30 | **166** (+4) | 1⁠시⁠간 32⁠분 | 116.9 ‡ | — |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 60 | 46 | 30 | 30 | **166** | 2⁠시⁠간 8⁠분 | 30.1 ‡ | — |
| 13 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 60 | 48 | 28 (+1) | 29 | **165** (+1) | 4⁠시⁠간 3⁠분 | 205.1 ‡ | — |
| 14 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 60 | 47 | 28 (+1) | 30 | **165** (+1) | 6⁠시⁠간 7⁠분 | 217.1 ‡ | — |
| 15 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 60 | 46 | 29 | 30 | **165** | 4⁠시⁠간 42⁠분 | 216.2 ‡ | — |
| 16 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md) | 60 | 44 | 30 | 29 | **163** | 1⁠시⁠간 18⁠분 | 19.8 ‡ | — |
| 17 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 51 (+9) | 49 | 30 | 30 | **160** (+9) | 1⁠시⁠간 7⁠분 | 105.7 ‡ | — |
| 18 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 60 | 37 | 29 (+1) | 30 | **156** (+1) | 1⁠시⁠간 27⁠분 | 26.1 ‡ | — |
| 19 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 60 | 37 | 29 (+1) | 27 | **153** (+1) | 1⁠시⁠간 8⁠분 | 25.6 ‡ | — |
| 20 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 52 (+1) | 37 (+1) | 29 | 26 (+1) | **144** (+3) | 10⁠시⁠간 54⁠분 | 278.7 | 38.5 GiB<br>(7.5%) |
| 21 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 52 (+1) | 36 (+1) | 26 (+4) | 26 | **140** (+6) | 32⁠시⁠간 14⁠분 | 95.3 | 51.7 GiB<br>(10.1%) |
| 22 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 57 | 33 | 27 | 22 (+3) | **139** (+3) | 7⁠시⁠간 35⁠분 | 41.6 ‡ | — |
| 23 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 57 | 28 | 25 | 22 (+2) | **132** (+2) | 2⁠시⁠간 54⁠분 | 39.0 ‡ | — |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 50 | 27 | 29 | 16 (+2) | **122** (+2) | 1⁠시⁠간 55⁠분 | 37.5 ‡ | — |

### 점수

| 순⁠위 | 구⁠성 | 추⁠론 강⁠도 | 통⁠과 / 170 | 1⁠회 | 2⁠회 | 3⁠회 | 3/3 통⁠과 | 형⁠식⁠만 틀⁠림 | 실⁠제 오⁠답 | 답 미⁠완⁠성 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md) | xhigh | **170** | 170 | 170 | 169 | 169 | 0 | 1 | 0 |
| 🥈 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | medium | **170** | 169 | 169 | 167 | 165 | 0 | 5 | 0 |
| 🥉 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md) | xhigh | **170** | 170 | 169 | 169 | 168 | 0 | 2 | 0 |
| 4 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | xhigh | **169** (+1) | 168 | 168 | 166 | 164 | 8 | 0 | 0 |
| 5 | [Claude Opus 5.6 (high)](models/opus56-high.md) | high | **169** | 169 | 168 | 169 | 167 | 0 | 4 | 0 |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md) | high | **169** | 169 | 168 | 168 | 166 | 0 | 5 | 0 |
| 7 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md) | xhigh | **169** | 169 | 170 | 169 | 169 | 0 | 2 | 0 |
| 8 | [Claude Opus 5.6 (medium)](models/opus56-medium.md) | medium | **167** | 167 | 165 | 166 | 163 | 2 | 10 | 0 |
| 9 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md) | high | **167** | 169 | 167 | 168 | 167 | 0 | 6 | 0 |
| 10 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md) | xhigh | **167** | 161 | 162 | 163 | 151 | 1 | 20 | 3 |
| 11 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | high | **166** (+4) | 164 | 165 | 167 | 161 | 13 | 1 | 0 |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | xhigh | **166** | 166 | 163 | 160 | 156 | 0 | 21 | 0 |
| 13 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | medium | **165** (+1) | 162 | 163 | 158 | 149 | 2 | 22 | 3 |
| 14 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | xhigh | **165** (+1) | 164 | 164 | 164 | 159 | 3 | 6 | 9 |
| 15 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | high | **165** | 163 | 162 | 165 | 158 | 3 | 8 | 9 |
| 16 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md) | medium | **163** | 161 | 166 | 164 | 160 | 0 | 19 | 0 |
| 17 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | medium | **160** (+9) | 156 | 159 | 156 | 145 | 28 | 11 | 0 |
| 18 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | high | **156** (+1) | 155 | 151 | 154 | 144 | 3 | 47 | 0 |
| 19 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | medium | **153** (+1) | 150 | 150 | 153 | 144 | 2 | 55 | 0 |
| 20 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | xhigh | **144** (+3) | 128 | 139 | 137 | 99 | 8 | 97 | 1 |
| 21 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | xhigh | **140** (+6) | 134 | 129 | 132 | 92 | 13 | 102 | 0 |
| 22 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | xhigh | **139** (+3) | 138 | 142 | 141 | 122 | 7 | 82 | 0 |
| 23 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | high | **132** (+2) | 124 | 122 | 132 | 102 | 5 | 127 | 0 |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | medium | **122** (+2) | 113 | 118 | 118 | 87 | 4 | 157 | 0 |

형식만 틀림·실제 오답·답 미완성은 3회를 더한 횟수입니다.

### 소요시간과 속도

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 1⁠회 | 2⁠회 | 3⁠회 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 가⁠장 긴 문⁠항 | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md) | 1⁠시⁠간 26⁠분 | 29⁠분 | 29⁠분 | 28⁠분 | 10.2⁠초 | 4.4⁠초 | 2⁠분 28⁠초<br>(L6-08) | 94.9 ‡ |
| 🥈 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 1⁠시⁠간 28⁠분 | 29⁠분 | 30⁠분 | 29⁠분 | 10.4⁠초 | 5.6⁠초 | 2⁠분 14⁠초<br>(L6-08) | 26.7 ‡ |
| 🥉 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md) | 2⁠시⁠간 29⁠분 | 50⁠분 | 48⁠분 | 50⁠분 | 17.5⁠초 | 8.1⁠초 | 4⁠분 24⁠초<br>(L6-08) | 26.6 ‡ |
| 4 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 2⁠시⁠간 9⁠분 | 44⁠분 | 42⁠분 | 43⁠분 | 15.1⁠초 | 6.9⁠초 | 3⁠분 45⁠초<br>(L6-12) | 135.5 ‡ |
| 5 | [Claude Opus 5.6 (high)](models/opus56-high.md) | 1⁠시⁠간 10⁠분 | 24⁠분 | 23⁠분 | 23⁠분 | 8.3⁠초 | 4.1⁠초 | 1⁠분 53⁠초<br>(L6-08) | 85.4 ‡ |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md) | 1⁠시⁠간 56⁠분 | 40⁠분 | 38⁠분 | 38⁠분 | 13.7⁠초 | 7.1⁠초 | 2⁠분 49⁠초<br>(L6-08) | 26.9 ‡ |
| 7 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md) | 3⁠시⁠간 0⁠분 | 56⁠분 | 1⁠시⁠간 1⁠분 | 1⁠시⁠간 3⁠분 | 21.2⁠초 | 10.1⁠초 | 4⁠분 56⁠초<br>(L5-01) | 19.6 ‡ |
| 8 | [Claude Opus 5.6 (medium)](models/opus56-medium.md) | 1⁠시⁠간 4⁠분 | 21⁠분 | 21⁠분 | 21⁠분 | 7.5⁠초 | 3.5⁠초 | 1⁠분 49⁠초<br>(L6-08) | 77.4 ‡ |
| 9 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md) | 2⁠시⁠간 8⁠분 | 41⁠분 | 42⁠분 | 45⁠분 | 15.0⁠초 | 8.5⁠초 | 3⁠분 3⁠초<br>(L5-28) | 18.9 ‡ |
| 10 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md) | 21⁠시⁠간 12⁠분 | 6⁠시⁠간 48⁠분 | 7⁠시⁠간 10⁠분 | 7⁠시⁠간 15⁠분 | 2⁠분 30⁠초 | 46.4⁠초 | 28⁠분 53⁠초<br>(L6-12) | 77.1 ‡ |
| 11 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 1⁠시⁠간 32⁠분 | 31⁠분 | 30⁠분 | 30⁠분 | 10.8⁠초 | 5.0⁠초 | 2⁠분 49⁠초<br>(L6-08) | 116.9 ‡ |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 2⁠시⁠간 8⁠분 | 42⁠분 | 44⁠분 | 42⁠분 | 15.1⁠초 | 7.9⁠초 | 4⁠분 7⁠초<br>(L6-08) | 30.1 ‡ |
| 13 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 4⁠시⁠간 3⁠분 | 1⁠시⁠간 19⁠분 | 1⁠시⁠간 18⁠분 | 1⁠시⁠간 26⁠분 | 28.5⁠초 | 7.9⁠초 | 9⁠분 21⁠초<br>(L6-08) | 205.1 ‡ |
| 14 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 6⁠시⁠간 7⁠분 | 2⁠시⁠간 4⁠분 | 2⁠시⁠간 7⁠분 | 1⁠시⁠간 56⁠분 | 43.1⁠초 | 12.8⁠초 | 9⁠분 22⁠초<br>(L6-08) | 217.1 ‡ |
| 15 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 4⁠시⁠간 42⁠분 | 1⁠시⁠간 34⁠분 | 1⁠시⁠간 32⁠분 | 1⁠시⁠간 36⁠분 | 33.2⁠초 | 9.1⁠초 | 9⁠분 4⁠초<br>(L5-33) | 216.2 ‡ |
| 16 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md) | 1⁠시⁠간 18⁠분 | 25⁠분 | 26⁠분 | 26⁠분 | 9.1⁠초 | 6.0⁠초 | 1⁠분 52⁠초<br>(L6-12) | 19.8 ‡ |
| 17 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 1⁠시⁠간 7⁠분 | 21⁠분 | 22⁠분 | 24⁠분 | 7.9⁠초 | 4.0⁠초 | 2⁠분 25⁠초<br>(L6-12) | 105.7 ‡ |
| 18 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 1⁠시⁠간 27⁠분 | 29⁠분 | 30⁠분 | 28⁠분 | 10.3⁠초 | 7.2⁠초 | 1⁠분 0⁠초<br>(L6-27) | 26.1 ‡ |
| 19 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 1⁠시⁠간 8⁠분 | 23⁠분 | 22⁠분 | 23⁠분 | 8.0⁠초 | 6.3⁠초 | 55.9⁠초<br>(L6-27) | 25.6 ‡ |
| 20 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 10⁠시⁠간 54⁠분 | 3⁠시⁠간 24⁠분 | 3⁠시⁠간 45⁠분 | 3⁠시⁠간 45⁠분 | 1⁠분 17⁠초 | 15.7⁠초 | 18⁠분 6⁠초<br>(L5-26) | 278.7 |
| 21 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 32⁠시⁠간 14⁠분 | 10⁠시⁠간 0⁠분 | 11⁠시⁠간 19⁠분 | 10⁠시⁠간 55⁠분 | 3⁠분 48⁠초 | 45.1⁠초 | 69⁠분 46⁠초<br>(L5-26) | 95.3 |
| 22 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 7⁠시⁠간 35⁠분 | 2⁠시⁠간 27⁠분 | 2⁠시⁠간 35⁠분 | 2⁠시⁠간 33⁠분 | 53.5⁠초 | 15.4⁠초 | 13⁠분 38⁠초<br>(L5-33) | 41.6 ‡ |
| 23 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 2⁠시⁠간 54⁠분 | 59⁠분 | 58⁠분 | 56⁠분 | 20.4⁠초 | 12.5⁠초 | 2⁠분 27⁠초<br>(L6-27) | 39.0 ‡ |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 1⁠시⁠간 55⁠분 | 38⁠분 | 38⁠분 | 39⁠분 | 13.5⁠초 | 10.8⁠초 | 50.0⁠초<br>(L6-04) | 37.5 ‡ |

### 출력 토큰

| 순⁠위 | 구⁠성 | 3⁠회 합⁠계 | 문⁠항 평⁠균 | 문⁠항 중⁠앙⁠값 | 최⁠대 |
| --- | --- | --- | --- | --- | --- |
| 🥇 | [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md) | 563,262 | 1,104 | 380 | 17,084 |
| 🥈 | [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 201,675 | 395 | 135 | 6,344 |
| 🥉 | [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md) | 359,844 | 706 | 176 | 13,058 |
| 4 | [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 1,191,209 | 2,336 | 944 | 37,714 |
| 5 | [Claude Opus 5.6 (high)](models/opus56-high.md) | 435,681 | 854 | 323 | 12,445 |
| 6 | [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md) | 272,662 | 535 | 155 | 8,259 |
| 7 | [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md) | 313,678 | 615 | 167 | 7,663 |
| 8 | [Claude Opus 5.6 (medium)](models/opus56-medium.md) | 380,933 | 747 | 278 | 11,556 |
| 9 | [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md) | 211,469 | 415 | 138 | 4,263 |
| 10 | [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md) | 5,113,926 | 10,027 | 3,435 | 110,472 |
| 11 | [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 747,789 | 1,466 | 609 | 23,859 |
| 12 | [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 321,080 | 630 | 202 | 13,483 |
| 13 | [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 3,346,892 | 6,563 | 1,590 | 128,000 |
| 14 | [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 5,279,802 | 10,353 | 2,922 | 128,000 |
| 15 | [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 3,987,344 | 7,818 | 1,932 | 128,000 |
| 16 | [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md) | 130,544 | 256 | 110 | 4,035 |
| 17 | [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 491,122 | 963 | 428 | 18,395 |
| 18 | [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 189,264 | 371 | 162 | 3,020 |
| 19 | [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 143,967 | 282 | 132 | 2,870 |
| 20 | [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 10,521,321 | 20,630 | 3,924 | 393,216 |
| 21 | [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 10,259,861 | 20,117 | 4,286 | 308,616 |
| 22 | [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 1,386,144 | 2,718 | 617 | 45,270 |
| 23 | [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 468,457 | 919 | 452 | 7,938 |
| 24 | [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 288,971 | 567 | 372 | 2,724 |

추론 과정까지 포함한 토큰 수입니다. 모델마다 토큰을 나누는 방식이 달라 글자 수와 비례하지 않습니다.

## 난이도별 다수결 통과

3회 중 2회 이상 맞힌 문항 수입니다. 난이도 아래 숫자는 문항 수이며 L1이 가장 쉽고 L6이 가장 어렵습니다.

| 구⁠성 | L1 · 하⁠<br>18 | L2 · 중⁠하⁠<br>20 | L3 · 중⁠<br>24 | L4 · 중⁠상⁠<br>33 | L5 · 상⁠<br>48 | L6 · 최⁠상⁠<br>27 | 합⁠계⁠<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md) | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md) | 18 | 20 | 24 | 33 | 48 | 27 | 170 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 47 (+1) | 27 | 169 (+1) |
| [Claude Opus 5.6 (high)](models/opus56-high.md) | 18 | 20 | 24 | 32 | 48 | 27 | 169 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md) | 18 | 20 | 24 | 33 | 47 | 27 | 169 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md) | 18 | 20 | 24 | 33 | 48 | 26 | 169 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md) | 18 | 19 | 24 | 32 | 47 | 27 | 167 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md) | 18 | 20 | 24 | 33 | 48 | 24 | 167 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md) | 18 | 20 | 24 | 33 | 46 | 26 | 167 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 (+1) | 46 (+2) | 26 (+1) | 166 (+4) |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 46 | 25 | 166 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 31 | 48 | 24 (+1) | 165 (+1) |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 47 | 23 (+1) | 165 (+1) |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 47 | 24 | 165 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md) | 18 | 20 | 24 | 32 | 47 | 22 | 163 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 30 (+3) | 43 (+4) | 25 (+2) | 160 (+9) |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 32 | 42 | 21 (+1) | 156 (+1) |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 42 | 17 (+1) | 153 (+1) |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 29 (+2) | 36 (+1) | 18 | 144 (+3) |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 17 | 19 | 22 (+1) | 27 (+1) | 38 (+2) | 17 (+2) | 140 (+6) |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 28 (+2) | 34 (+1) | 16 | 139 (+3) |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 18 | 20 | 22 | 28 (+1) | 30 (+1) | 14 | 132 (+2) |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 18 | 18 | 22 | 27 (+1) | 27 (+1) | 10 | 122 (+2) |

## 난이도별 만장일치 통과 (3/3)

3회 모두 맞힌 문항 수입니다. 다수결보다 많이 낮으면 회차마다 결과가 흔들린다는 뜻입니다.

| 구⁠성 | L1 · 하⁠<br>18 | L2 · 중⁠하⁠<br>20 | L3 · 중⁠<br>24 | L4 · 중⁠상⁠<br>33 | L5 · 상⁠<br>48 | L6 · 최⁠상⁠<br>27 | 합⁠계⁠<br>170 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.6 (xhigh)](models/opus56-xhigh.md) | 18 | 19 | 24 | 33 | 48 | 27 | 169 |
| [GPT‑6.2 Sol (medium)](models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 48 | 22 | 165 |
| [GPT‑6.2 Sol (xhigh)](models/gpt62-sol-xhigh.md) | 18 | 20 | 24 | 33 | 47 | 26 | 168 |
| [Claude Sonnet 5.6 (xhigh)](models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 33 | 45 | 24 | 164 |
| [Claude Opus 5.6 (high)](models/opus56-high.md) | 18 | 19 | 24 | 32 | 48 | 26 | 167 |
| [GPT‑6.2 Sol (high)](models/gpt62-sol-high.md) | 18 | 20 | 24 | 32 | 46 | 26 | 166 |
| [GPT‑6.3 Astra (xhigh)](models/gpt63-astra-xhigh.md) | 18 | 20 | 24 | 33 | 48 | 26 | 169 |
| [Claude Opus 5.6 (medium)](models/opus56-medium.md) | 18 | 19 | 23 | 32 | 45 | 26 | 163 |
| [GPT‑6.3 Astra (high)](models/gpt63-astra-high.md) | 18 | 20 | 24 | 33 | 48 | 24 | 167 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](models/glimmer-muse.md) | 18 | 20 | 22 | 32 | 39 | 20 | 151 |
| [Claude Sonnet 5.6 (high)](models/sonnet56-high.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 31 | 43 | 25 | 161 |
| [GPT‑6.1 Terra (xhigh)](models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 23 | 30 | 44 | 21 | 156 |
| [Claude Haiku 5.5 (medium)](models/haiku55-medium.md)<br><sup>v4.3</sup> | 18 | 19 | 23 | 25 | 41 | 23 | 149 |
| [Claude Haiku 5.5 (xhigh)](models/haiku55-xhigh.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 32 | 44 | 21 | 159 |
| [Claude Haiku 5.5 (high)](models/haiku55-high.md)<br><sup>v4.3</sup> | 18 | 19 | 24 | 31 | 43 | 23 | 158 |
| [GPT‑6.3 Astra (medium)](models/gpt63-astra-medium.md) | 18 | 20 | 24 | 32 | 46 | 20 | 160 |
| [Claude Sonnet 5.6 (medium)](models/sonnet56-medium.md)<br><sup>v4.3</sup> | 18 | 19 | 24 | 28 | 37 | 19 | 145 |
| [GPT‑6.1 Terra (high)](models/gpt61-terra-high.md)<br><sup>v4.3</sup> | 18 | 20 | 21 | 28 | 40 | 17 | 144 |
| [GPT‑6.1 Terra (medium)](models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | 18 | 20 | 24 | 29 | 38 | 15 | 144 |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](models/qwen4-splash.md)<br><sup>v4.3</sup> | 17 | 16 | 12 | 20 | 26 | 8 | 99 |
| [Qwen4 35B A3B<br>+ LoRA](models/qwen4-lora.md)<br><sup>v4.3</sup> | 17 | 13 | 18 | 17 | 19 | 8 | 92 |
| [GPT‑6 Luna (xhigh)](models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | 18 | 19 | 19 | 28 | 26 | 12 | 122 |
| [GPT‑6 Luna (high)](models/gpt6-luna-high.md)<br><sup>v4.3</sup> | 18 | 20 | 16 | 21 | 21 | 6 | 102 |
| [GPT‑6 Luna (medium)](models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | 18 | 16 | 17 | 20 | 10 | 6 | 87 |

소요시간은 3회 응답 시간의 합이고 tok/s는 문항별 생성 속도의 중앙값입니다. ‡는 출력 토큰 수를 전체 응답 시간으로 나눈 값입니다. 클라우드 모델은 대기·통신 시간, muse-inference는 입력 처리 시간이 들어 있어 다른 로컬 구성과 직접 비교할 수 없습니다. 메모리는 서버 프로세스 RSS의 최댓값과 512 GiB 대비 비율입니다.
