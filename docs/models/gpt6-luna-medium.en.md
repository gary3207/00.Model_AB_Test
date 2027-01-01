[한국어](gpt6-luna-medium.md) · English

# GPT-6 Luna (medium)

[← Home](../../README.en.md) · [Open-weight rankings](../open-weight.en.md) · [Overall rankings (cloud included)](../overall.en.md) · [Coding rankings](../coding.en.md) · [Reasoning rankings](../reasoning.en.md) · [Summary rankings](../summary.en.md) · [Classification rankings](../classification.en.md) · [Model details](../models.en.md) · [Difficulty, speed and memory](../performance.en.md) · [v4.3 scores by round](../../ROUND_RESULTS.en.md) · [Benchmark and method](../method.en.md)

## At a glance

| Item | Value |
| --- | --- |
| Paper | v4.3 (59 re-answered, 111 from v4.2) |
| Overall rank | 25/25 |
| Open-weight rank | — |
| Average passes (3 rounds) | **116.3** (+1.3) / 170 |
| Majority passes (2 of 3) | 122 |
| Unanimous passes (3/3) | 87 |
| Total time (3 rounds) | 1 h 55 min |
| Mean / median per question | 13.5 s / 10.8 s |
| Longest question | 50.0 s (L6-04) |
| tok/s | 37.5 ‡ |
| Output tokens: total / mean / maximum | 288,971 / 567 / 2,724 |
| Peak server RSS | — |
| Peak system wired | — |

## Results by round

| Round | Passed | Format only | Wrong | Unfinished | Time | Output tokens | RSS | wired |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | **113** | 1 | 56 | 0 | 38 min | 95,970 | — | — |
| R2 | **118** | 3 | 49 | 0 | 38 min | 94,382 | — | — |
| R3 | **118** | 0 | 52 | 0 | 39 min | 98,619 | — | — |

Format only means the content was checked against the answer key and is right. Unfinished means no answer because of the output or time limit.

## Scores by area

| Area | Avg. passed | Questions | R1 | R2 | R3 | Majority | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Coding | **47.7** | 60 | 47 | 50 | 46 | 50 | 38 | 41 min | 13.8 s | 48.6 ‡ |
| Reasoning | **24.7** | 50 | 22 | 25 | 27 | 27 | 15 | 41 min | 16.3 s | 40.1 ‡ |
| Summary | **27.3** | 30 | 27 | 28 | 27 | 29 | 23 | 15 min | 9.9 s | 24.7 ‡ |
| Classification | **16.7** (+1.3) | 30 | 17 | 15 | 18 | 16 | 11 | 18 min | 11.9 s | 30.0 ‡ |

## Scores by level

| Level | Avg. passed | Questions | R1 | R2 | R3 | Majority | Unanimous (3/3) | Time | Mean / question | tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | **18.0** | 18 | 18 | 18 | 18 | 18 | 18 | 3 min | 3.5 s | 14.3 ‡ |
| L2 | **18.0** | 20 | 16 | 19 | 19 | 18 | 16 | 5 min | 5.3 s | 23.3 ‡ |
| L3 | **21.0** | 24 | 21 | 20 | 22 | 22 | 17 | 11 min | 9.0 s | 36.8 ‡ |
| L4 | **25.3** (+0.7) | 33 | 24 | 25 | 27 | 27 | 20 | 21 min | 12.8 s | 35.3 ‡ |
| L5 | **23.7** (+0.7) | 48 | 25 | 25 | 21 | 27 | 10 | 44 min | 18.3 s | 46.6 ‡ |
| L6 | **10.3** | 27 | 9 | 11 | 11 | 10 | 6 | 31 min | 22.8 s | 45.8 ‡ |

## Run settings

| Item | Value |
| --- | --- |
| Engine | OpenAI Cloud |
| Effort | medium |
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
| L2-01 | Coding | ❌ | ✅ | ❌ | 1/3 | ❌ |
| L2-02 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-03 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-04 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-05 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-06 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-07 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-08 | Reasoning | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L2-09 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-10 | Reasoning | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L2-11 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-12 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-13 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L2-14 | Reasoning | ❌ | ✅ | ✅ | 2/3 | ✅ |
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
| L3-07 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L3-08 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-09 | Reasoning | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L3-10 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-11 | Reasoning | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L3-12 | Reasoning | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L3-13 | Reasoning | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L3-14 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-15 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-16 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-17 | Reasoning | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L3-18 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-19 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-20 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-21 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-22 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L3-23 | Classification | ✅ | ❌ | ❌ | 1/3 | ❌ |
| L3-24 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |

</details>

<details>
<summary><b>L4</b> (33 questions)</summary>

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L4-01 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-02 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L4-03 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-04 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-05 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-06 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-07 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-08 | Reasoning | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L4-09 | Reasoning | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L4-10 | Reasoning | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L4-11 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-12 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-13 | Coding | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L4-14 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-15 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L4-16 | Reasoning | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L4-17 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-18 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-19 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-20 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-21 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-22 | Classification | ❌ | 🔶 | ❌ | 0/3 | ❌ |
| L4-23 | Classification | ❌ | 🔶 | ✅ | 1/3 | ❌ |
| L4-24 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L4-25 | Reasoning | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-26 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-27 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-28 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-29 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-30 | Classification | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L4-31 | Classification | ✅ | ❌ | ❌ | 1/3 | ❌ |
| L4-32 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L4-33 | Classification | ❌ | ❌ | ❌ | 0/3 | ❌ |

</details>

<details>
<summary><b>L5</b> (48 questions)</summary>

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L5-01 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-02 | Coding | ✅ | ❌ | ❌ | 1/3 | ❌ |
| L5-03 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-04 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-05 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-06 | Reasoning | ❌ | ✅ | ❌ | 1/3 | ❌ |
| L5-07 | Reasoning | ✅ | ❌ | ❌ | 1/3 | ❌ |
| L5-08 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-09 | Reasoning | ❌ | ✅ | ❌ | 1/3 | ❌ |
| L5-10 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L5-11 | Coding | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L5-12 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L5-13 | Coding | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L5-14 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-15 | Reasoning | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-16 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-17 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-18 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-19 | Classification | ✅ | 🔶 | ❌ | 1/3 | ❌ |
| L5-20 | Summary | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-21 | Summary | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L5-22 | Classification | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-23 | Classification | 🔶 | ❌ | ❌ | 0/3 | ❌ |
| L5-24 | Coding | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-25 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-26 | Coding | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-27 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-28 | Coding | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L5-29 | Reasoning | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L5-30 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-31 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-32 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-33 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-34 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-35 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-36 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-37 | Coding | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L5-38 | Coding | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-39 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-40 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-41 | Summary | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L5-42 | Summary | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L5-43 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-44 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-45 | Classification | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L5-46 | Classification | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L5-47 | Classification | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L5-48 | Classification | ✅ | ❌ | ✅ | 2/3 | ✅ |

</details>

<details>
<summary><b>L6</b> (27 questions)</summary>

| Question | Area | R1 | R2 | R3 | Passes | Majority |
| --- | --- | --- | --- | --- | --- | --- |
| L6-01 | Coding | ❌ | ✅ | ❌ | 1/3 | ❌ |
| L6-02 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-03 | Coding | ❌ | ✅ | ❌ | 1/3 | ❌ |
| L6-04 | Coding | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-05 | Coding | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-06 | Coding | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-07 | Coding | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-08 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-09 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-10 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-11 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-12 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-13 | Reasoning | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-14 | Summary | ✅ | ✅ | ❌ | 2/3 | ✅ |
| L6-15 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-16 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-17 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-18 | Summary | ✅ | ✅ | ✅ | 3/3 | ✅ |
| L6-19 | Summary | ❌ | ✅ | ✅ | 2/3 | ✅ |
| L6-20 | Summary | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L6-21 | Classification | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L6-22 | Classification | ✅ | ❌ | ✅ | 2/3 | ✅ |
| L6-23 | Classification | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-24 | Classification | ❌ | ❌ | ✅ | 1/3 | ❌ |
| L6-25 | Classification | ❌ | ✅ | ❌ | 1/3 | ❌ |
| L6-26 | Classification | ❌ | ❌ | ❌ | 0/3 | ❌ |
| L6-27 | Classification | ❌ | ❌ | ❌ | 0/3 | ❌ |

</details>
