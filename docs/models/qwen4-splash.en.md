[한국어](qwen4-splash.md) · English

# Qwen4 35B A3B + LoRA + DFlash

[← Home](../../README.en.md) · [Open-weight rankings](../open-weight.en.md) · [Overall rankings (cloud included)](../overall.en.md) · [Coding rankings](../coding.en.md) · [Reasoning rankings](../reasoning.en.md) · [Summary rankings](../summary.en.md) · [Classification rankings](../classification.en.md) · [Model details](../models.en.md) · [Difficulty, speed and memory](../performance.en.md) · [v4.3 scores by round](../../ROUND_RESULTS.en.md) · [Benchmark and method](../method.en.md)

## At a glance

| Item | Value |
| --- | --- |
| Paper | v4.3 (59 re-answered, 111 from v4.2) |
| Overall rank | 22/25 |
| Open-weight rank | 3/4 |
| Average passes (3 rounds) | **134.7** (+2.7) / 170 |
| Majority passes (2 of 3) | 144 |
| Unanimous passes (3/3) | 99 |
| Total time (3 rounds) | 10 h 54 min |
| Mean / median per question | 1 min 17 s / 15.7 s |
| Longest question | 18 min 6 s (L5-26) |
| tok/s | 278.7 |
| Output tokens: total / mean / maximum | 10,521,321 / 20,630 / 393,216 |
| Peak server RSS | 38.5 GiB<br>(7.5%) |
| Peak system wired | 71.9 GiB<br>(14.0%) |

## Results by round

| Round | Passed | Format only | Wrong | Unfinished | Time | Output tokens | RSS | wired |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | **128** | 4 | 38 | 0 | 3 h 24 min | 3,297,235 | 36.5 GiB | 70.3 GiB |
| R2 | **139** | 2 | 28 | 1 | 3 h 45 min | 3,632,379 | 38.5 GiB | 71.9 GiB |
| R3 | **137** | 2 | 31 | 0 | 3 h 45 min | 3,591,707 | 37.1 GiB | 70.5 GiB |

Format only means the content was checked against the answer key and is right. Unfinished means no answer because of the output or time limit.

## Scores by area

| Area | Avg. passed | Questions | R1 | R2 | R3 | Majority | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Coding | **49.0** (+0.3) | 60 | 48 | 51 | 48 | 52 | 36 | 4 h 50 min | 1 min 37 s | 308.3 |
| Reasoning | **35.3** (+0.3) | 50 | 35 | 34 | 37 | 37 | 25 | 4 h 50 min | 1 min 56 s | 254.3 |
| Summary | **26.7** (+1.3) | 30 | 24 | 27 | 29 | 29 | 21 | 26 min | 17.2 s | 266.9 |
| Classification | **23.7** (+0.7) | 30 | 21 | 27 | 23 | 26 | 17 | 48 min | 31.8 s | 252.1 |

## Scores by level

| Level | Avg. passed | Questions | R1 | R2 | R3 | Majority | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | **17.7** | 18 | 17 | 18 | 18 | 18 | 17 | 54 s | 1.0 s | 346.1 |
| L2 | **18.7** | 20 | 17 | 19 | 20 | 20 | 16 | 3 min | 3.0 s | 317.9 |
| L3 | **19.7** (+0.3) | 24 | 18 | 21 | 20 | 23 | 12 | 11 min | 9.1 s | 290.4 |
| L4 | **27.0** (+1.0) | 33 | 27 | 28 | 26 | 29 | 20 | 34 min | 20.6 s | 271.2 |
| L5 | **35.3** (+0.7) | 48 | 35 | 34 | 37 | 36 | 26 | 5 h 10 min | 2 min 9 s | 263.3 |
| L6 | **16.3** (+0.7) | 27 | 14 | 19 | 16 | 18 | 8 | 4 h 56 min | 3 min 39 s | 251.5 |

## Run settings

| Item | Value |
| --- | --- |
| Quantization | Q4_K_M |
| Engine | Splash 1.8.1 |
| Effort | xhigh |
| Context | 1,000,000 |
| Output cap | 393,216 |
| KV cache | int8 |
| LoRA | on |
| DFlash | on |
| Memory limit | 72G |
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
| `incoai/Qwen4-35B-A3B-DFlash2` | `c5a91526` | `config.json`, `model.safetensors` |

### Server arguments

File paths are shortened to names.

