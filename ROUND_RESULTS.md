한국어 · [English](ROUND_RESULTS.en.md)

# v4.3 회차별 점수

[← 메인](README.md) · [Open Weight 순위](docs/open-weight.md) · [전체 순위 (클라우드 포함)](docs/overall.md) · [코딩 순위](docs/coding.md) · [추론 순위](docs/reasoning.md) · [요약 순위](docs/summary.md) · [분류 순위](docs/classification.md) · [모델별 상세](docs/models.md) · [난이도·속도·메모리](docs/performance.md) · **v4.3 회차별 점수** · [시험 내용과 측정 방법](docs/method.md)

170문항을 모두 풀고 채점까지 끝난 회차의 통과 수입니다. 지금까지 90회 중 75회가 끝났습니다.

한 회차 점수는 잠정 결과이며 표의 순서는 순위와 무관합니다. 3회 평균은 회차별 통과 수의 평균, 다수결은 2회 이상, 만장일치는 3회 모두 통과한 문항 수입니다([설명](#평균-다수결-만장일치란)). 순위는 [Open Weight 순위](docs/open-weight.md)와 [전체 순위](docs/overall.md)에 있습니다.

이름 아래 **v4.3** 표시가 있는 구성은 v4.3에서 문구가 바뀐 59문항을 새로 풀고, 문구가 같은 111문항은 v4.2 결과를 그대로 쓴 점수입니다. 표시가 없는 구성은 v4.2 점수라 조건이 조금 다릅니다.

| 구⁠성 | 엔⁠진 | 1⁠회 | 2⁠회 | 3⁠회 | 3⁠회 평⁠균 | 다⁠수⁠결 | 만⁠장⁠일⁠치 (3/3) | 상⁠태 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.md)<br><sup>v4.3</sup> | Splash 1.8.1 | 128 | 139 | 138 | **135.0** (+2.7) | 145 | 99 | 3⁠회 완⁠료 |
| [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.md)<br><sup>v4.3</sup> | llama.cpp b13146 | 134 | 129 | 132 | **131.7** (+4.3) | 140 | 92 | 3⁠회 완⁠료 |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | muse‑inference 0.1.0rc7 | 163 | 163 | 164 | **163.3** | 167 | 155 | 3⁠회 완⁠료 |
| [Muse Glimmer 1.5<br>+ DFlash](docs/models/glimmer-dflash.md)<br><sup>v4.3</sup> | llama.cpp b13494 | 163 | 169 | 166 | **166.0** (+0.3) | 169 | 159 | 3⁠회 완⁠료 |
| Muse Glimmer 1.5 | llama.cpp b13494 | 미⁠완⁠료 | 미⁠완⁠료 | 미⁠완⁠료 | - | - | - | 결⁠과 없⁠음 |
| Mistral 5 Nano | llama.cpp b13494 | 미⁠완⁠료 | 미⁠완⁠료 | 미⁠완⁠료 | - | - | - | 결⁠과 없⁠음 |
| Qwen3.8 Flash Next | llama.cpp b13146 | 미⁠완⁠료 | 미⁠완⁠료 | 미⁠완⁠료 | - | - | - | 결⁠과 없⁠음 |
| Mistral 5 Flash | llama.cpp b13494 | 미⁠완⁠료 | 미⁠완⁠료 | 미⁠완⁠료 | - | - | - | 결⁠과 없⁠음 |
| DeepSeek V4.1 Flash 12.14 | llama.cpp b13494 | 미⁠완⁠료 | 미⁠완⁠료 | 미⁠완⁠료 | - | - | - | 결⁠과 없⁠음 |
| [GPT‑6 Luna (medium)](docs/models/gpt6-luna-medium.md)<br><sup>v4.3</sup> | OpenAI Cloud | 114 | 119 | 118 | **117.0** (+1.3) | 123 | 87 | 3⁠회 완⁠료 |
| [GPT‑6 Luna (high)](docs/models/gpt6-luna-high.md)<br><sup>v4.3</sup> | OpenAI Cloud | 124 | 123 | 132 | **126.3** (+1.7) | 132 | 102 | 3⁠회 완⁠료 |
| [GPT‑6 Luna (xhigh)](docs/models/gpt6-luna-xhigh.md)<br><sup>v4.3</sup> | OpenAI Cloud | 139 | 143 | 142 | **141.3** (+2.3) | 140 | 123 | 3⁠회 완⁠료 |
| [GPT‑6.1 Terra (medium)](docs/models/gpt61-terra-medium.md)<br><sup>v4.3</sup> | OpenAI Cloud | 150 | 150 | 153 | **151.0** (+0.7) | 153 | 144 | 3⁠회 완⁠료 |
| [GPT‑6.1 Terra (high)](docs/models/gpt61-terra-high.md)<br><sup>v4.3</sup> | OpenAI Cloud | 155 | 151 | 154 | **153.3** (+1.0) | 156 | 144 | 3⁠회 완⁠료 |
| [GPT‑6.1 Terra (xhigh)](docs/models/gpt61-terra-xhigh.md)<br><sup>v4.3</sup> | OpenAI Cloud | 166 | 163 | 160 | **163.0** | 166 | 156 | 3⁠회 완⁠료 |
| [Claude Haiku 5.5 (medium)](docs/models/haiku55-medium.md)<br><sup>v4.3</sup> | Anthropic Cloud | 162 | 163 | 158 | **161.0** (+0.7) | 165 | 149 | 3⁠회 완⁠료 |
| [Claude Haiku 5.5 (high)](docs/models/haiku55-high.md)<br><sup>v4.3</sup> | Anthropic Cloud | 163 | 162 | 165 | **163.3** (+1.0) | 165 | 158 | 3⁠회 완⁠료 |
| [Claude Haiku 5.5 (xhigh)](docs/models/haiku55-xhigh.md)<br><sup>v4.3</sup> | Anthropic Cloud | 164 | 164 | 164 | **164.0** (+1.0) | 165 | 159 | 3⁠회 완⁠료 |
| [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.md)<br><sup>v4.3</sup> | OpenAI Cloud | 169 | 169 | 167 | **168.3** | 170 | 165 | 3⁠회 완⁠료 |
| [Claude Sonnet 5.6 (medium)](docs/models/sonnet56-medium.md)<br><sup>v4.3</sup> | Anthropic Cloud | 156 | 159 | 156 | **157.0** (+9.3) | 160 | 145 | 3⁠회 완⁠료 |
| [GPT‑6.3 Astra (medium)](docs/models/gpt63-astra-medium.md)<br><sup>v4.3</sup> | OpenAI Cloud | 164 | 163 | 161 | **162.7** | 163 | 157 | 3⁠회 완⁠료 |
| [Claude Opus 5.6 (medium)](docs/models/opus56-medium.md)<br><sup>v4.3</sup> | Anthropic Cloud | 164 | 164 | 165 | **164.3** (+2.0) | 165 | 160 | 3⁠회 완⁠료 |
| [GPT‑6.2 Sol (high)](docs/models/gpt62-sol-high.md)<br><sup>v4.3</sup> | OpenAI Cloud | 169 | 169 | 167 | **168.3** | 170 | 165 | 3⁠회 완⁠료 |
| [Claude Sonnet 5.6 (high)](docs/models/sonnet56-high.md)<br><sup>v4.3</sup> | Anthropic Cloud | 164 | 165 | 167 | **165.3** (+4.3) | 166 | 161 | 3⁠회 완⁠료 |
| [GPT‑6.3 Astra (high)](docs/models/gpt63-astra-high.md)<br><sup>v4.3</sup> | OpenAI Cloud | 167 | 167 | 170 | **168.0** | 170 | 164 | 3⁠회 완⁠료 |
| [Claude Opus 5.6 (high)](docs/models/opus56-high.md)<br><sup>v4.3</sup> | Anthropic Cloud | 169 | 167 | 170 | **168.7** | 169 | 167 | 3⁠회 완⁠료 |
| [GPT‑6.2 Sol (xhigh)](docs/models/gpt62-sol-xhigh.md)<br><sup>v4.3</sup> | OpenAI Cloud | 168 | 170 | 169 | **169.0** | 170 | 167 | 3⁠회 완⁠료 |
| [Claude Sonnet 5.6 (xhigh)](docs/models/sonnet56-xhigh.md)<br><sup>v4.3</sup> | Anthropic Cloud | 168 | 168 | 166 | **167.3** (+2.7) | 169 | 164 | 3⁠회 완⁠료 |
| [GPT‑6.3 Astra (xhigh)](docs/models/gpt63-astra-xhigh.md)<br><sup>v4.3</sup> | OpenAI Cloud | 170 | 170 | 170 | **170.0** | 170 | 170 | 3⁠회 완⁠료 |
| [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.md)<br><sup>v4.3</sup> | Anthropic Cloud | 170 | 170 | 169 | **169.7** | 170 | 169 | 3⁠회 완⁠료 |

## 평균, 다수결, 만장일치란?

평균은 170문항을 3번 풀어 **회차마다 통과한 문항 수를 더하고 3으로 나눈 값**입니다. 소수 첫째 자리까지 표시하며 순위는 반올림하기 전 값으로 매깁니다. 영역별·난이도별 점수도 같은 방식이라, 반올림 때문에 더한 값이 전체와 0.1~0.2 다를 수 있습니다.

| 예⁠시 | 1⁠회 | 2⁠회 | 3⁠회 | 3⁠회 평⁠균 |
| --- | --- | --- | --- | --- |
| A | 160 | 163 | 161 | 161.3 |

- **다수결:** 3번 중 2번 이상 맞힌 문항 수입니다. 회차마다 틀린 문항이 다르면 각 회차 점수보다 높을 수 있습니다.
- **만장일치 (3/3):** 3번 모두 맞힌 문항 수이며, 평균과 차이가 클수록 회차마다 결과가 흔들린다는 뜻입니다.

순위와 대표 점수에는 평균만 씁니다.
