[한국어](qwen4-lora.md) · English

# Qwen4 35B A3B + LoRA

[← Home](../../README.en.md) · [Open-weight rankings](../open-weight.en.md) · [Overall rankings (cloud included)](../overall.en.md) · [Coding rankings](../coding.en.md) · [Reasoning rankings](../reasoning.en.md) · [Summary rankings](../summary.en.md) · [Classification rankings](../classification.en.md) · [Model details](../models.en.md) · [Difficulty, speed and memory](../performance.en.md) · [v4.3 scores by round](../../ROUND_RESULTS.en.md) · [Benchmark and method](../method.en.md)

## At a glance

| Item | Value |
| --- | --- |
| Paper | v4.3 (59 re-answered, 111 from v4.2) |
| Overall rank | 21/24 |
| Open-weight rank | 3/3 |
| Majority passes | **140** (+6) / 170 |
| Passed all 3 rounds | 92 |
| Total time (3 rounds) | 32 h 14 min |
| Mean / median per question | 3 min 48 s / 45.1 s |
| Longest question | 69 min 46 s (L5-26) |
| tok/s | 95.3 |
| Output tokens: total / mean / maximum | 10,259,861 / 20,117 / 308,616 |
| Peak server RSS | 51.7 GiB<br>(10.1%) |
| Peak system wired | 42.5 GiB<br>(8.3%) |

## Results by round

| Round | Passed | Format only | Wrong | Unfinished | Time | Output tokens | RSS | wired |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | **134** | 3 | 33 | 0 | 10 h 0 min | 3,217,466 | 51.4 GiB | 42.1 GiB |
| R2 | **129** | 4 | 37 | 0 | 11 h 19 min | 3,559,498 | 51.7 GiB | 42.5 GiB |
| R3 | **132** | 6 | 32 | 0 | 10 h 55 min | 3,482,897 | 51.6 GiB | 41.7 GiB |

Format only means the content was checked against the answer key and is right. Unfinished means no answer because of the output or time limit.

## Scores by area

| Area | Passed | Questions | R1 | R2 | R3 | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Coding | **52** (+1) | 60 | 49 | 47 | 47 | 32 | 15 h 6 min | 5 min 2 s | 94.6 |
| Reasoning | **36** (+1) | 50 | 33 | 32 | 39 | 22 | 13 h 21 min | 5 min 20 s | 95.0 |
| Summary | **26** (+4) | 30 | 27 | 27 | 23 | 21 | 1 h 12 min | 47.9 s | 95.9 |
| Classification | **26** | 30 | 25 | 23 | 23 | 17 | 2 h 36 min | 1 min 44 s | 95.9 |

## Scores by level

| Level | Passed | Questions | R1 | R2 | R3 | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | **17** | 18 | 17 | 18 | 17 | 17 | 3 min | 3.2 s | 95.9 |
| L2 | **19** | 20 | 17 | 18 | 16 | 13 | 10 min | 9.6 s | 95.5 |
| L3 | **22** (+1) | 24 | 22 | 20 | 21 | 18 | 37 min | 30.7 s | 94.8 |
| L4 | **27** (+1) | 33 | 27 | 24 | 26 | 17 | 1 h 45 min | 1 min 4 s | 95.6 |
| L5 | **38** (+2) | 48 | 37 | 34 | 33 | 19 | 15 h 24 min | 6 min 25 s | 95.2 |
| L6 | **17** (+2) | 27 | 14 | 15 | 19 | 8 | 14 h 16 min | 10 min 34 s | 93.6 |

## Run settings

| Item | Value |
| --- | --- |
| Quantization | Q4_K_M |
| Engine | llama.cpp b13146 |
| Effort | xhigh |
| Context | 524,288 |
| Output cap | 393,216 |
| KV cache | engine default |
| LoRA | on |
| DFlash | — |
| Memory limit | — |
| temperature | 1.0 |
| top_p | 0.95 |
| top_k | 20 |
| min_p | 0 |
| presence_penalty | 0 |
| repeat_penalty | 1.0 |
| seed | 42/43/44 |

### Model files

| Repository | Revision | Files |
| --- | --- | --- |
| `ggml-org/Qwen4-35B-A3B-GGUF` | `06c1bf24` | `Qwen4-35B-A3B-Q4_K_M-*` |
| `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` | `2e357d5` | `qwen4-35b-a3b-multilingual-fix.gguf`, `peft/*` |

