[한국어](ROUND_RESULTS.md) · English

# v4.3 scores by round

[← Home](README.en.md) · [Open-weight rankings](docs/open-weight.en.md) · [Overall rankings (cloud included)](docs/overall.en.md) · [Coding rankings](docs/coding.en.md) · [Reasoning rankings](docs/reasoning.en.md) · [Summary rankings](docs/summary.en.md) · [Classification rankings](docs/classification.en.md) · [Model details](docs/models.en.md) · [Difficulty, speed and memory](docs/performance.en.md) · **v4.3 scores by round** · [Benchmark and method](docs/method.en.md)

Passes for rounds where all 170 questions were answered and graded. 75 of 90 rounds are done.

Single-round scores are provisional and the order is not a ranking. Average is the mean number of passes per round, majority counts questions passed in at least 2 rounds, and unanimous those passed in all 3 ([explained](#average-majority-and-unanimous)). See the [open-weight](docs/open-weight.en.md) and [overall](docs/overall.en.md) rankings.

Configurations marked **v4.3** re-answered the 59 questions reworded in v4.3 and keep their v4.2 results for the 111 unchanged questions. Unmarked configurations show v4.2 scores, so conditions differ slightly.

| Configuration | Engine | R1 | R2 | R3 | Average | Majority | Unanimous (3/3) | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md)<br><sup>v4.3</sup> | Splash 1.8.1 | 128 | 139 | 138 | **135.0** (+2.7) | 145 | 99 | Done |
| [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.en.md)<br><sup>v4.3</sup> | llama.cpp b13146 | 134 | 129 | 132 | **131.7** (+4.3) | 140 | 92 | Done |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.en.md)<br><sup>v4.3 · muse‑inference 0.1.0rc7</sup> | muse‑inference 0.1.0rc7 | 163 | 163 | 164 | **163.3** | 167 | 155 | Done |
| [Muse Glimmer 1.5<br>+ DFlash](docs/models/glimmer-dflash.en.md)<br><sup>v4.3</sup> | llama.cpp b13494 | 163 | 169 | 166 | **166.0** (+0.3) | 169 | 159 | Done |
| Muse Glimmer 1.5 | llama.cpp b13494 | pending | pending | pending | - | - | - | No results yet |
| Mistral 5 Nano | llama.cpp b13494 | pending | pending | pending | - | - | - | No results yet |
| Qwen3.8 Flash Next | llama.cpp b13146 | pending | pending | pending | - | - | - | No results yet |
| Mistral 5 Flash | llama.cpp b13494 | pending | pending | pending | - | - | - | No results yet |
| DeepSeek V4.1 Flash 12.14 | llama.cpp b13494 | pending | pending | pending | - | - | - | No results yet |
| [GPT‑6 Luna (medium)](docs/models/gpt6-luna-medium.en.md)<br><sup>v4.3</sup> | OpenAI Cloud | 114 | 119 | 118 | **117.0** (+1.3) | 123 | 87 | Done |
| [GPT‑6 Luna (high)](docs/models/gpt6-luna-high.en.md)<br><sup>v4.3</sup> | OpenAI Cloud | 124 | 123 | 132 | **126.3** (+1.7) | 132 | 102 | Done |
| [GPT‑6 Luna (xhigh)](docs/models/gpt6-luna-xhigh.en.md)<br><sup>v4.3</sup> | OpenAI Cloud | 139 | 143 | 142 | **141.3** (+2.3) | 140 | 123 | Done |
| [GPT‑6.1 Terra (medium)](docs/models/gpt61-terra-medium.en.md)<br><sup>v4.3</sup> | OpenAI Cloud | 150 | 150 | 153 | **151.0** (+0.7) | 153 | 144 | Done |
| [GPT‑6.1 Terra (high)](docs/models/gpt61-terra-high.en.md)<br><sup>v4.3</sup> | OpenAI Cloud | 155 | 151 | 154 | **153.3** (+1.0) | 156 | 144 | Done |
| [GPT‑6.1 Terra (xhigh)](docs/models/gpt61-terra-xhigh.en.md)<br><sup>v4.3</sup> | OpenAI Cloud | 166 | 163 | 160 | **163.0** | 166 | 156 | Done |
| [Claude Haiku 5.5 (medium)](docs/models/haiku55-medium.en.md)<br><sup>v4.3</sup> | Anthropic Cloud | 162 | 163 | 158 | **161.0** (+0.7) | 165 | 149 | Done |
| [Claude Haiku 5.5 (high)](docs/models/haiku55-high.en.md)<br><sup>v4.3</sup> | Anthropic Cloud | 163 | 162 | 165 | **163.3** (+1.0) | 165 | 158 | Done |
| [Claude Haiku 5.5 (xhigh)](docs/models/haiku55-xhigh.en.md)<br><sup>v4.3</sup> | Anthropic Cloud | 164 | 164 | 164 | **164.0** (+1.0) | 165 | 159 | Done |
| [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.en.md)<br><sup>v4.3</sup> | OpenAI Cloud | 169 | 169 | 167 | **168.3** | 170 | 165 | Done |
| [Claude Sonnet 5.6 (medium)](docs/models/sonnet56-medium.en.md)<br><sup>v4.3</sup> | Anthropic Cloud | 156 | 159 | 156 | **157.0** (+9.3) | 160 | 145 | Done |
| [GPT‑6.3 Astra (medium)](docs/models/gpt63-astra-medium.en.md)<br><sup>v4.3</sup> | OpenAI Cloud | 164 | 163 | 161 | **162.7** | 163 | 157 | Done |
| [Claude Opus 5.6 (medium)](docs/models/opus56-medium.en.md)<br><sup>v4.3</sup> | Anthropic Cloud | 164 | 164 | 165 | **164.3** (+2.0) | 165 | 160 | Done |
| [GPT‑6.2 Sol (high)](docs/models/gpt62-sol-high.en.md)<br><sup>v4.3</sup> | OpenAI Cloud | 169 | 169 | 167 | **168.3** | 170 | 165 | Done |
| [Claude Sonnet 5.6 (high)](docs/models/sonnet56-high.en.md)<br><sup>v4.3</sup> | Anthropic Cloud | 164 | 165 | 167 | **165.3** (+4.3) | 166 | 161 | Done |
| [GPT‑6.3 Astra (high)](docs/models/gpt63-astra-high.en.md)<br><sup>v4.3</sup> | OpenAI Cloud | 167 | 167 | 170 | **168.0** | 170 | 164 | Done |
| [Claude Opus 5.6 (high)](docs/models/opus56-high.en.md)<br><sup>v4.3</sup> | Anthropic Cloud | 169 | 167 | 170 | **168.7** | 169 | 167 | Done |
| [GPT‑6.2 Sol (xhigh)](docs/models/gpt62-sol-xhigh.en.md)<br><sup>v4.3</sup> | OpenAI Cloud | 168 | 170 | 169 | **169.0** | 170 | 167 | Done |
| [Claude Sonnet 5.6 (xhigh)](docs/models/sonnet56-xhigh.en.md)<br><sup>v4.3</sup> | Anthropic Cloud | 168 | 168 | 166 | **167.3** (+2.7) | 169 | 164 | Done |
| [GPT‑6.3 Astra (xhigh)](docs/models/gpt63-astra-xhigh.en.md)<br><sup>v4.3</sup> | OpenAI Cloud | 170 | 170 | 170 | **170.0** | 170 | 170 | Done |
| [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.en.md)<br><sup>v4.3</sup> | Anthropic Cloud | 170 | 170 | 169 | **169.7** | 170 | 169 | Done |

## Average, majority, and unanimous

All 170 questions are answered 3 times, and the average is **the number of passes in each round, added up and divided by 3**. It is shown to one decimal; rankings use the unrounded value. Area and level scores work the same way, so their sum can differ from the total by 0.1 to 0.2 because of rounding.

| Example | R1 | R2 | R3 | Average |
| --- | --- | --- | --- | --- |
| A | 160 | 163 | 161 | 161.3 |

- **Majority:** questions passed in at least 2 of 3 rounds. It can exceed every single-round score when each round misses different questions.
- **Unanimous (3/3):** questions passed in all 3 rounds; a large gap from the average means results vary between rounds.

Rankings and headline scores use the average only.
