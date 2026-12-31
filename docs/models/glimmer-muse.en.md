[한국어](glimmer-muse.md) · English

# Muse Glimmer 1.5 + DFlash (muse-inference)

[← Home](../../README.en.md) · [Open-weight rankings](../open-weight.en.md) · [Overall rankings (cloud included)](../overall.en.md) · [Coding rankings](../coding.en.md) · [Reasoning rankings](../reasoning.en.md) · [Summary rankings](../summary.en.md) · [Classification rankings](../classification.en.md) · [Model details](../models.en.md) · [Difficulty, speed and memory](../performance.en.md) · [v4.3 scores by round](../../ROUND_RESULTS.en.md) · [Benchmark and method](../method.en.md)

## At a glance

| Item | Value |
| --- | --- |
| Paper | v4.2 |
| Overall rank | 10/24 |
| Open-weight rank | 1/3 |
| Majority passes | **167** / 170 |
| Passed all 3 rounds | 151 |
| Total time (3 rounds) | 21 h 12 min |
| Mean / median per question | 2 min 30 s / 46.4 s |
| Longest question | 28 min 53 s (L6-12) |
| tok/s | 77.1 ‡ |
| Output tokens: total / mean / maximum | 5,113,926 / 10,027 / 110,472 |
| Peak server RSS | 19.6 GiB<br>(3.8%) |
| Peak system wired | 26.1 GiB<br>(5.1%) |

## Results by round

| Round | Passed | Format only | Wrong | Unfinished | Time | Output tokens | RSS | wired |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | **161** | 1 | 7 | 1 | 6 h 48 min | 1,648,471 | 19.6 GiB | 25.9 GiB |
| R2 | **162** | 0 | 7 | 1 | 7 h 10 min | 1,711,103 | 19.6 GiB | 26.1 GiB |
| R3 | **163** | 0 | 6 | 1 | 7 h 15 min | 1,754,352 | 19.6 GiB | 26.0 GiB |

Format only means the content was checked against the answer key and is right. Unfinished means no answer because of the output or time limit.

## Scores by area

| Area | Passed | Questions | R1 | R2 | R3 | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Coding | **60** | 60 | 58 | 58 | 58 | 54 | 8 h 52 min | 2 min 57 s | 65.0 ‡ |
| Reasoning | **49** | 50 | 45 | 46 | 48 | 41 | 9 h 26 min | 3 min 46 s | 83.6 ‡ |
| Summary | **29** | 30 | 30 | 29 | 29 | 29 | 51 min | 33.9 s | 86.3 ‡ |
| Classification | **29** | 30 | 28 | 29 | 28 | 27 | 2 h 4 min | 1 min 23 s | 84.0 ‡ |

## Scores by level

| Level | Passed | Questions | R1 | R2 | R3 | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | **18** | 18 | 18 | 18 | 18 | 18 | 7 min | 8.2 s | 104.0 ‡ |
| L2 | **20** | 20 | 20 | 20 | 20 | 20 | 18 min | 18.4 s | 90.4 ‡ |
| L3 | **24** | 24 | 23 | 23 | 24 | 22 | 39 min | 32.9 s | 84.8 ‡ |
| L4 | **33** | 33 | 32 | 33 | 33 | 32 | 1 h 47 min | 1 min 5 s | 77.7 ‡ |
| L5 | **46** | 48 | 45 | 42 | 45 | 39 | 9 h 38 min | 4 min 1 s | 67.6 ‡ |
| L6 | **26** | 27 | 23 | 26 | 23 | 20 | 8 h 42 min | 6 min 27 s | 65.1 ‡ |

## Run settings

| Item | Value |
| --- | --- |
| Quantization | INT4 |
| Engine | muse‑inference 0.1.0rc7 |
| Effort | xhigh |
| Context | 1,000,000 |
| Output cap | 393,216 |
| KV cache | q4_gs32_zpf16 |
| LoRA | — |
| DFlash | on |
| Memory limit | — |
| temperature | 1.0 |
| top_p | 0.95 |
| top_k | 64 |
| min_p | 0 |
| presence_penalty | 0 |
| repeat_penalty | 1.0 |
| seed | 42/43/44 |

