[한국어](sonnet56-medium.md) · English

# Claude Sonnet 5.6 (medium)

[← Home](../../README.en.md) · [Open-weight rankings](../open-weight.en.md) · [Overall rankings (cloud included)](../overall.en.md) · [Coding rankings](../coding.en.md) · [Reasoning rankings](../reasoning.en.md) · [Summary rankings](../summary.en.md) · [Classification rankings](../classification.en.md) · [Model details](../models.en.md) · [Difficulty, speed and memory](../performance.en.md) · [v4.3 scores by round](../../ROUND_RESULTS.en.md) · [Benchmark and method](../method.en.md)

## At a glance

| Item | Value |
| --- | --- |
| Paper | v4.3 (59 re-answered, 111 from v4.2) |
| Overall rank | 17/24 |
| Open-weight rank | — |
| Majority passes | **160** (+9) / 170 |
| Passed all 3 rounds | 145 |
| Total time (3 rounds) | 1 h 7 min |
| Mean / median per question | 7.9 s / 4.0 s |
| Longest question | 2 min 25 s (L6-12) |
| tok/s | 105.7 ‡ |
| Output tokens: total / mean / maximum | 491,122 / 963 / 18,395 |
| Peak server RSS | — |
| Peak system wired | — |

## Results by round

| Round | Passed | Format only | Wrong | Unfinished | Time | Output tokens | RSS | wired |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | **156** | 11 | 3 | 0 | 21 min | 155,469 | — | — |
| R2 | **159** | 8 | 3 | 0 | 22 min | 163,801 | — | — |
| R3 | **156** | 9 | 5 | 0 | 24 min | 171,852 | — | — |

Format only means the content was checked against the answer key and is right. Unfinished means no answer because of the output or time limit.

## Scores by area

| Area | Passed | Questions | R1 | R2 | R3 | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Coding | **51** (+9) | 60 | 48 | 52 | 50 | 42 | 16 min | 5.2 s | 128.8 ‡ |
| Reasoning | **49** | 50 | 49 | 48 | 47 | 46 | 37 min | 14.6 s | 107.6 ‡ |
| Summary | **30** | 30 | 30 | 29 | 29 | 28 | 5 min | 3.3 s | 79.9 ‡ |
| Classification | **30** | 30 | 29 | 30 | 30 | 29 | 10 min | 6.6 s | 87.6 ‡ |

## Scores by level

| Level | Passed | Questions | R1 | R2 | R3 | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | **18** | 18 | 18 | 18 | 18 | 18 | 1 min | 1.5 s | 34.0 ‡ |
| L2 | **20** | 20 | 19 | 20 | 20 | 19 | 2 min | 2.2 s | 70.5 ‡ |
| L3 | **24** | 24 | 24 | 24 | 24 | 24 | 4 min | 3.3 s | 97.0 ‡ |
| L4 | **30** (+3) | 33 | 29 | 31 | 30 | 28 | 8 min | 4.9 s | 101.1 ‡ |
| L5 | **43** (+4) | 48 | 43 | 43 | 41 | 37 | 25 min | 10.3 s | 125.3 ‡ |
| L6 | **25** (+2) | 27 | 23 | 23 | 23 | 19 | 26 min | 19.5 s | 130.9 ‡ |

## Run settings