### Server arguments

File paths are shortened to names.

```text
llama-server -m Qwen4-35B-A3B-Q4_K_M-00001-of-00003.gguf --host 127.0.0.1 --port 8096 --jinja -np 1 -c 524288 -ngl 999 --no-webui -n 393216 --spec-type none --lora qwen4-35b-a3b-multilingual-fix.gguf
```

## Results by question

✅ passed · 🔶 format only · ❌ failed. The questions are private, so only their numbers are shown.

<details>
<summary><b>L1</b> (18 questions)</summary>

| Question | Area | R1 | R2 | R3 | Majority |
| --- | --- | --- | --- | --- | --- |
| L1-01 | Coding | ✅ | ✅ | ✅ | ✅ |
| L1-02 | Coding | ✅ | ✅ | ✅ | ✅ |
| L1-03 | Coding | ✅ | ✅ | ✅ | ✅ |
| L1-04 | Coding | ✅ | ✅ | ✅ | ✅ |
| L1-05 | Coding | ✅ | ✅ | ✅ | ✅ |
| L1-06 | Coding | ✅ | ✅ | ✅ | ✅ |
| L1-07 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L1-08 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L1-09 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L1-10 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L1-11 | Coding | ✅ | ✅ | ✅ | ✅ |
| L1-12 | Reasoning | ❌ | ✅ | ❌ | ❌ |
| L1-13 | Summary | ✅ | ✅ | ✅ | ✅ |
| L1-14 | Classification | ✅ | ✅ | ✅ | ✅ |
| L1-15 | Summary | ✅ | ✅ | ✅ | ✅ |
| L1-16 | Summary | ✅ | ✅ | ✅ | ✅ |
| L1-17 | Classification | ✅ | ✅ | ✅ | ✅ |
| L1-18 | Classification | ✅ | ✅ | ✅ | ✅ |

</details>

<details>
<summary><b>L2</b> (20 questions)</summary>

| Question | Area | R1 | R2 | R3 | Majority |
| --- | --- | --- | --- | --- | --- |
| L2-01 | Coding | ❌ | ✅ | ✅ | ✅ |
| L2-02 | Coding | ✅ | ✅ | ✅ | ✅ |
| L2-03 | Coding | ✅ | ✅ | ✅ | ✅ |
| L2-04 | Coding | ✅ | ✅ | ✅ | ✅ |
| L2-05 | Coding | ✅ | ✅ | ✅ | ✅ |
| L2-06 | Coding | ✅ | ✅ | ✅ | ✅ |
| L2-07 | Coding | ✅ | ✅ | ❌ | ✅ |
| L2-08 | Reasoning | ❌ | ✅ | ✅ | ✅ |
| L2-09 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L2-10 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L2-11 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L2-12 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L2-13 | Coding | ✅ | ✅ | ✅ | ✅ |
| L2-14 | Reasoning | ✅ | ❌ | ✅ | ✅ |
| L2-15 | Summary | ✅ | ✅ | ✅ | ✅ |
| L2-16 | Classification | ✅ | ✅ | ✅ | ✅ |
| L2-17 | Summary | ✅ | ✅ | ❌ | ✅ |
| L2-18 | Summary | ✅ | ✅ | ✅ | ✅ |
| L2-19 | Classification | ❌ | ❌ | ❌ | ❌ |
| L2-20 | Classification | ✅ | ✅ | ❌ | ✅ |

</details>

<details>
<summary><b>L3</b> (24 questions)</summary>

