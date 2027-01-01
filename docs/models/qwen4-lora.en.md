[한국어](qwen4-lora.md) · English

# Qwen4 35B A3B + LoRA

[← Home](../../README.en.md) · [Open-weight rankings](../open-weight.en.md) · [Overall rankings (cloud included)](../overall.en.md) · [Coding rankings](../coding.en.md) · [Reasoning rankings](../reasoning.en.md) · [Summary rankings](../summary.en.md) · [Classification rankings](../classification.en.md) · [Model details](../models.en.md) · [Difficulty, speed and memory](../performance.en.md) · [v4.3 scores by round](../../ROUND_RESULTS.en.md) · [Benchmark and method](../method.en.md)

## At a glance

| Item | Value |
| --- | --- |
| Paper | v4.3 (59 re-answered, 111 from v4.2) |
| Overall rank | 22/24 |
| Open-weight rank | 3/3 |
| Average passes (3 rounds) | **131.7** (+4.3) / 170 |
| Majority passes (2 of 3) | 140 |
| Unanimous passes (3/3) | 92 |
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

| Area | Avg. passed | Questions | R1 | R2 | R3 | Majority | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Coding | **47.7** (+0.7) | 60 | 49 | 47 | 47 | 52 | 32 | 15 h 6 min | 5 min 2 s | 94.6 |
| Reasoning | **34.7** (+1.3) | 50 | 33 | 32 | 39 | 36 | 22 | 13 h 21 min | 5 min 20 s | 95.0 |
| Summary | **25.7** (+2.3) | 30 | 27 | 27 | 23 | 26 | 21 | 1 h 12 min | 47.9 s | 95.9 |
| Classification | **23.7** | 30 | 25 | 23 | 23 | 26 | 17 | 2 h 36 min | 1 min 44 s | 95.9 |

## Scores by level

| Level | Avg. passed | Questions | R1 | R2 | R3 | Majority | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | **17.3** | 18 | 17 | 18 | 17 | 17 | 17 | 3 min | 3.2 s | 95.9 |
| L2 | **17.0** | 20 | 17 | 18 | 16 | 19 | 13 | 10 min | 9.6 s | 95.5 |
| L3 | **21.0** (+1.0) | 24 | 22 | 20 | 21 | 22 | 18 | 37 min | 30.7 s | 94.8 |
| L4 | **25.7** (+0.7) | 33 | 27 | 24 | 26 | 27 | 17 | 1 h 45 min | 1 min 4 s | 95.6 |
| L5 | **34.7** (+1.3) | 48 | 37 | 34 | 33 | 38 | 19 | 15 h 24 min | 6 min 25 s | 95.2 |
| L6 | **16.0** (+1.3) | 27 | 14 | 15 | 19 | 17 | 8 | 14 h 16 min | 10 min 34 s | 93.6 |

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

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L1-01 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-02 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-03 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-04 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-05 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-06 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-07 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-08 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-09 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-10 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-11 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-12 | Reasoning | ❌ | ✅ | ❌ | 1/3 | ❌ |
| L1-13 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-14 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-15 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-16 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-17 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-18 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |

</details>

<details>
<summary><b>L2</b> (20 questions)</summary>

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L2-01 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L2-02 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-03 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-04 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-05 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-06 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-07 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L2-08 | Reasoning | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L2-09 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-10 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-11 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-12 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-13 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-14 | Reasoning | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L2-15 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-16 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-17 | Summary | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L2-18 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-19 | Classification | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L2-20 | Classification | ✅ | ✅ | ❌ | 2/3 | ✅ |

</details>

<details>
<summary><b>L3</b> (24 questions)</summary>

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L3-01 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-02 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-03 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-04 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-05 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-06 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-07 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-08 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-09 | Reasoning | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L3-10 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-11 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-12 | Reasoning | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L3-13 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-14 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-15 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-16 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-17 | Reasoning | ❌ | ❌ | 🔶 | 0/3 | ❌ |
| L3-18 | Reasoning | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L3-19 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-20 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-21 | Summary | ✅ | 🔶 | 🔶 | 1/3 | ❌ |
| L3-22 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-23 | Classification | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L3-24 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |

</details>

<details>
<summary><b>L4</b> (33 questions)</summary>

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L4-01 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L4-02 | Coding | ❌ | ✅ | ❌ | 1/3 | ❌ |
| L4-03 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-04 | Coding | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L4-05 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L4-06 | Coding | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L4-07 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-08 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-09 | Reasoning | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L4-10 | Reasoning | ❌ | ✅ | ❌ | 1/3 | ❌ |
| L4-11 | Reasoning | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L4-12 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-13 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-14 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-15 | Reasoning | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L4-16 | Reasoning | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L4-17 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-18 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-19 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-20 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-21 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-22 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-23 | Classification | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L4-24 | Reasoning | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L4-25 | Reasoning | ✅ | ❌ | ❌ | 1/3 | ❌ |
| L4-26 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-27 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-28 | Summary | ✅ | 🔶 | 🔶 | 1/3 | ❌ |
| L4-29 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-30 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-31 | Classification | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L4-32 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-33 | Classification | ✅ | ❌ | ✅ | 2/3 | ✅ |

</details>

<details>
<summary><b>L5</b> (48 questions)</summary>

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L5-01 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-02 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-03 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-04 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L5-05 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-06 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-07 | Reasoning | 🔶 | ✅ | ✅ | 2/3 | ✅ |
| L5-08 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-09 | Reasoning | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L5-10 | Coding | ✅ | ❌ | ❌ | 1/3 | ❌ |
| L5-11 | Coding | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L5-12 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-13 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-14 | Reasoning | 🔶 | ✅ | 🔶 | 1/3 | ❌ |
| L5-15 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-16 | Reasoning | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L5-17 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-18 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-19 | Classification | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-20 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-21 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-22 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-23 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-24 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L5-25 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L5-26 | Coding | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L5-27 | Coding | ❌ | ✅ | ❌ | 1/3 | ❌ |
| L5-28 | Coding | ✅ | ❌ | ❌ | 1/3 | ❌ |
| L5-29 | Reasoning | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L5-30 | Reasoning | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-31 | Reasoning | ✅ | ❌ | ❌ | 1/3 | ❌ |
| L5-32 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-33 | Reasoning | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L5-34 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-35 | Coding | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L5-36 | Coding | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L5-37 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-38 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-39 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-40 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-41 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-42 | Summary | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-43 | Summary | ❌ | ✅ | 🔶 | 1/3 | ❌ |
| L5-44 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-45 | Classification | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L5-46 | Classification | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-47 | Classification | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L5-48 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |

</details>

<details>
<summary><b>L6</b> (27 questions)</summary>

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L6-01 | Coding | ✅ | ❌ | ❌ | 1/3 | ❌ |
| L6-02 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L6-03 | Coding | 🔶 | 🔶 | ❌ | 0/3 | ❌ |
| L6-04 | Coding | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L6-05 | Coding | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L6-06 | Coding | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L6-07 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L6-08 | Reasoning | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L6-09 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-10 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-11 | Reasoning | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L6-12 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-13 | Reasoning | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L6-14 | Summary | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L6-15 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-16 | Summary | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L6-17 | Summary | ❌ | 🔶 | ✅ | 1/3 | ❌ |
| L6-18 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-19 | Summary | ✅ | ✅ | 🔶 | 2/3 | ✅ |
| L6-20 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-21 | Classification | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-22 | Classification | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L6-23 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-24 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-25 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-26 | Classification | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L6-27 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |

</details>
