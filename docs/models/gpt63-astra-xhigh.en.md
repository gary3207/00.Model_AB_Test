[한국어](gpt63-astra-xhigh.md) · English

# GPT-6.3 Astra (xhigh)

[← Home](../../README.en.md) · [Open-weight rankings](../open-weight.en.md) · [Overall rankings (cloud included)](../overall.en.md) · [Coding rankings](../coding.en.md) · [Reasoning rankings](../reasoning.en.md) · [Summary rankings](../summary.en.md) · [Classification rankings](../classification.en.md) · [Model details](../models.en.md) · [Difficulty, speed and memory](../performance.en.md) · [v4.3 scores by round](../../ROUND_RESULTS.en.md) · [Benchmark and method](../method.en.md)

## At a glance

| Item | Value |
| --- | --- |
| Paper | v4.3 (59 re-answered, 111 from v4.2) |
| Overall rank | 1/25 |
| Open-weight rank | — |
| Average passes (3 rounds) | **170.0** / 170 |
| Majority passes (2 of 3) | 170 |
| Unanimous passes (3/3) | 170 |
| Total time (3 rounds) | 2 h 47 min |
| Mean / median per question | 19.6 s / 9.6 s |
| Longest question | 4 min 56 s (L5-01) |
| tok/s | 21.1 ‡ |
| Output tokens: total / mean / maximum | 315,970 / 620 / 7,663 |
| Peak server RSS | — |
| Peak system wired | — |

## Results by round

| Round | Passed | Format only | Wrong | Unfinished | Time | Output tokens | RSS | wired |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | **170** | 0 | 0 | 0 | 52 min | 101,284 | — | — |
| R2 | **170** | 0 | 0 | 0 | 57 min | 103,917 | — | — |
| R3 | **170** | 0 | 0 | 0 | 58 min | 110,769 | — | — |

Format only means the content was checked against the answer key and is right. Unfinished means no answer because of the output or time limit.

## Scores by area

| Area | Avg. passed | Questions | R1 | R2 | R3 | Majority | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Coding | **60.0** | 60 | 60 | 60 | 60 | 60 | 60 | 1 h 23 min | 27.7 s | 33.6 ‡ |
| Reasoning | **50.0** | 50 | 50 | 50 | 50 | 50 | 50 | 53 min | 21.1 s | 21.8 ‡ |
| Summary | **30.0** | 30 | 30 | 30 | 30 | 30 | 30 | 14 min | 9.2 s | 11.8 ‡ |
| Classification | **30.0** | 30 | 30 | 30 | 30 | 30 | 30 | 17 min | 11.5 s | 16.8 ‡ |

## Scores by level

| Level | Avg. passed | Questions | R1 | R2 | R3 | Majority | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | **18.0** | 18 | 18 | 18 | 18 | 18 | 18 | 6 min | 7.0 s | 8.1 ‡ |
| L2 | **20.0** | 20 | 20 | 20 | 20 | 20 | 20 | 7 min | 7.3 s | 14.6 ‡ |
| L3 | **24.0** | 24 | 24 | 24 | 24 | 24 | 24 | 12 min | 10.0 s | 21.5 ‡ |
| L4 | **33.0** | 33 | 33 | 33 | 33 | 33 | 33 | 21 min | 12.6 s | 19.1 ‡ |
| L5 | **48.0** | 48 | 48 | 48 | 48 | 48 | 48 | 1 h 4 min | 26.5 s | 33.3 ‡ |
| L6 | **27.0** | 27 | 27 | 27 | 27 | 27 | 27 | 57 min | 42.3 s | 33.4 ‡ |

## Run settings

| Item | Value |
| --- | --- |
| Engine | OpenAI Cloud |
| Effort | xhigh |
| Sampling | server defaults |
| seed | cannot be set |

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
| L1-17 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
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
| L2-07 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-08 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-09 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-10 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-11 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-12 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-13 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-14 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-15 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-16 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-17 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-18 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-19 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-20 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |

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
| L3-09 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-10 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-11 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-12 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-13 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-14 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-15 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-16 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-17 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-18 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-19 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-20 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-21 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-22 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-23 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-24 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |

</details>

<details>
<summary><b>L4</b> (33 questions)</summary>

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L4-01 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-02 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-03 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-04 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-05 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-06 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-07 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-08 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-09 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-10 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-11 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-12 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-13 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-14 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-15 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-16 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-17 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-18 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-19 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-20 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-21 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-22 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-23 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-24 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-25 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-26 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-27 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-28 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-29 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-30 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-31 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-32 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-33 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |

</details>

<details>
<summary><b>L5</b> (48 questions)</summary>

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L5-01 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-02 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-03 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-04 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-05 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-06 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-07 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-08 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-09 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-10 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-11 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-12 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-13 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-14 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-15 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-16 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-17 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-18 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-19 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-20 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-21 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-22 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-23 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-24 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-25 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-26 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-27 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-28 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-29 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-30 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-31 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-32 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-33 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-34 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-35 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-36 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-37 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-38 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-39 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-40 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-41 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-42 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-43 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-44 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-45 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-46 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-47 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-48 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |

</details>

<details>
<summary><b>L6</b> (27 questions)</summary>

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L6-01 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-02 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-03 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-04 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-05 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-06 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-07 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-08 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-09 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-10 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-11 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-12 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-13 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-14 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-15 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-16 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-17 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-18 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-19 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-20 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-21 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-22 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-23 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-24 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-25 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-26 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-27 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |

</details>