| Question | Area | R1 | R2 | R3 | Majority |
| --- | --- | --- | --- | --- | --- |
| L3-01 | Coding | ✅ | ✅ | ✅ | ✅ |
| L3-02 | Coding | ✅ | ✅ | ✅ | ✅ |
| L3-03 | Coding | ✅ | ✅ | ✅ | ✅ |
| L3-04 | Coding | ✅ | ✅ | ✅ | ✅ |
| L3-05 | Coding | ✅ | ✅ | ✅ | ✅ |
| L3-06 | Coding | ✅ | ✅ | ✅ | ✅ |
| L3-07 | Coding | ✅ | ✅ | ✅ | ✅ |
| L3-08 | Coding | ✅ | ✅ | ✅ | ✅ |
| L3-09 | Reasoning | ✅ | ❌ | ✅ | ✅ |
| L3-10 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L3-11 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L3-12 | Reasoning | ❌ | ✅ | ✅ | ✅ |
| L3-13 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L3-14 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L3-15 | Coding | ✅ | ✅ | ✅ | ✅ |
| L3-16 | Coding | ✅ | ✅ | ✅ | ✅ |
| L3-17 | Reasoning | ❌ | ❌ | 🔶 | ❌ |
| L3-18 | Reasoning | ✅ | ❌ | ✅ | ✅ |
| L3-19 | Summary | ✅ | ✅ | ✅ | ✅ |
| L3-20 | Classification | ✅ | ✅ | ✅ | ✅ |
| L3-21 | Summary | ✅ | 🔶 | 🔶 | 🔶 |
| L3-22 | Summary | ✅ | ✅ | ✅ | ✅ |
| L3-23 | Classification | ✅ | ✅ | ❌ | ✅ |
| L3-24 | Classification | ✅ | ✅ | ✅ | ✅ |

</details>

<details>
<summary><b>L4</b> (33 questions)</summary>

| Question | Area | R1 | R2 | R3 | Majority |
| --- | --- | --- | --- | --- | --- |
| L4-01 | Coding | ❌ | ✅ | ✅ | ✅ |
| L4-02 | Coding | ❌ | ✅ | ❌ | ❌ |
| L4-03 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-04 | Coding | ✅ | ❌ | ✅ | ✅ |
| L4-05 | Coding | ✅ | ✅ | ❌ | ✅ |
| L4-06 | Coding | ✅ | ❌ | ✅ | ✅ |
| L4-07 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-08 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-09 | Reasoning | ❌ | ✅ | ✅ | ✅ |
| L4-10 | Reasoning | ❌ | ✅ | ❌ | ❌ |
| L4-11 | Reasoning | ✅ | ❌ | ✅ | ✅ |
| L4-12 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-13 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-14 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-15 | Reasoning | ✅ | ✅ | ❌ | ✅ |
| L4-16 | Reasoning | ❌ | ❌ | ✅ | ❌ |
| L4-17 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-18 | Summary | ✅ | ✅ | ✅ | ✅ |
| L4-19 | Classification | ✅ | ✅ | ✅ | ✅ |
| L4-20 | Summary | ✅ | ✅ | ✅ | ✅ |
| L4-21 | Summary | ✅ | ✅ | ✅ | ✅ |
| L4-22 | Classification | ✅ | ✅ | ✅ | ✅ |
| L4-23 | Classification | ❌ | ❌ | ✅ | ❌ |
| L4-24 | Reasoning | ✅ | ❌ | ✅ | ✅ |
| L4-25 | Reasoning | ✅ | ❌ | ❌ | ❌ |
| L4-26 | Summary | ✅ | ✅ | ✅ | ✅ |
| L4-27 | Summary | ✅ | ✅ | ✅ | ✅ |
| L4-28 | Summary | ✅ | 🔶 | 🔶 | 🔶 |
| L4-29 | Summary | ✅ | ✅ | ✅ | ✅ |
| L4-30 | Classification | ✅ | ✅ | ✅ | ✅ |
| L4-31 | Classification | ✅ | ✅ | ❌ | ✅ |
| L4-32 | Classification | ✅ | ✅ | ✅ | ✅ |
| L4-33 | Classification | ✅ | ❌ | ✅ | ✅ |

</details>

<details>
<summary><b>L5</b> (48 questions)</summary>