### Server arguments

File paths are shortened to names.

```text
python muse-inference serve --port 8096 --context 1000000 --concurrency 1 --prefix-cache-entries 4 --default-max-tokens 393216 --kv-storage q4_gs32_zpf16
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
| L1-12 | Reasoning | ✅ | ✅ | ✅ | ✅ |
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
| L2-01 | Coding | ✅ | ✅ | ✅ | ✅ |
| L2-02 | Coding | ✅ | ✅ | ✅ | ✅ |
| L2-03 | Coding | ✅ | ✅ | ✅ | ✅ |
| L2-04 | Coding | ✅ | ✅ | ✅ | ✅ |
| L2-05 | Coding | ✅ | ✅ | ✅ | ✅ |
| L2-06 | Coding | ✅ | ✅ | ✅ | ✅ |
| L2-07 | Coding | ✅ | ✅ | ✅ | ✅ |
| L2-08 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L2-09 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L2-10 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L2-11 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L2-12 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L2-13 | Coding | ✅ | ✅ | ✅ | ✅ |
| L2-14 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L2-15 | Summary | ✅ | ✅ | ✅ | ✅ |
| L2-16 | Classification | ✅ | ✅ | ✅ | ✅ |
| L2-17 | Summary | ✅ | ✅ | ✅ | ✅ |
| L2-18 | Summary | ✅ | ✅ | ✅ | ✅ |
| L2-19 | Classification | ✅ | ✅ | ✅ | ✅ |
| L2-20 | Classification | ✅ | ✅ | ✅ | ✅ |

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
| L3-09 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L3-10 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L3-11 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L3-12 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L3-13 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L3-14 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L3-15 | Coding | ❌ | ✅ | ✅ | ✅ |
| L3-16 | Coding | ✅ | ❌ | ✅ | ✅ |
| L3-17 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L3-18 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L3-19 | Summary | ✅ | ✅ | ✅ | ✅ |
| L3-20 | Classification | ✅ | ✅ | ✅ | ✅ |
| L3-21 | Summary | ✅ | ✅ | ✅ | ✅ |
| L3-22 | Summary | ✅ | ✅ | ✅ | ✅ |
| L3-23 | Classification | ✅ | ✅ | ✅ | ✅ |
| L3-24 | Classification | ✅ | ✅ | ✅ | ✅ |

</details>

<details>
<summary><b>L4</b> (33 questions)</summary>

| Question | Area | R1 | R2 | R3 | Majority |
| --- | --- | --- | --- | --- | --- |
| L4-01 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-02 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-03 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-04 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-05 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-06 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-07 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-08 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-09 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-10 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-11 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-12 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-13 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-14 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-15 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-16 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-17 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-18 | Summary | ✅ | ✅ | ✅ | ✅ |
| L4-19 | Classification | ✅ | ✅ | ✅ | ✅ |
| L4-20 | Summary | ✅ | ✅ | ✅ | ✅ |
| L4-21 | Summary | ✅ | ✅ | ✅ | ✅ |
| L4-22 | Classification | ✅ | ✅ | ✅ | ✅ |
| L4-23 | Classification | 🔶 | ✅ | ✅ | ✅ |
| L4-24 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-25 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-26 | Summary | ✅ | ✅ | ✅ | ✅ |
| L4-27 | Summary | ✅ | ✅ | ✅ | ✅ |
| L4-28 | Summary | ✅ | ✅ | ✅ | ✅ |
| L4-29 | Summary | ✅ | ✅ | ✅ | ✅ |
| L4-30 | Classification | ✅ | ✅ | ✅ | ✅ |
| L4-31 | Classification | ✅ | ✅ | ✅ | ✅ |
| L4-32 | Classification | ✅ | ✅ | ✅ | ✅ |
| L4-33 | Classification | ✅ | ✅ | ✅ | ✅ |

</details>

<details>
<summary><b>L5</b> (48 questions)</summary>

| Question | Area | R1 | R2 | R3 | Majority |
| --- | --- | --- | --- | --- | --- |
| L5-01 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-02 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-03 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-04 | Coding | ✅ | ✅ | ❌ | ✅ |
| L5-05 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-06 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-07 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-08 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-09 | Reasoning | ✅ | ❌ | ✅ | ✅ |
| L5-10 | Coding | ✅ | ❌ | ✅ | ✅ |
| L5-11 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-12 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-13 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-14 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-15 | Reasoning | ❌ | ✅ | ✅ | ✅ |
| L5-16 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-17 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-18 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-19 | Classification | ✅ | ✅ | ✅ | ✅ |
| L5-20 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-21 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-22 | Classification | ✅ | ✅ | ✅ | ✅ |
| L5-23 | Classification | ✅ | ✅ | ✅ | ✅ |
| L5-24 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-25 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-26 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-27 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-28 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-29 | Reasoning | ✅ | ❌ | ✅ | ✅ |
| L5-30 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-31 | Reasoning | ✅ | ❌ | ✅ | ✅ |
| L5-32 | Reasoning | ❌ | ✅ | ✅ | ✅ |
| L5-33 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-34 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-35 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-36 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-37 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-38 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-39 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-40 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-41 | Summary | ✅ | ❌ | ❌ | ❌ |
| L5-42 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-43 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-44 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-45 | Classification | ✅ | ✅ | ✅ | ✅ |
| L5-46 | Classification | ❌ | ❌ | ❌ | ❌ |
| L5-47 | Classification | ✅ | ✅ | ✅ | ✅ |
| L5-48 | Classification | ✅ | ✅ | ✅ | ✅ |

</details>

<details>
<summary><b>L6</b> (27 questions)</summary>

| Question | Area | R1 | R2 | R3 | Majority |
| --- | --- | --- | --- | --- | --- |
| L6-01 | Coding | ✅ | ✅ | ✅ | ✅ |
| L6-02 | Coding | ❌ | ✅ | ✅ | ✅ |
| L6-03 | Coding | ✅ | ✅ | ❌ | ✅ |
| L6-04 | Coding | ✅ | ✅ | ✅ | ✅ |
| L6-05 | Coding | ✅ | ✅ | ✅ | ✅ |
| L6-06 | Coding | ✅ | ✅ | ✅ | ✅ |
| L6-07 | Coding | ✅ | ✅ | ✅ | ✅ |
| L6-08 | Reasoning | ❌ | ❌ | ❌ | ❌ |
| L6-09 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L6-10 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L6-11 | Reasoning | ✅ | ✅ | ❌ | ✅ |
| L6-12 | Reasoning | ❌ | ✅ | ✅ | ✅ |
| L6-13 | Reasoning | ❌ | ✅ | ✅ | ✅ |
| L6-14 | Summary | ✅ | ✅ | ✅ | ✅ |
| L6-15 | Summary | ✅ | ✅ | ✅ | ✅ |
| L6-16 | Summary | ✅ | ✅ | ✅ | ✅ |
| L6-17 | Summary | ✅ | ✅ | ✅ | ✅ |
| L6-18 | Summary | ✅ | ✅ | ✅ | ✅ |
| L6-19 | Summary | ✅ | ✅ | ✅ | ✅ |
| L6-20 | Summary | ✅ | ✅ | ✅ | ✅ |
| L6-21 | Classification | ✅ | ✅ | ✅ | ✅ |
| L6-22 | Classification | ✅ | ✅ | ✅ | ✅ |
| L6-23 | Classification | ✅ | ✅ | ✅ | ✅ |
| L6-24 | Classification | ✅ | ✅ | ✅ | ✅ |
| L6-25 | Classification | ✅ | ✅ | ✅ | ✅ |
| L6-26 | Classification | ✅ | ✅ | ❌ | ✅ |
| L6-27 | Classification | ✅ | ✅ | ✅ | ✅ |

</details>
