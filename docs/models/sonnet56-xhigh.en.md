[한국어](sonnet56-xhigh.md) · English

# Claude Sonnet 5.6 (xhigh)

[← Home](../../README.en.md) · [Open-weight rankings](../open-weight.en.md) · [Overall rankings (cloud included)](../overall.en.md) · [Coding rankings](../coding.en.md) · [Reasoning rankings](../reasoning.en.md) · [Summary rankings](../summary.en.md) · [Classification rankings](../classification.en.md) · [Model details](../models.en.md) · [Difficulty, speed and memory](../performance.en.md) · [v4.3 scores by round](../../ROUND_RESULTS.en.md) · [Benchmark and method](../method.en.md)

## At a glance

| Item | Value |
| --- | --- |
| Paper | v4.2 |
| Overall rank | 3/24 |
| Open-weight rank | — |
| Majority passes | **169** (+1) / 170 |
| Passed all 3 rounds | 164 |
| Total time (3 rounds) | 2 h 8 min |
| Mean / median per question | 15.0 s / 7.3 s |
| Longest question | 3 min 29 s (L6-08) |
| tok/s | 133.2 ‡ |
| Output tokens: total / mean / maximum | 1,148,479 / 2,252 / 34,006 |
| Peak server RSS | — |
| Peak system wired | — |

## Results by round

| Round | Passed | Format only | Wrong | Unfinished | Time | Output tokens | RSS | wired |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | **168** | 2 | 0 | 0 | 42 min | 391,455 | — | — |
| R2 | **168** | 2 | 0 | 0 | 42 min | 387,193 | — | — |
| R3 | **166** | 4 | 0 | 0 | 44 min | 369,831 | — | — |

Format only means the content was checked against the answer key and is right. Unfinished means no answer because of the output or time limit.

## Scores by area

| Area | Passed | Questions | R1 | R2 | R3 | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Coding | **59** (+1) | 60 | 58 | 58 | 56 | 54 | 32 min | 10.7 s | 146.3 ‡ |
| Reasoning | **50** | 50 | 50 | 50 | 50 | 50 | 1 h 7 min | 26.8 s | 132.5 ‡ |
| Summary | **30** | 30 | 30 | 30 | 30 | 30 | 9 min | 6.2 s | 113.7 ‡ |
| Classification | **30** | 30 | 30 | 30 | 30 | 30 | 19 min | 12.9 s | 121.6 ‡ |

## Scores by level

| Level | Passed | Questions | R1 | R2 | R3 | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | **18** | 18 | 18 | 18 | 18 | 18 | 2 min | 2.7 s | 45.2 ‡ |
| L2 | **20** | 20 | 20 | 20 | 20 | 20 | 4 min | 3.8 s | 82.6 ‡ |
| L3 | **24** | 24 | 24 | 24 | 24 | 24 | 6 min | 5.4 s | 126.2 ‡ |
| L4 | **33** | 33 | 33 | 33 | 33 | 33 | 14 min | 8.2 s | 133.2 ‡ |
| L5 | **47** (+1) | 48 | 47 | 47 | 45 | 45 | 52 min | 21.6 s | 145.8 ‡ |
| L6 | **27** | 27 | 26 | 26 | 26 | 24 | 50 min | 37.0 s | 154.4 ‡ |

## Run settings

| Item | Value |
| --- | --- |
| Engine | Anthropic Cloud |
| Effort | xhigh |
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
| L5-03 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-04 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-05 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-06 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-07 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-08 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-09 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-10 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-11 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-12 | Coding | ✅ | ✅ | ✅ | ✅ |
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
| L5-24 | Coding | 🔶 | 🔶 | 🔶 | 🔶 |
| L5-25 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-26 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-27 | Coding | ✅ | ✅ | 🔶 | ✅ |
| L5-28 | Coding | ✅ | ✅ | 🔶 | ✅ |
| L5-29 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-30 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-31 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-32 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-33 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L5-34 | Coding | ✅ | ✅ | ✅ | ✅ |
| L5-35 | Coding | ✅ | ✅ | ✅ | ✅ |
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
| L6-01 | Coding | ✅ | ✅ | ✅ | ✅ |
| L6-02 | Coding | 🔶 | ✅ | ✅ | ✅ |
| L6-03 | Coding | ✅ | ✅ | ✅ | ✅ |
| L6-04 | Coding | ✅ | ✅ | ✅ | ✅ |
| L6-05 | Coding | ✅ | ✅ | 🔶 | ✅ |
| L6-06 | Coding | ✅ | ✅ | ✅ | ✅ |
| L6-07 | Coding | ✅ | 🔶 | ✅ | ✅ |
| L6-08 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L6-09 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L6-10 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L6-11 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L6-12 | Reasoning | ✅ | ✅ | ✅ | ✅ |
| L6-13 | Reasoning | ✅ | ✅ | ✅ | ✅ |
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
| L6-26 | Classification | ✅ | ✅ | ✅ | ✅ |
| L6-27 | Classification | ✅ | ✅ | ✅ | ✅ |

</details>