| Question | Area | R1 | R2 | R3 | Majority |
| --- | --- | --- | --- | --- | --- |
| L5-01 | Coding | ✅ | ✅ | ❌ | ✅ |
| L5-02 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-03 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-04 | Coding | ❌ | ✅ | ✅ | ✅ |
| L5-05 | Coding | ✅ | ✅ | ❌ | ✅ |
| L5-06 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-07 | Reasoning | 🔶 | ✅ | ✅ | ✅ |
| L5-08 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-09 | Reasoning | ✅ | ❌ | ✅ | ✅ |
| L5-10 | Coding | ✅ | ❌ | ❌ | ❌ |
| L5-11 | Coding | ❌ | ❌ | ✅ | ❌ |
| L5-12 | Coding | ✅ | ✅ | ❌ | ✅ |
| L5-13 | Coding | ✅ | ✅ | ❌ | ✅ |
| L5-14 | Reasoning | 🔶 | ✅ | 🔶 | 🔶 |
| L5-15 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-16 | Reasoning | ❌ | ❌ | ✅ | ❌ |
| L5-17 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-18 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-19 | Classification | ✅ | ✅ | ❌ | ✅ |
| L5-20 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-21 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-22 | Classification | ✅ | ✅ | ✅ | ✅ |
| L5-23 | Classification | ✅ | ✅ | ✅ | ✅ |
| L5-24 | Coding | ❌ | ✅ | ✅ | ✅ |
| L5-25 | Coding | ❌ | ✅ | ✅ | ✅ |
| L5-26 | Coding | ✅ | ❌ | ✅ | ✅ |
| L5-27 | Coding | ❌ | ✅ | ❌ | ❌ |
| L5-28 | Coding | ✅ | ❌ | ❌ | ❌ |
| L5-29 | Reasoning | ✅ | ❌ | ✅ | ✅ |
| L5-30 | Reasoning | ✅ | ✅ | ❌ | ✅ |
| L5-31 | Reasoning | ✅ | ❌ | ❌ | ❌ |
| L5-32 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-33 | Reasoning | ❌ | ❌ | ✅ | ❌ |
| L5-34 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-35 | Coding | ✅ | ❌ | ✅ | ✅ |
| L5-36 | Coding | ✅ | ❌ | ✅ | ✅ |
| L5-37 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-38 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-39 | Reasoning | ❌ | ❌ | ❌ | ❌ |
| L5-40 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-41 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-42 | Summary | ✅ | ✅ | ❌ | ✅ |
| L5-43 | Summary | ❌ | ✅ | 🔶 | 🔶 |
| L5-44 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-45 | Classification | ✅ | ❌ | ✅ | ✅ |
| L5-46 | Classification | ✅ | ✅ | ❌ | ✅ |
| L5-47 | Classification | ✅ | ❌ | ✅ | ✅ |
| L5-48 | Classification | ✅ | ✅ | ✅ | ✅ |

</details>

<details>
<summary><b>L6</b> (27 questions)</summary>

| Question | Area | R1 | R2 | R3 | Majority |
| --- | --- | --- | --- | --- | --- |
| L6-01 | Coding | ✅ | ❌ | ❌ | ❌ |
| L6-02 | Coding | ✅ | ✅ | ❌ | ✅ |
| L6-03 | Coding | 🔶 | 🔶 | ❌ | 🔶 |
| L6-04 | Coding | ✅ | ❌ | ✅ | ✅ |
| L6-05 | Coding | ✅ | ❌ | ✅ | ✅ |
| L6-06 | Coding | ❌ | ❌ | ✅ | ❌ |
| L6-07 | Coding | ❌ | ✅ | ✅ | ✅ |
| L6-08 | Reasoning | ❌ | ❌ | ✅ | ❌ |
| L6-09 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L6-10 | Reasoning | ❌ | ❌ | ❌ | ❌ |
| L6-11 | Reasoning | ❌ | ❌ | ✅ | ❌ |
| L6-12 | Reasoning | ❌ | ❌ | ❌ | ❌ |
| L6-13 | Reasoning | ❌ | ✅ | ✅ | ✅ |
| L6-14 | Summary | ✅ | ✅ | ❌ | ✅ |
| L6-15 | Summary | ✅ | ✅ | ✅ | ✅ |
| L6-16 | Summary | ❌ | ✅ | ✅ | ✅ |
| L6-17 | Summary | ❌ | 🔶 | ✅ | 🔶 |
| L6-18 | Summary | ✅ | ✅ | ✅ | ✅ |
| L6-19 | Summary | ✅ | ✅ | 🔶 | ✅ |
| L6-20 | Summary | ✅ | ✅ | ✅ | ✅ |
| L6-21 | Classification | ❌ | ❌ | ❌ | ❌ |
| L6-22 | Classification | ❌ | ✅ | ✅ | ✅ |
| L6-23 | Classification | ✅ | ✅ | ✅ | ✅ |
| L6-24 | Classification | ✅ | ✅ | ✅ | ✅ |
| L6-25 | Classification | ✅ | ✅ | ✅ | ✅ |
| L6-26 | Classification | ❌ | ❌ | ✅ | ❌ |
| L6-27 | Classification | ✅ | ✅ | ✅ | ✅ |

</details>
