[한국어](ROUND_RESULTS.md) · English

# v4.2 scores by round

[← Home](README.en.md) · [Open-weight rankings](docs/open-weight.en.md) · [Overall rankings (cloud included)](docs/overall.en.md) · [Coding rankings](docs/coding.en.md) · [Reasoning rankings](docs/reasoning.en.md) · [Summary rankings](docs/summary.en.md) · [Classification rankings](docs/classification.en.md) · [Model details](docs/models.en.md) · [Difficulty, speed and memory](docs/performance.en.md) · **v4.2 scores by round** · [Benchmark and method](docs/method.en.md)

Passes for rounds where all 170 questions were answered and graded. 73 of 90 rounds are done.

Single-round scores are provisional and the order is not a ranking. Majority counts questions passed in at least 2 of 3 rounds, unanimous those passed in all 3 ([explained](#what-is-a-majority-pass)). See the [open-weight](docs/open-weight.en.md) and [overall](docs/overall.en.md) rankings.

| Configuration | Engine | R1 | R2 | R3 | Majority | Unanimous (3/3) | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Qwen4 35B A3B<br>+ LoRA<br>+ DFlash](docs/models/qwen4-splash.en.md) | Splash 1.8.1 | 128 | 130 | 130 | **135** (+10) | 94 | Done |
| [Qwen4 35B A3B<br>+ LoRA](docs/models/qwen4-lora.en.md) | llama.cpp b13146 | 132 | 125 | 126 | **134** (+11) | 88 | Done |
| [Muse Glimmer 1.5<br>+ DFlash (muse‑inference)](docs/models/glimmer-muse.en.md) | muse‑inference 0.1.0rc7 | 160 | 161 | 163 | **166** | 150 | Done |
| Muse Glimmer 1.5<br>+ DFlash | llama.cpp b13494 | 161 | pending | pending | - | - | Provisional (1/3) |
| Muse Glimmer 1.5 | llama.cpp b13494 | pending | pending | pending | - | - | No results yet |
| Mistral 5 Nano | llama.cpp b13494 | pending | pending | pending | - | - | No results yet |
| Qwen3.8 Flash Next | llama.cpp b13146 | pending | pending | pending | - | - | No results yet |
| Mistral 5 Flash | llama.cpp b13494 | pending | pending | pending | - | - | No results yet |
| DeepSeek V4.1 Flash 12.14 | llama.cpp b13494 | pending | pending | pending | - | - | No results yet |
| [GPT‑6 Luna (medium)](docs/models/gpt6-luna-medium.en.md) | OpenAI Cloud | 113 | 117 | 115 | **120** (+3) | 86 | Done |
| [GPT‑6 Luna (high)](docs/models/gpt6-luna-high.en.md) | OpenAI Cloud | 122 | 120 | 131 | **129** (+2) | 99 | Done |
| [GPT‑6 Luna (xhigh)](docs/models/gpt6-luna-xhigh.en.md) | OpenAI Cloud | 140 | 145 | 138 | **140** (+2) | 123 | Done |
| [GPT‑6.1 Terra (medium)](docs/models/gpt61-terra-medium.en.md) | OpenAI Cloud | 149 | 149 | 153 | **153** (+1) | 141 | Done |
| [GPT‑6.1 Terra (high)](docs/models/gpt61-terra-high.en.md) | OpenAI Cloud | 156 | 149 | 153 | **155** (+1) | 144 | Done |
| [GPT‑6.1 Terra (xhigh)](docs/models/gpt61-terra-xhigh.en.md) | OpenAI Cloud | 162 | 160 | 161 | **164** | 154 | Done |
| [Claude Haiku 5.5 (medium)](docs/models/haiku55-medium.en.md) | Anthropic Cloud | 153 | 161 | 158 | **159** (+4) | 146 | Done |
| [Claude Haiku 5.5 (high)](docs/models/haiku55-high.en.md) | Anthropic Cloud | 160 | 160 | 162 | **163** (+3) | 152 | Done |
| [Claude Haiku 5.5 (xhigh)](docs/models/haiku55-xhigh.en.md) | Anthropic Cloud | 162 | 160 | 164 | **162** (+3) | 158 | Done |
| [GPT‑6.2 Sol (medium)](docs/models/gpt62-sol-medium.en.md) | OpenAI Cloud | 164 | 168 | 164 | **168** | 159 | Done |
| [Claude Sonnet 5.6 (medium)](docs/models/sonnet56-medium.en.md) | Anthropic Cloud | 156 | 159 | 159 | **160** (+9) | 147 | Done |
| [GPT‑6.3 Astra (medium)](docs/models/gpt63-astra-medium.en.md) | OpenAI Cloud | 161 | 166 | 164 | **163** | 160 | Done |
| [Claude Opus 5.6 (medium)](docs/models/opus56-medium.en.md) | Anthropic Cloud | 167 | 165 | 166 | **167** | 163 | Done |
| [GPT‑6.2 Sol (high)](docs/models/gpt62-sol-high.en.md) | OpenAI Cloud | 169 | 168 | 168 | **169** | 166 | Done |
| [Claude Sonnet 5.6 (high)](docs/models/sonnet56-high.en.md) | Anthropic Cloud | 164 | 165 | 167 | **166** (+4) | 161 | Done |
| [GPT‑6.3 Astra (high)](docs/models/gpt63-astra-high.en.md) | OpenAI Cloud | 169 | 167 | 168 | **167** | 167 | Done |
| [Claude Opus 5.6 (high)](docs/models/opus56-high.en.md) | Anthropic Cloud | 169 | 168 | 169 | **169** | 167 | Done |
| [GPT‑6.2 Sol (xhigh)](docs/models/gpt62-sol-xhigh.en.md) | OpenAI Cloud | 170 | 169 | 169 | **170** | 168 | Done |
| [Claude Sonnet 5.6 (xhigh)](docs/models/sonnet56-xhigh.en.md) | Anthropic Cloud | 168 | 168 | 166 | **169** (+1) | 164 | Done |
| [GPT‑6.3 Astra (xhigh)](docs/models/gpt63-astra-xhigh.en.md) | OpenAI Cloud | 169 | 170 | 169 | **169** | 169 | Done |
| [Claude Opus 5.6 (xhigh)](docs/models/opus56-xhigh.en.md) | Anthropic Cloud | 170 | 170 | 169 | **170** | 169 | Done |

## What is a majority pass?

Each question is answered 3 times and counts **only when at least 2 answers pass**. This reduces the effect of one lucky or unlucky round.

| Example | R1 | R2 | R3 | Majority | Unanimous (3/3) |
| --- | --- | --- | --- | --- | --- |
| A | ○ | ○ | ○ | pass | pass |
| B | ○ | ✕ | ○ | pass | fail |
| C | ✕ | ○ | ✕ | fail | fail |

It is decided per question, not by averaging rounds, so it can exceed every single-round score: when each round misses different questions, ones like B still pass. `Unanimous` (`Passed 3/3`) counts questions passed in all 3 rounds; a large gap from the majority count means results vary between rounds.
