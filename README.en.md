[한국어](README.md) · English

# Korean coding and reasoning benchmark for local AI models

How many of 123 Korean-language questions can open-weight models solve on a single Mac Studio? Each combination of model, engine, LoRA, and DFlash is measured separately. Two cloud models, Claude Haiku 5.5 and GPT-6 Luna, took the same questions for comparison.

## Results

**First place: Muse Glimmer 1.5 on llama.cpp, passing 121 of 123 questions.** Mistral 5 Nano is second, with 1 fewer passed and 1.7× the decode speed.

| Rank | Model | Effort | Engine | LoRA | DFlash | Passed / attempted | tok/s | Total time | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | — | **121** / 123 | 46.1 | 5 h 29 min | 39.2 GiB (7.7%) |
| 🥈 | **Mistral 5 Nano**<br>MXFP4 | max | llama.cpp | — | — | **120** / 123 | 78.6 | 8 h 58 min | 67.8 GiB (13.2%) |
| 🥉 | **Muse Glimmer 1.5**<br>UD-Q4_K_XL | xhigh | llama.cpp | — | ✅ | **119** / 123 | 79.9 | 5 h 1 min | 40.9 GiB (8.0%) |
| 4 | **Claude Haiku 5.5** | medium | Anthropic Cloud | — | — | **118** / 123 | 198.4 ‡ | 34 min | — |
| 5 | **DeepSeek V4.1 Flash 12.14**<br>UD-Q2_K_XL | max | llama.cpp | — | — | **118** / 123 | 44.4 | 7 h 58 min | 271.3 GiB (53.0%) |
| 6 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | llama.cpp | ✅ | — | **102** / 123 | 95.1 | 8 h 54 min | 51.3 GiB (10.0%) |
| 7 | **GPT-6 Luna** | medium | OpenAI Cloud | — | — | **98** / 123 | 37.9 ‡ | 25 min | — |
| 8 | **Qwen4 35B A3B**<br>Q4_K_M | xhigh | Splash 1.8.1 | ✅ | ✅ | **91** / 123 | 361.8 | 1 h 16 min | 15.8 GiB (3.1%) |
| 9 | **Mistral 5 Flash**<br>MXFP4 | max | llama.cpp | — | — | **55** / 56 | 31.3 | 4 h 0 min | 242.0 GiB (47.3%) † |
| 10 | **Qwen3.8 Flash Next**<br>Q8_0 | xhigh | llama.cpp | — | — | **52** / 56 | 58.7 | 8 h 29 min | 132.7 GiB (25.9%) |

Sorted by questions passed; ties go to the faster decode speed. Memory is the server process RSS and its share of 512 GiB. Total time sums the response times of attempted questions, excluding model loading and DeepSeek's manually stopped L5-23. Effort is the reasoning setting sent to the model; names and meanings differ by model, so they are not directly comparable. ‡ Cloud model: its speed includes queueing and network time and is not directly comparable with local decode speed. † No RSS record; the figure is system-wide wired memory.

> **In progress:** Mistral 5 Flash (56/123), Qwen3.8 Flash Next (56/123). These are still working through the remaining questions, so their pass counts and ranks may rise.

### Scores by area

Only configurations that attempted all 123 questions.

| Rank | Configuration | Effort | Coding | Reasoning | Summary | Classification | Overall | tok/s | Total time |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5 | xhigh | 53/53 | 39/40 | 15/15 | 14/15 | **121/123** | 46.1 | 5 h 29 min |
| 🥈 | Mistral 5 Nano | max | 53/53 | 39/40 | 15/15 | 13/15 | **120/123** | 78.6 | 8 h 58 min |
| 🥉 | Muse Glimmer 1.5 + DFlash | xhigh | 50/53 | 39/40 | 15/15 | 15/15 | **119/123** | 79.9 | 5 h 1 min |
| 4 | Claude Haiku 5.5 | medium | 53/53 | 38/40 | 15/15 | 12/15 | **118/123** | 198.4 ‡ | 34 min |
| 5 | DeepSeek V4.1 Flash 12.14 | max | 52/53 | 38/40 | 15/15 | 13/15 | **118/123** | 44.4 | 7 h 58 min |
| 6 | Qwen4 35B A3B + LoRA | xhigh | 46/53 | 33/40 | 13/15 | 10/15 | **102/123** | 95.1 | 8 h 54 min |
| 7 | GPT-6 Luna | medium | 48/53 | 26/40 | 14/15 | 10/15 | **98/123** | 37.9 ‡ | 25 min |
| 8 | Qwen4 35B A3B + LoRA + DFlash | xhigh | 43/53 | 28/40 | 12/15 | 8/15 | **91/123** | 361.8 | 1 h 16 min |

### Details

- [Results by question](RESULTS.en.md#results-by-question): What each of the 123 questions tests and who passed it
- [Why answers failed](RESULTS.en.md#why-answers-failed): The cause found for every failed question
- [Speed and memory](RESULTS.en.md#speed-and-memory): Engine builds, context, output caps, and measured memory
- [Scores by difficulty](RESULTS.en.md#scores-by-difficulty): Passes from the easiest to the hardest level

## What the benchmark covers

| Difficulty | Coding | Reasoning | Summary | Classification | Total |
| --- | --- | --- | --- | --- | --- |
| L1 · Easy | 7 | 5 | 3 | 3 | 18 |
| L2 · Lower intermediate | 8 | 6 | 3 | 3 | 20 |
| L3 · Intermediate | 10 | 8 | 3 | 3 | 24 |
| L4 · Upper intermediate | 9 | 8 | 3 | 3 | 23 |
| L5 · Hard | 19 | 13 | 3 | 3 | 38 |
| **Total** | **53** | **40** | **15** | **15** | **123** |

- **Coding:** write a function or fix a bug using only the Python standard library. Every public example and hidden test must pass.
- **Reasoning:** work out answers about code, SQL, concurrency, games, and optimization.
- **Summary:** extract only the confirmed facts from conversations or records into fixed fields.
- **Classification:** apply prioritized rules in order.

Reasoning, summary, and classification answers must match the expected JSON in both value and structure. Correct content with extra explanation or the wrong format still fails.

## Method

- **Hardware:** Mac Studio M5 Ultra with 512 GiB of unified memory
- **Attempts:** one per question, in a fresh conversation without tools; local models run at temperature 0 and seed 42
- **Cloud models:** Claude Haiku 5.5 was called through an Anthropic subscription and GPT-6 Luna through an OpenAI subscription, with no temperature or seed set. The one-line default system prompt that subscription calls require was included. The benchmark requests contained no answers or grading tests.
- **Merging:** configurations tested in several batches are combined without counting any question twice
- **Caveat:** with a single attempt, a gap of one or two questions may be chance. Output caps and context lengths also differ between configurations

The question text, answers, grading tests, and model responses are not published. Questions that leak into training data would make later comparisons unreliable.

Last updated: 2026-12-23
