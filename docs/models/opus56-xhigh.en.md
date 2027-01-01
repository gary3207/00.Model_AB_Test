[한국어](opus56-xhigh.md) · English

# Claude Opus 5.6 (xhigh)

[← Home](../../README.en.md) · [Open-weight rankings](../open-weight.en.md) · [Overall rankings (cloud included)](../overall.en.md) · [Coding rankings](../coding.en.md) · [Reasoning rankings](../reasoning.en.md) · [Summary rankings](../summary.en.md) · [Classification rankings](../classification.en.md) · [Model details](../models.en.md) · [Difficulty, speed and memory](../performance.en.md) · [v4.3 scores by round](../../ROUND_RESULTS.en.md) · [Benchmark and method](../method.en.md)

## At a glance

| Item | Value |
| --- | --- |
| Paper | v4.3 (59 re-answered, 111 from v4.2) |
| Overall rank | 2/25 |
| Open-weight rank | — |
| Average passes (3 rounds) | **169.7** / 170 |
| Majority passes (2 of 3) | 170 |
| Unanimous passes (3/3) | 169 |
| Total time (3 rounds) | 1 h 28 min |
| Mean / median per question | 10.4 s / 4.8 s |
| Longest question | 2 min 12 s (L6-08) |
| tok/s | 89.5 ‡ |
| Output tokens: total / mean / maximum | 565,170 / 1,108 / 16,093 |
| Peak server RSS | — |
| Peak system wired | — |

## Results by round

| Round | Passed | Format only | Wrong | Unfinished | Time | Output tokens | RSS | wired |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | **170** | 0 | 0 | 0 | 29 min | 184,606 | — | — |
| R2 | **170** | 0 | 0 | 0 | 30 min | 192,013 | — | — |
| R3 | **169** | 0 | 1 | 0 | 29 min | 188,551 | — | — |

Format only means the content was checked against the answer key and is right. Unfinished means no answer because of the output or time limit.

## Scores by area

| Area | Avg. passed | Questions | R1 | R2 | R3 | Majority | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Coding | **60.0** | 60 | 60 | 60 | 60 | 60 | 60 | 29 min | 9.7 s | 112.9 ‡ |
| Reasoning | **49.7** | 50 | 50 | 50 | 49 | 50 | 49 | 43 min | 17.1 s | 95.7 ‡ |
| Summary | **30.0** | 30 | 30 | 30 | 30 | 30 | 30 | 5 min | 3.4 s | 58.0 ‡ |
| Classification | **30.0** | 30 | 30 | 30 | 30 | 30 | 30 | 11 min | 7.3 s | 61.9 ‡ |

## Scores by level

| Level | Avg. passed | Questions | R1 | R2 | R3 | Majority | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | **18.0** | 18 | 18 | 18 | 18 | 18 | 18 | 2 min | 1.7 s | 31.4 ‡ |
| L2 | **19.7** | 20 | 20 | 20 | 19 | 20 | 19 | 2 min | 2.2 s | 52.8 ‡ |
| L3 | **24.0** | 24 | 24 | 24 | 24 | 24 | 24 | 4 min | 3.7 s | 95.0 ‡ |
| L4 | **33.0** | 33 | 33 | 33 | 33 | 33 | 33 | 9 min | 5.5 s | 80.7 ‡ |
| L5 | **48.0** | 48 | 48 | 48 | 48 | 48 | 48 | 39 min | 16.1 s | 108.9 ‡ |
| L6 | **27.0** | 27 | 27 | 27 | 27 | 27 | 27 | 32 min | 23.7 s | 105.8 ‡ |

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
| L2-11 | Reasoning | ✅ | ✅ | ❌ | 2/3 | ✅ |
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
