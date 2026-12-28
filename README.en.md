[한국어](README.md) · English

# Korean coding and reasoning benchmark for local AI models (v4.2)

How many of 170 Korean-language questions open-weight configurations solve on one Mac Studio M5 Ultra (512 GiB). Each runs 3 rounds; a question counts when it passes at least 2 of them. Only finished configurations are listed: 1/9.

## Ranking

Ranked by: majority passes → format verdicts (more ranks higher) → shorter time → higher tok/s

| Rank | Configuration | Engine | Coding 60 | Reasoning 50 | Summary 30 | Classification 30 | Total 170 | R1 | R2 | R3 | Passed 3/3 | Format verdicts |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Qwen4 35B A3B + LoRA + DFlash | Splash 1.8.1 | 52 | 28 | 29 | 26 | **135** | 128 | 130 | 130 | 94 | 12 |

## Majority passes by level

| Rank | Configuration | Engine | L1 18 | L2 20 | L3 24 | L4 33 | L5 48 | L6 27 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Qwen4 35B A3B + LoRA + DFlash | Splash 1.8.1 | 18 | 18 | 22 | 25 | 33 | 19 |

## Speed and memory

| Rank | Configuration | Engine | Time, 3 rounds | tok/s | Server RSS | System wired |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Qwen4 35B A3B + LoRA + DFlash | Splash 1.8.1 | 10.4 h | 275.9 | 39 GiB | 72 GiB |

## Run conditions

| Rank | Configuration | Engine | Sampling | Reasoning effort |
| --- | --- | --- | --- | --- |
| 1 | Qwen4 35B A3B + LoRA + DFlash | Splash 1.8.1 | temperature=1.0, top_p=0.95, top_k=20, min_p=0, presence_penalty=0, repetition_penalty=1.0 | xhigh |

## Method

- One fresh, tool-free request per question. Recommended sampling per model, seeds 42/43/44, 393,216 output tokens, 10,800 s limit.
- Code must pass public, hidden and scale tests; other answers must match the expected JSON in value, type and array order.
- Format verdicts are automatic counts over 3 rounds; content was not checked by hand.
- tok/s is the median per-question generation speed.
- Questions, answers, tests and responses are not published. Not comparable with the earlier 123-question results.