```text
splash serve --model unsloth/Qwen4-35B-A3B-GGUF --model-dir Qwen4-35B-A3B-Q4_K_M-00001-of-00003.gguf --draft-model Qwen4-35B-A3B-DFlash2 --served-model-name Qwen4-35B-A3B --announce-served-name --host 127.0.0.1 --port 8096 --no-webui --max-memory 72G --max-context 1000000 --max-concurrent-requests 1 --lora peft --language-only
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
| L1-12 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-13 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-14 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-15 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-16 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L1-17 | Classification | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L1-18 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |

</details>

<details>
<summary><b>L2</b> (20 questions)</summary>

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L2-01 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-02 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-03 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-04 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-05 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-06 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-07 | Coding | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L2-08 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-09 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-10 | Reasoning | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L2-11 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-12 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-13 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-14 | Reasoning | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L2-15 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-16 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-17 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-18 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-19 | Classification | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L2-20 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |

</details>

<details>
<summary><b>L3</b> (24 questions)</summary>

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L3-01 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-02 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-03 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L3-04 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L3-05 | Coding | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L3-06 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L3-07 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-08 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-09 | Reasoning | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L3-10 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-11 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-12 | Reasoning | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L3-13 | Reasoning | ✅ | ❌ | ❌ | 1/3 | ❌ |
| L3-14 | Reasoning | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L3-15 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L3-16 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-17 | Reasoning | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L3-18 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-19 | Summary | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L3-20 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-21 | Summary | 🔶 | ✅ | ✅ | 2/3 | ✅ |
| L3-22 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-23 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-24 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |

</details>

<details>
<summary><b>L4</b> (33 questions)</summary>

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L4-01 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-02 | Coding | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L4-03 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L4-04 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L4-05 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L4-06 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-07 | Reasoning | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L4-08 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-09 | Reasoning | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L4-10 | Reasoning | ✅ | ❌ | 🔶 | 1/3 | ❌ |
| L4-11 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-12 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-13 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-14 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-15 | Reasoning | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L4-16 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-17 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-18 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-19 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-20 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-21 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-22 | Classification | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L4-23 | Classification | 🔶 | 🔶 | ❌ | 0/3 | ❌ |
| L4-24 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-25 | Reasoning | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L4-26 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-27 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-28 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-29 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-30 | Classification | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L4-31 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-32 | Classification | ❌ | ✅ | ❌ | 1/3 | ❌ |
| L4-33 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |

</details>

<details>
<summary><b>L5</b> (48 questions)</summary>

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L5-01 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-02 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-03 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-04 | Coding | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-05 | Coding | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L5-06 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-07 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-08 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-09 | Reasoning | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L5-10 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L5-11 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-12 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L5-13 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L5-14 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-15 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-16 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-17 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-18 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-19 | Classification | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-20 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-21 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-22 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-23 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-24 | Coding | ✅ | ❌ | ❌ | 1/3 | ❌ |
| L5-25 | Coding | ✅ | ❌ | ❌ | 1/3 | ❌ |
| L5-26 | Coding | ✅ | ❌ | 🔶 | 1/3 | ❌ |
| L5-27 | Coding | ❌ | ✅ | ❌ | 1/3 | ❌ |
| L5-28 | Coding | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L5-29 | Reasoning | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L5-30 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-31 | Reasoning | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L5-32 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-33 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-34 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-35 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-36 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-37 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-38 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-39 | Reasoning | ✅ | ❌ | ❌ | 1/3 | ❌ |
| L5-40 | Reasoning | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-41 | Summary | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L5-42 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-43 | Summary | 🔶 | ✅ | ✅ | 2/3 | ✅ |
| L5-44 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-45 | Classification | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L5-46 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-47 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-48 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |

</details>

<details>
<summary><b>L6</b> (27 questions)</summary>

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L6-01 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-02 | Coding | ❌ | ✅ | ❌ | 1/3 | ❌ |
| L6-03 | Coding | ❌ | ✅ | ❌ | 1/3 | ❌ |
| L6-04 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-05 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L6-06 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-07 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L6-08 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-09 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-10 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-11 | Reasoning | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L6-12 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-13 | Reasoning | ❌ | ✅ | ❌ | 1/3 | ❌ |
| L6-14 | Summary | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L6-15 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-16 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-17 | Summary | ✅ | 🔶 | ✅ | 2/3 | ✅ |
| L6-18 | Summary | ✅ | ❌ | ❌ | 1/3 | ❌ |
| L6-19 | Summary | 🔶 | ✅ | ✅ | 2/3 | ✅ |
| L6-20 | Summary | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L6-21 | Classification | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L6-22 | Classification | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L6-23 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-24 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-25 | Classification | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-26 | Classification | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L6-27 | Classification | ❌ | ✅ | ✅ | 2/3 | ✅ |

</details>