| Item | Value |
| --- | --- |
| Engine | Anthropic Cloud |
| Effort | medium |
| Sampling | server defaults |
| seed | cannot be set |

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
| L2-16 | Classification | ❌ | ✅ | ✅ | ✅ |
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
| L3-15 | Coding | ✅ | ✅ | ✅ | ✅ |
| L3-16 | Coding | ✅ | ✅ | ✅ | ✅ |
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
| L4-01 | Coding | 🔶 | 🔶 | 🔶 | 🔶 |
| L4-02 | Coding | 🔶 | ✅ | ✅ | ✅ |
| L4-03 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-04 | Coding | ✅ | 🔶 | 🔶 | 🔶 |
| L4-05 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-06 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-07 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-08 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-09 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-10 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-11 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-12 | Coding | 🔶 | ✅ | ✅ | ✅ |
| L4-13 | Coding | 🔶 | ✅ | 🔶 | 🔶 |
| L4-14 | Coding | ✅ | ✅ | ✅ | ✅ |
| L4-15 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-16 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-17 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L4-18 | Summary | ✅ | ✅ | ✅ | ✅ |
| L4-19 | Classification | ✅ | ✅ | ✅ | ✅ |
| L4-20 | Summary | ✅ | ✅ | ✅ | ✅ |
| L4-21 | Summary | ✅ | ✅ | ✅ | ✅ |
| L4-22 | Classification | ✅ | ✅ | ✅ | ✅ |
| L4-23 | Classification | ✅ | ✅ | ✅ | ✅ |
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
| L5-03 | Coding | ✅ | 🔶 | 🔶 | 🔶 |
| L5-04 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-05 | Coding | 🔶 | ✅ | ✅ | ✅ |
| L5-06 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-07 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-08 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-09 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-10 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-11 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-12 | Coding | ✅ | 🔶 | ✅ | ✅ |
| L5-13 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-14 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-15 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-16 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-17 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-18 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-19 | Classification | ✅ | ✅ | ✅ | ✅ |
| L5-20 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-21 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-22 | Classification | ✅ | ✅ | ✅ | ✅ |
| L5-23 | Classification | ✅ | ✅ | ✅ | ✅ |
| L5-24 | Coding | ✅ | ✅ | ❌ | ✅ |
| L5-25 | Coding | ✅ | 🔶 | 🔶 | 🔶 |
| L5-26 | Coding | ✅ | ✅ | 🔶 | ✅ |
| L5-27 | Coding | 🔶 | ✅ | 🔶 | 🔶 |
| L5-28 | Coding | ❌ | ✅ | ✅ | ✅ |
| L5-29 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-30 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-31 | Reasoning | ✅ | ✅ | ❌ | ✅ |
| L5-32 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-33 | Reasoning | ❌ | ❌ | ❌ | ❌ |
| L5-34 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-35 | Coding | 🔶 | 🔶 | ✅ | 🔶 |
| L5-36 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-37 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-38 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-39 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-40 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-41 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-42 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-43 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-44 | Summary | ✅ | ✅ | ✅ | ✅ |
| L5-45 | Classification | ✅ | ✅ | ✅ | ✅ |
| L5-46 | Classification | ✅ | ✅ | ✅ | ✅ |
| L5-47 | Classification | ✅ | ✅ | ✅ | ✅ |
| L5-48 | Classification | ✅ | ✅ | ✅ | ✅ |

</details>

<details>
<summary><b>L6</b> (27 questions)</summary>

| Question | Area | R1 | R2 | R3 | Majority |
| --- | --- | --- | --- | --- | --- |
| L6-01 | Coding | 🔶 | 🔶 | 🔶 | 🔶 |
| L6-02 | Coding | 🔶 | 🔶 | 🔶 | 🔶 |
| L6-03 | Coding | ✅ | ✅ | ✅ | ✅ |
| L6-04 | Coding | ✅ | ✅ | ✅ | ✅ |
| L6-05 | Coding | 🔶 | ✅ | ✅ | ✅ |
| L6-06 | Coding | 🔶 | ✅ | ✅ | ✅ |
| L6-07 | Coding | ✅ | ✅ | ✅ | ✅ |
| L6-08 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L6-09 | Reasoning | ✅ | ❌ | ✅ | ✅ |
| L6-10 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L6-11 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L6-12 | Reasoning | ✅ | ✅ | ❌ | ✅ |
| L6-13 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L6-14 | Summary | ✅ | ✅ | ✅ | ✅ |
| L6-15 | Summary | ✅ | ✅ | ❌ | ✅ |
| L6-16 | Summary | ✅ | ✅ | ✅ | ✅ |
| L6-17 | Summary | ✅ | ✅ | ✅ | ✅ |
| L6-18 | Summary | ✅ | ✅ | ✅ | ✅ |
| L6-19 | Summary | ✅ | ✅ | ✅ | ✅ |
| L6-20 | Summary | ✅ | ❌ | ✅ | ✅ |
| L6-21 | Classification | ✅ | ✅ | ✅ | ✅ |
| L6-22 | Classification | ✅ | ✅ | ✅ | ✅ |
| L6-23 | Classification | ✅ | ✅ | ✅ | ✅ |
| L6-24 | Classification | ✅ | ✅ | ✅ | ✅ |
| L6-25 | Classification | ✅ | ✅ | ✅ | ✅ |
| L6-26 | Classification | ✅ | ✅ | ✅ | ✅ |
| L6-27 | Classification | ✅ | ✅ | ✅ | ✅ |

</details>
