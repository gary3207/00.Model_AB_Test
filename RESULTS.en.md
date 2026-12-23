> 🇰🇷 한국어: [RESULTS.md](RESULTS.md)

# Local model A/B benchmark results

**As of 2026-12-23 KST · Mac Studio M5 Ultra · 512 GiB unified memory**

Each Korean-language question was attempted once in a fresh, tool-free conversation.

[Leaderboard](#leaderboard) · [Scores by run](#scores-by-run) · [Throughput and memory](#throughput-and-memory) · [Question-level results](#question-level-results) · [Failure analysis](#failure-analysis) · [Runtime speed probes](#runtime-speed-probes)

## Leaderboard

Sorted by **total questions passed**, with ties broken by **decode speed**. Each row is one model, engine, LoRA, and DFlash combination. Configurations tested in separate batches have their results merged.

**First place: Muse Glimmer 1.5 on llama.cpp without LoRA or DFlash, 121/123.** Second-place Mistral 5 Nano passed one fewer question but was about 1.7× as fast.

| Rank | Model · quantization | Engine | LoRA | DFlash | Passed / attempted | tok/s | Memory | Ref: v1 56 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | **Muse Glimmer 1.5 · UD-Q4_K_XL** | llama.cpp | — | — | **121**/123 (98.4%) | 46.1 | RSS 39.18 GiB (7.7%) | 56/56 |
| 🥈 | **Mistral 5 Nano · MXFP4** | llama.cpp | — | — | **120**/123 (97.6%) | 78.6 | RSS 67.82 GiB (13.2%) | 56/56 |
| 🥉 | **Muse Glimmer 1.5 · UD-Q4_K_XL** | llama.cpp | — | ✅ | **119**/123 (96.7%) | 79.9 | RSS 40.9 GiB (8.0%) | 56/56 |
| 4 | **DeepSeek V4.1 Flash · UD-Q2_K_XL** | llama.cpp | — | — | **104**/108 (96.3%) | 44.4 | RSS 271.3 GiB (53.0%) | 54/56 |
| 5 | **Qwen4-35B-A3B · Q4_K_M** | Splash 1.8.1 | ✅ | ✅ | **91**/123 (74.0%) | 361.8 | RSS 15.82 GiB (3.1%) | 46/56 |
| 6 | **Mistral 5 Flash · MXFP4** | llama.cpp | — | — | **55**/56 (98.2%) | 31.3 | wired 242 GiB (47.3%) | 55/56 |
| 7 | **Qwen4-35B-A3B · Q4_K_M** | llama.cpp | ✅ | — | **52**/56 (92.9%) | 95.4 | RSS 32.4 GiB (6.3%) | 52/56 |
| 8 | **Qwen3.8-Flash-Next · Q8_0** | llama.cpp | — | — | **52**/56 (92.9%) | 58.7 | RSS 132.7 GiB (25.9%) | 52/56 |
| 9 | **Qwen4-35B-A3B · Q4_K_M** | llama.cpp | — | — | **50**/56 (89.3%) | 96.4 | RSS 21.4 GiB (4.2%) | 50/56 |
| 10 | **GLM-5.3-Flash · Q4_K** | llama.cpp | — | — | **46**/56 (82.1%) | 39.0 | RSS 175.7 GiB (34.3%) | 46/56 |

**Still being measured:** Qwen4 + LoRA (llama.cpp), DeepSeek V4.1 Flash, Mistral 5 Flash, and Qwen3.8 Flash Next are running or queued for their remaining questions. Their pass counts and ranks may rise once scored. Qwen4 without LoRA and GLM-5.3 Flash are not scheduled for more questions.

### Scores by area for configurations with all 123 questions

| Rank | Configuration | Coding | Reasoning | Summary | Classification | Missed |
| --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Muse Glimmer 1.5 | 53/53 | 39/40 | 15/15 | 14/15 | L1-17, L5-32 |
| 🥈 | Mistral 5 Nano | 53/53 | 39/40 | 15/15 | 13/15 | L1-17, L5-23, L5-32 |
| 🥉 | Muse Glimmer 1.5 + DFlash | 50/53 | 39/40 | 15/15 | 15/15 | L5-24, L5-26, L5-28, L5-29 |
| 5 | Qwen4-35B-A3B + LoRA + DFlash | 43/53 | 28/40 | 12/15 | 8/15 | L1-12, L1-16, L1-17, L1-18, L2-03, L2-14, L2-18, L2-19, L3-14, L3-17, L3-21, L3-23, L4-01, L4-02, L4-08, L4-09, L4-10, L4-13, L4-23, L5-01, L5-04, L5-09, L5-10, L5-16, L5-19, L5-23, L5-24, L5-25, L5-26, L5-29, L5-32, L5-33 |

**Reading the table**

- Merged runs: Glimmer + DFlash combines the 108-question run (B-01) with the 15 additions (N-01). Mistral 5 Nano combines B-03 with N-02. Qwen4 + LoRA + DFlash (Splash) combines the 56-question run (V1-06) with the remaining 67 (R-01). Glimmer without DFlash attempted all 123 in one run.
- The output cap was 600,000 tokens for B-01 and 393,216 for N-01. No B-01 response reached 393,216 tokens.
- tok/s is the median per-question decode speed over all attempted questions. Memory percentages are relative to 512 GiB; merged rows show the largest recorded value. Glimmer + DFlash memory was measured only during the 108-question run, and Qwen4 + LoRA + DFlash memory only during the 67-question run. Measurement methods vary and are listed under [Throughput and memory](#throughput-and-memory).
- Where a configuration was measured twice, the later run is used. The earlier v1 runs scored 55/56 for Glimmer + DFlash and 54/56 for DeepSeek.
- Each question was attempted once, so a gap of one or two questions may be chance. The results do not establish that DFlash caused the score difference.

## Scores by run

<details>
<summary>Raw scores for all 15 runs, the 15-question comparison, and passes by difficulty</summary>

Passes / questions in scope. `—` means not applicable or not run. Dates are in 2026 KST.

| ID | Date | Suite | Model · quantization | Coding | Reasoning | Summary | Classification | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| V1-01 | 12-05 | v1 | GLM-5.3-Flash · Q4_K | 23/32 | 23/24 | — | — | **46/56** |
| V1-02 | 12-05 | v1 | Qwen4-35B-A3B · Q4_K_M | 30/32 | 20/24 | — | — | **50/56** |
| V1-03 | 12-11 | v1 | Qwen3.8-Flash-Next · Q8_0 | 28/32 | 24/24 | — | — | **52/56** |
| V1-04 | 12-11 | v1 | Qwen4-35B-A3B · Q4_K_M + LoRA | 30/32 | 22/24 | — | — | **52/56** |
| V1-05 | 12-19 | v1 | Muse Glimmer 1.5 · UD-Q4_K_XL | 32/32 | 23/24 | — | — | **55/56** |
| V1-06 | 12-19 | v1 | Qwen4-35B-A3B · Q4_K_M + LoRA | 27/32 | 19/24 | — | — | **46/56** |
| V1-07 | 12-19 | v1 | Mistral 5 Flash (NemoChonk) · MXFP4 | 32/32 | 23/24 | — | — | **55/56** |
| V1-08 | 12-19 | v1 | DeepSeek V4.1 Flash · UD-Q2_K_XL | 31/32 | 23/24 | — | — | **54/56** |
| B-01 | 12-20 | v2.1 | Muse Glimmer 1.5 · UD-Q4_K_XL | 43/43 | 35/35 | 15/15 | 15/15 | **108/108** |
| B-02 | 12-20 | v2.1 | DeepSeek V4.1 Flash · UD-Q2_K_XL | 42/43 | 34/35 | 15/15 | 13/15 | **104/108** |
| B-03 | 12-22–23 | v2.1 | Mistral 5 Nano · MXFP4 | 43/43 | 35/35 | 15/15 | 13/15 | **106/108** |
| F-01 | 12-22–23 | v3 | Muse Glimmer 1.5 · UD-Q4_K_XL | 53/53 | 39/40 | 15/15 | 14/15 | **121/123** |
| N-01 | 12-22 | v3 · 15 | Muse Glimmer 1.5 · UD-Q4_K_XL | 7/10 | 4/5 | — | — | **11/15** |
| N-02 | 12-22 | v3 · 15 | Mistral 5 Nano · MXFP4 | 10/10 | 4/5 | — | — | **14/15** |
| R-01 | 12-23 | v3 · 67 | Qwen4-35B-A3B · Q4_K_M + LoRA | 16/21 | 9/16 | 12/15 | 8/15 | **45/67** |

### v3 additions: matched 15-question comparison

| ID | Configuration | Coding | Reasoning | Bug fixing | Overall | Median decode (tok/s) |
| --- | --- | --- | --- | --- | --- | --- |
| F-01 | Glimmer · no DFlash | 5/5 | 4/5 | 5/5 | 14/15 | 45.78 |
| N-01 | Glimmer · DFlash | 2/5 | 4/5 | 5/5 | 11/15 | 72.91 |
| N-02 | Mistral 5 Nano | 5/5 | 4/5 | 5/5 | 14/15 | 74.67 |
| R-01 | Qwen4 + LoRA + DFlash (Splash) | 2/5 | 2/5 | 5/5 | 9/15 | 351.40 |

### Passes by difficulty

| ID | L1 | L2 | L3 | L4 | L5 |
| --- | --- | --- | --- | --- | --- |
| V1-01 | 10/10 | 11/12 | 10/14 | 10/11 | 5/9 |
| V1-02 | 10/10 | 12/12 | 13/14 | 10/11 | 5/9 |
| V1-03 | 10/10 | 9/12 | 14/14 | 11/11 | 8/9 |
| V1-04 | 10/10 | 12/12 | 14/14 | 10/11 | 6/9 |
| V1-05 | 10/10 | 12/12 | 14/14 | 11/11 | 8/9 |
| V1-06 | 10/10 | 11/12 | 13/14 | 6/11 | 6/9 |
| V1-07 | 10/10 | 12/12 | 14/14 | 10/11 | 9/9 |
| V1-08 | 10/10 | 12/12 | 14/14 | 10/11 | 8/9 |
| B-01 | 18/18 | 20/20 | 24/24 | 23/23 | 23/23 |
| B-02 | 18/18 | 20/20 | 24/24 | 21/23 | 21/23 |
| B-03 | 17/18 | 20/20 | 24/24 | 23/23 | 22/23 |
| F-01 | 17/18 | 20/20 | 24/24 | 23/23 | 37/38 |
| N-01 | — | — | — | — | 11/15 |
| N-02 | — | — | — | — | 14/15 |
| R-01 | 4/8 | 5/8 | 7/10 | 10/12 | 19/29 |

</details>

v2 is the intermediate 88-question edition. There was no standalone full v2 run. The [public v1 question set](문항목록_v1.md) contains the 56 original prompts and examples. The v2.1 and v3 descriptions below summarize what each question tests, without releasing their full prompts or judging material.

## Throughput and memory

Generation TPS is the median **decode tokens per second** recorded by the server for individual questions. Tokenizers, engines, and quantizations differ. **Hardware TOPS was not measured.** Request time excludes model loading. The manually stopped B-02 attempt counts in the score denominator but has no official `wall_s` or TPS and is omitted from timing aggregates.

| ID | Runtime | Server context | Output cap | Effort | Median tok/s (samples) | Request min | Server RSS | System wired | Memory basis |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| V1-01 | llama.cpp b1-1715275 | 65,536 | 60,000 | Server default | 39.01 (56/56) | 299.2 | 175.7 GiB (34.3%) | — | Point-in-time |
| V1-02 | llama.cpp b1-c1ba741 | 65,536 | 60,000 | Server default | 96.42 (56/56) | 56.3 | 21.4 GiB (4.2%) | — | Point-in-time |
| V1-03 | llama.cpp b13146 | 262,144 | 261,414–261,909 | xhigh | 58.75 (56/56) | 509.1 | 132.7 GiB (25.9%) | — | Point-in-time |
| V1-04 | llama.cpp b13146 | 524,288 | 393,216 | xhigh | 95.35 (56/56) | 135.6 | 32.4 GiB (6.3%) | — | Point-in-time |
| V1-05 | llama.cpp b13494 + DFlash-2 | 1,000,192 | 393,216 | xhigh | 80.75 (56/56) | 62.9 | — | — | — |
| V1-06 | Splash 1.8.1 + DFlash2 | 1,000,000 | 393,216 | xhigh | 365.92 (56/56) | 22.2 | — | — | — |
| V1-07 | llama.cpp b13494 | 1,000,192 | 393,216 | max | 31.28 (56/56) | 239.8 | — | 242 GiB (47.3%) | Point-in-time |
| V1-08 | llama.cpp b13494 | 1,000,192 | 393,216 | max | 44.84 (56/56) | 234.7 | — | 202 GiB (39.5%) | Point-in-time |
| B-01 | llama.cpp b13494 + DFlash-2 | 1,000,192 | 600,000 | xhigh | 80.96 (108/108) | 100.2 | 40.9 GiB (8.0%) | 43 GiB (8.4%) | 30 s sampled peak |
| B-02 | llama.cpp b13494 | 1,000,192 | 600,000 | max | 44.44 (107/108) | 377.0 | 271.3 GiB (53.0%) | 203.5 GiB (39.7%) | 30 s sampled peak |
| B-03 | llama.cpp b13494 | 1,000,192 | 393,216 | max | 79.09 (108/108) | 257.4 | 67.82 GiB (13.2%) | 128.64 GiB (25.1%) | 30 s sampled peak |
| F-01 | llama.cpp b13494 · no DFlash | 1,000,192 | 393,216 | xhigh | 46.11 (123/123) | 328.6 | 39.18 GiB (7.7%) | 41.88 GiB (8.2%) | 30 s sampled peak |
| N-01 | llama.cpp b13494 + DFlash-2 | 1,000,192 | 393,216 | xhigh | 72.91 (15/15) | 201.1 | — | — | — |
| N-02 | llama.cpp b13494 | 1,000,192 | 393,216 | max | 74.67 (15/15) | 280.5 | 67.78 GiB (13.2%) | 94.66 GiB (18.5%) | 30 s sampled peak |
| R-01 | Splash 1.8.1 + DFlash2 | 1,000,000 | 393,216 | xhigh | 359.57 (67/67) | 53.4 | 15.82 GiB (3.1%) | 46.12 GiB (9.0%) | 30 s sampled peak |

Percentages are the reported GiB divided by 512 GiB of physical memory. RSS is resident memory of the server process; wired is system-wide pinned memory. Do not add them or treat them as GPU-only memory. V1-03 and V1-04 are converted to GiB from KiB values recorded just after server start. `—` means unmeasured or unavailable.

Runs used temperature 0 and seed 42. `xhigh` and `max` are requested settings, not equivalent reasoning budgets. The two earlier v2.1 runs used a 600,000-token cap; later primary runs used 393,216. A configured server context is not a validated input length. A separate 20-item Splash run and the same subset of the full run also differed (17/20 vs. 14/20; caps differed too).

## Question-level results

The L1–L5 prefix denotes increasing difficulty. `Pass` is a full pass; `Wrong` is an incorrect answer; `Length` is a generation cap; `Format` is invalid answer format; `Runtime` is a submission runtime error; `Code timeout` is a submitted-program time limit; `Stopped` is a manual stop. `—` marks questions outside a run’s scope. Column IDs refer to the run tables above.

### Question catalog and v2.1/v3 results

<details>
<summary>L1 · 18 questions</summary>

| ID | Added | Type | What the question tests | B-01 | B-02 | B-03 | F-01 | N-01 | N-02 | R-01 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1-01 | v1 | Coding | Count the minimum number of six-slot boxes needed for the seedlings. | Pass | Pass | Pass | Pass | — | — | — |
| L1-02 | v1 | Coding | Remove one exact temporary prefix without changing the rest of the string. | Pass | Pass | Pass | Pass | — | — | — |
| L1-03 | v1 | Coding | Count non-null readings, matching SQL `COUNT(column)`. | Pass | Pass | Pass | Pass | — | — | — |
| L1-04 | v1 | Coding | Map symbols to legend names while preserving order and duplicates. | Pass | Pass | Pass | Pass | — | — | — |
| L1-05 | v1 | Coding | Sort integer offsets numerically without dropping duplicates. | Pass | Pass | Pass | Pass | — | — | — |
| L1-06 | v1 | Coding | Apply indexed label replacements in the order received. | Pass | Pass | Pass | Pass | — | — | — |
| L1-07 | v1 | Reasoning | Count comparisons per call in a linear search that stops on the first match. | Pass | Pass | Pass | Pass | — | — | — |
| L1-08 | v1 | Reasoning | Predict the serialized values after mutating a list shared by two variables. | Pass | Pass | Pass | Pass | — | — | — |
| L1-09 | v1 | Reasoning | Find the regression input that exposes a strict versus inclusive boundary. | Pass | Pass | Pass | Pass | — | — | — |
| L1-10 | v1 | Reasoning | Count UTF-8 bytes in phrases containing Hangul, Latin letters, and spaces. | Pass | Pass | Pass | Pass | — | — | — |
| L1-11 | v2 | Coding | Count all `ABA` occurrences, including overlaps. | Pass | Pass | Pass | Pass | — | — | Pass |
| L1-12 | v2 | Reasoning | Distinguish true, false, and undetermined claims from a one-way implication. | Pass | Pass | Pass | Pass | — | — | Length |
| L1-13 | v2 | Summary | Extract confirmed event details from the latest notice and leave the fee unresolved. | Pass | Pass | Pass | Pass | — | — | Pass |
| L1-14 | v2 | Classification | Classify returns as pending, on time, or late from the due and return dates. | Pass | Pass | Pass | Pass | — | — | Pass |
| L1-15 | v2.1 | Summary | Summarize the actual cause, repair, and observed outcome of an umbrella fault. | Pass | Pass | Pass | Pass | — | — | Pass |
| L1-16 | v2.1 | Summary | Separate completed work from the handoff task and identify where its supplies are kept. | Pass | Pass | Pass | Pass | — | — | Wrong |
| L1-17 | v2.1 | Classification | Classify lost-property messages as handing in a found item, looking up one's own item, or other. | Pass | Pass | Wrong | Wrong | — | — | Wrong |
| L1-18 | v2.1 | Classification | Classify replies to walk invitations as accepted, declined, or undecided. | Pass | Pass | Pass | Pass | — | — | Wrong |

</details>

<details>
<summary>L2 · 20 questions</summary>

| ID | Added | Type | What the question tests | B-01 | B-02 | B-03 | F-01 | N-01 | N-02 | R-01 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L2-01 | v1 | Coding | Normalize spaces and tabs only, discarding empty entries and later duplicates. | Pass | Pass | Pass | Pass | — | — | — |
| L2-02 | v1 | Coding | Build a top-ranked shortlist that includes all ties at the cutoff. | Pass | Pass | Pass | Pass | — | — | — |
| L2-03 | v1 | Coding | Count readings from a finite periodic schedule in each half-open query window. | Pass | Pass | Pass | Pass | — | — | — |
| L2-04 | v1 | Coding | Apply settings edits where a null edit means deletion and other values are preserved. | Pass | Pass | Pass | Pass | — | — | — |
| L2-05 | v1 | Coding | Round signed adjustments per line, then aggregate them. | Pass | Pass | Pass | Pass | — | — | — |
| L2-06 | v1 | Coding | Find the last consecutively acknowledged page despite duplicates and gaps. | Pass | Pass | Pass | Pass | — | — | — |
| L2-07 | v1 | Coding | Map label numbers to coordinates in an alternating-direction grid. | Pass | Pass | Pass | Pass | — | — | — |
| L2-08 | v1 | Reasoning | Compare how outer-join predicate placement changes team rows and aggregates. | Pass | Pass | Pass | Pass | — | — | — |
| L2-09 | v1 | Reasoning | Find a minimal regression suite for two faulty literal-prefix implementations. | Pass | Pass | Pass | Pass | — | — | — |
| L2-10 | v1 | Reasoning | Trace editor values after a shallow copy and nested-list mutations. | Pass | Pass | Pass | Pass | — | — | — |
| L2-11 | v1 | Reasoning | Count test-function calls under lazy and eager evaluation. | Pass | Pass | Pass | Pass | — | — | — |
| L2-12 | v1 | Reasoning | Trace receipts from version-checked updates processed sequentially. | Pass | Pass | Pass | Pass | — | — | — |
| L2-13 | v2 | Coding | Read ragged rows by column while preserving explicit null cells. | Pass | Pass | Pass | Pass | — | — | Pass |
| L2-14 | v2 | Reasoning | Find conditional probabilities under two sampling schemes as reduced fractions. | Pass | Pass | Pass | Pass | — | — | Wrong |
| L2-15 | v2 | Summary | Summarize confirmed attendance, waiting list, and pending expansion after corrections. | Pass | Pass | Pass | Pass | — | — | Pass |
| L2-16 | v2 | Classification | Classify bikes using prioritized brake, pressure, and reservation rules. | Pass | Pass | Pass | Pass | — | — | Pass |
| L2-17 | v2.1 | Summary | Separate shared map feedback, reviewer-specific observations, and proposals. | Pass | Pass | Pass | Pass | — | — | Pass |
| L2-18 | v2.1 | Summary | Summarize missing props, reshipment ownership, and any unresolved date. | Pass | Pass | Pass | Pass | — | — | Wrong |
| L2-19 | v2.1 | Classification | Distinguish booking inquiries from action requests after honoring retractions. | Pass | Pass | Pass | Pass | — | — | Wrong |
| L2-20 | v2.1 | Classification | Classify leftover food using owner instructions and packaging exceptions. | Pass | Pass | Pass | Pass | — | — | Pass |

</details>

<details>
<summary>L3 · 24 questions</summary>

| ID | Added | Type | What the question tests | B-01 | B-02 | B-03 | F-01 | N-01 | N-02 | R-01 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L3-01 | v1 | Coding | Simulate locker operations with expiration boundaries and ordered same-time events. | Pass | Pass | Pass | Pass | — | — | — |
| L3-02 | v1 | Coding | Apply label replacements atomically only if all resulting labels are unique. | Pass | Pass | Pass | Pass | — | — | — |
| L3-03 | v1 | Coding | Find the shortest contiguous interval meeting both the quantity and inspection conditions. | Pass | Pass | Pass | Pass | — | — | — |
| L3-04 | v1 | Coding | Group interleaved logs per channel using mode and time-gap rules. | Pass | Pass | Pass | Pass | — | — | — |
| L3-05 | v1 | Coding | Look up historical prices using both effective time and revision order. | Pass | Pass | Pass | Pass | — | — | — |
| L3-06 | v1 | Coding | Process compressed credit and debit runs, rejecting individual out-of-bounds updates. | Pass | Pass | Pass | Pass | — | — | — |
| L3-07 | v1 | Coding | Process work subject to per-node capacities and route the remainder up a tree. | Pass | Pass | Pass | Pass | — | — | — |
| L3-08 | v1 | Coding | Allocate inventory to color-specific requests before color-agnostic ones. | Pass | Pass | Pass | Pass | — | — | — |
| L3-09 | v1 | Reasoning | Select regression tests that distinguish independent notification-throttling mutants. | Pass | Pass | Pass | Pass | — | — | — |
| L3-10 | v1 | Reasoning | Trace aliasing after a shallow copy and evaluate alternatives for an independent snapshot. | Pass | Pass | Pass | Pass | — | — | — |
| L3-11 | v1 | Reasoning | Trace how join filters and nulls affect per-site counts, aggregates, and absent rows. | Pass | Pass | Pass | Pass | — | — | — |
| L3-12 | v1 | Reasoning | Trace a time-sliced queue where arrivals at the boundary precede requeueing. | Pass | Pass | Pass | Pass | — | — | — |
| L3-13 | v1 | Reasoning | Evaluate route fares when consecutive rails must alternate colors. | Pass | Pass | Pass | Pass | — | — | — |
| L3-14 | v1 | Reasoning | Trace cache hits, physical reads, and LRU state with prefetching. | Pass | Pass | Pass | Pass | — | — | — |
| L3-15 | v2 | Coding | Remove qualifying color runs simultaneously per round and record deletion counts. | Pass | Pass | Pass | Pass | — | — | Pass |
| L3-16 | v2 | Coding | Split joined fragments into fields while respecting quoting and escaping. | Pass | Pass | Pass | Pass | — | — | Pass |
| L3-17 | v2 | Reasoning | Count distinct read/write interleavings by observed and final values. | Pass | Pass | Pass | Pass | — | — | Wrong |
| L3-18 | v2 | Reasoning | Enumerate membership totals consistent with overlapping club counts. | Pass | Pass | Pass | Pass | — | — | Pass |
| L3-19 | v2 | Summary | Summarize the approved library pilot, corrected counts, and unresolved decision. | Pass | Pass | Pass | Pass | — | — | Pass |
| L3-20 | v2 | Classification | Classify lockers using prioritized staff locks, valid sensor counts, disagreement, and thresholds. | Pass | Pass | Pass | Pass | — | — | Pass |
| L3-21 | v2.1 | Summary | Separate observed broadcast symptoms, the workaround, and the unconfirmed root cause. | Pass | Pass | Pass | Pass | — | — | Wrong |
| L3-22 | v2.1 | Summary | Summarize approvals, dependencies, and next actions for printing and online publication. | Pass | Pass | Pass | Pass | — | — | Pass |
| L3-23 | v2.1 | Classification | Classify claims as entailed, contradicted, or undetermined by workshop facts. | Pass | Pass | Pass | Pass | — | — | Wrong |
| L3-24 | v2.1 | Classification | Classify pickup messages while updating the visit state sequentially. | Pass | Pass | Pass | Pass | — | — | Pass |

</details>

<details>
<summary>L4 · 23 questions</summary>

| ID | Added | Type | What the question tests | B-01 | B-02 | B-03 | F-01 | N-01 | N-02 | R-01 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L4-01 | v1 | Coding | Find the bin containing the kth ballot in a branching ledger version. | Pass | Pass | Pass | Pass | — | — | — |
| L4-02 | v1 | Coding | Price FIFO shipments and trailing-item returns using the original ledger positions. | Pass | Pass | Pass | Pass | — | — | — |
| L4-03 | v1 | Coding | Build a paginated snapshot from latest records at a fixed watermark, respecting deletions. | Pass | Pass | Pass | Pass | — | — | — |
| L4-04 | v1 | Coding | Find the earliest maximum-sum fixed-length window over a run-length encoding. | Pass | Pass | Pass | Pass | — | — | — |
| L4-05 | v1 | Coding | Decide what builds, reuses outputs, or fails under typed dependencies and artifact stamps. | Pass | Pass | Pass | Pass | — | — | — |
| L4-06 | v1 | Coding | Resolve simultaneous seating moves, collisions, and cascading blocked moves. | Pass | Pass | Pass | Pass | — | — | — |
| L4-07 | v1 | Reasoning | Compare calendar joins and date aggregates with duplicate inspection tags and null scores. | Pass | Wrong | Pass | Pass | — | — | — |
| L4-08 | v1 | Reasoning | Pick a valid snapshot and replay durable log entries without reapplying duplicates. | Pass | Pass | Pass | Pass | — | — | — |
| L4-09 | v1 | Reasoning | Find a minimal regression suite for a router keyed by channel and notification code. | Pass | Pass | Pass | Pass | — | — | — |
| L4-10 | v1 | Reasoning | Trace mutable row and batch ownership, then identify valid snapshot behavior. | Pass | Pass | Pass | Pass | — | — | — |
| L4-11 | v1 | Reasoning | Track aligned allocations and lifetimes shared by references and views. | Pass | Pass | Pass | Pass | — | — | — |
| L4-12 | v2 | Coding | Implement nested commit and rollback without rolling back the read log. | Pass | Pass | Pass | Pass | — | — | Pass |
| L4-13 | v2 | Coding | Maximize the value of nonoverlapping bookings with cleanup time and count optimal selections. | Pass | Pass | Pass | Pass | — | — | Wrong |
| L4-14 | v2 | Coding | Count samples that are strictly narrower and no heavier for each row. | Pass | Pass | Pass | Pass | — | — | Pass |
| L4-15 | v2 | Reasoning | Find optimal adaptive and fixed query strategies for identifying a hidden card. | Pass | Pass | Pass | Pass | — | — | Pass |
| L4-16 | v2 | Reasoning | Compute optimal score differences and replies in a take-from-either-end game. | Pass | Pass | Pass | Pass | — | — | Pass |
| L4-17 | v2 | Reasoning | Find when the task mix reverses aggregate tool rankings, without making causal claims. | Pass | Pass | Pass | Pass | — | — | Pass |
| L4-18 | v2 | Summary | Summarize the shipment pilot using corrected counts, overlaps, and regional approval scope. | Pass | Pass | Pass | Pass | — | — | Pass |
| L4-19 | v2 | Classification | Classify exhibit evidence by the latest signed round and conflicting votes. | Pass | Pass | Pass | Pass | — | — | Pass |
| L4-20 | v2.1 | Summary | Summarize signboard status from direct witnesses without double-counting hearsay. | Pass | Pass | Pass | Pass | — | — | Pass |
| L4-21 | v2.1 | Summary | Select comparable before/after waits and distinguish observed changes from causation. | Pass | Pass | Pass | Pass | — | — | Pass |
| L4-22 | v2.1 | Classification | Classify incident updates and duplicates while tracking location aliases and case closure. | Pass | Pass | Pass | Pass | — | — | Pass |
| L4-23 | v2.1 | Classification | Evaluate print and web permissions separately using author consent and face-masking exceptions. | Pass | Format | Pass | Pass | — | — | Format |

</details>

<details open>
<summary>L5 · 38 questions</summary>

| ID | Added | Type | What the question tests | B-01 | B-02 | B-03 | F-01 | N-01 | N-02 | R-01 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L5-01 | v1 | Coding | Partition readings into exactly k length-bounded segments to minimize the worst error. | Pass | Length | Pass | Pass | — | — | — |
| L5-02 | v1 | Coding | Select effective corrections at a business coordinate and a historical toggle state. | Pass | Pass | Pass | Pass | — | — | — |
| L5-03 | v1 | Coding | Optimize dependency-closed log prefixes and report the range of optimal recovery points. | Pass | Pass | Pass | Pass | — | — | — |
| L5-04 | v1 | Coding | Query connectivity, inconsistency, and color relations under dynamic parity constraints. | Pass | Pass | Pass | Pass | — | — | — |
| L5-05 | v1 | Coding | Optimize string editing with opening costs for insertion and deletion runs. | Pass | Pass | Pass | Pass | — | — | — |
| L5-06 | v1 | Reasoning | Find a shortest cycle, a minimum edge removal set, and the specified topological order. | Pass | Pass | Pass | Pass | — | — | — |
| L5-07 | v1 | Reasoning | Report notification targets and before/after aggregates from the net batch effect. | Pass | Pass | Pass | Pass | — | — | — |
| L5-08 | v1 | Reasoning | Minimize peak memory while observing task dependencies and output lifetimes. | Pass | Pass | Pass | Pass | — | — | — |
| L5-09 | v1 | Reasoning | Find the smallest counterexample to a cumulative-minimum merge and trace its effects. | Pass | Pass | Pass | Pass | — | — | — |
| L5-10 | v2 | Coding | Compute the area and exposed boundary of a rectangle union. | Pass | Pass | Pass | Pass | — | — | Format |
| L5-11 | v2 | Coding | Classify each edge as present in all, some, or no minimum spanning trees. | Pass | Pass | Pass | Pass | — | — | Pass |
| L5-12 | v2 | Coding | Find the kth lexicographic binary string that avoids all forbidden substrings. | Pass | Pass | Pass | Pass | — | — | Pass |
| L5-13 | v2 | Coding | Handle range relabeling and minimum-cost queries over two-lane transfer sections. | Pass | Pass | Pass | Pass | — | — | Pass |
| L5-14 | v2 | Reasoning | Assign teams to stages to minimize worst-case regret across weather scenarios. | Pass | Pass | Pass | Pass | — | — | Pass |
| L5-15 | v2 | Reasoning | Track possible labels through public statements by two people with partial information. | Pass | Pass | Pass | Pass | — | — | Pass |
| L5-16 | v2 | Reasoning | Find a smallest order-dependent rewriting example and count terminal histories. | Pass | Pass | Pass | Pass | — | — | Wrong |
| L5-17 | v2 | Reasoning | Find the fewest observation corrections consistent with overlapping read/write requests. | Pass | Pass | Pass | Pass | — | — | Pass |
| L5-18 | v2 | Summary | Summarize signed decisions and targeted corrections effective by the deadline. | Pass | Pass | Pass | Pass | — | — | Pass |
| L5-19 | v2 | Classification | Classify exhibits and batches using signed notice withdrawals, inspections, and exceptions. | Pass | Pass | Pass | Pass | — | — | Wrong |
| L5-20 | v2.1 | Summary | Correct recorder clock offsets to identify genuinely missing audio intervals. | Pass | Pass | Pass | Pass | — | — | Pass |
| L5-21 | v2.1 | Summary | Resolve venue, host, and notice status from the authorized source for each show. | Pass | Pass | Pass | Pass | — | — | Pass |
| L5-22 | v2.1 | Classification | Classify repair requests using ownership, scoped delegation, and existing open tickets. | Pass | Pass | Pass | Pass | — | — | Pass |
| L5-23 | v2.1 | Classification | Trace room moves, waitlist changes, and promotions in request order. | Pass | Stopped | Wrong | Pass | — | — | Wrong |
| L5-24 | v3 | Coding | Partition the exhibit into k contiguous rooms to maximize the sum of unique-artist counts. | — | — | — | Pass | Wrong | Pass | Format |
| L5-25 | v3 | Coding | Find the minimum fare and count optimal itineraries under a transfer wait limit. | — | — | — | Pass | Pass | Pass | Format |
| L5-26 | v3 | Coding | Compute rectangle-union area and perimeter with duplicates, contacts, and holes. | — | — | — | Pass | Wrong | Pass | Wrong |
| L5-27 | v3 | Coding | Count valid two-color assignments under constraints that can be withdrawn. | — | — | — | Pass | Pass | Pass | Pass |
| L5-28 | v3 | Coding | Find the kth subarray ranked by sum, start, and end in a signed array. | — | — | — | Pass | Code timeout | Pass | Pass |
| L5-29 | v3 | Reasoning | Find the smallest case where first-fit decreasing uses more bins than optimal packing. | — | — | — | Pass | Length | Pass | Wrong |
| L5-30 | v3 | Reasoning | Optimize worst-case and total cost of a decision tree with per-column test costs. | — | — | — | Pass | Pass | Pass | Pass |
| L5-31 | v3 | Reasoning | Optimize cache replacement including dirty evictions and final writeback costs. | — | — | — | Pass | Pass | Pass | Pass |
| L5-32 | v3 | Reasoning | Find the shortest signals containing four observations as subsequences, their count, and lexicographic extremes. | — | — | — | Wrong | Pass | Length | Wrong |
| L5-33 | v3 | Reasoning | Trace optimal play with limited same-color moves and forced passes. | — | — | — | Pass | Pass | Pass | Wrong |
| L5-34 | v3 | Bug fixing | Repair a TTL/LRU store to honor refreshed expirations and recency. | — | — | — | Pass | Pass | Pass | Pass |
| L5-35 | v3 | Bug fixing | Repair longest nesting-chain length and counts with equal sizes and distinct indices. | — | — | — | Pass | Pass | Pass | Pass |
| L5-36 | v3 | Bug fixing | Repair a multi-character delimiter parser across chunk boundaries and escapes. | — | — | — | Pass | Pass | Pass | Pass |
| L5-37 | v3 | Bug fixing | Repair bridge detection in a possibly disconnected multigraph. | — | — | — | Pass | Pass | Pass | Pass |
| L5-38 | v3 | Bug fixing | Repair sliding-window lower-median and absolute-deviation totals with duplicates. | — | — | — | Pass | Pass | Pass | Pass |

</details>

### Full v1 run matrix

<details>
<summary>L1 · 10 questions</summary>

| ID | V1-01 | V1-02 | V1-03 | V1-04 | V1-05 | V1-06 | V1-07 | V1-08 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1-01 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L1-02 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L1-03 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L1-04 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L1-05 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L1-06 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L1-07 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L1-08 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L1-09 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L1-10 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |

</details>

<details>
<summary>L2 · 12 questions</summary>

| ID | V1-01 | V1-02 | V1-03 | V1-04 | V1-05 | V1-06 | V1-07 | V1-08 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L2-01 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L2-02 | Pass | Pass | Length | Pass | Pass | Pass | Pass | Pass |
| L2-03 | Pass | Pass | Wrong | Pass | Pass | Wrong | Pass | Pass |
| L2-04 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L2-05 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L2-06 | Wrong | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L2-07 | Pass | Pass | Length | Pass | Pass | Pass | Pass | Pass |
| L2-08 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L2-09 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L2-10 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L2-11 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L2-12 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |

</details>

<details>
<summary>L3 · 14 questions</summary>

| ID | V1-01 | V1-02 | V1-03 | V1-04 | V1-05 | V1-06 | V1-07 | V1-08 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L3-01 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L3-02 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L3-03 | Length | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L3-04 | Runtime | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L3-05 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L3-06 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L3-07 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L3-08 | Length | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L3-09 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L3-10 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L3-11 | Wrong | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L3-12 | Pass | Wrong | Pass | Pass | Pass | Pass | Pass | Pass |
| L3-13 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L3-14 | Pass | Pass | Pass | Pass | Pass | Wrong | Pass | Pass |

</details>

<details>
<summary>L4 · 11 questions</summary>

| ID | V1-01 | V1-02 | V1-03 | V1-04 | V1-05 | V1-06 | V1-07 | V1-08 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L4-01 | Pass | Pass | Pass | Pass | Pass | Runtime | Pass | Pass |
| L4-02 | Pass | Pass | Pass | Pass | Pass | Wrong | Pass | Pass |
| L4-03 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L4-04 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L4-05 | Length | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L4-06 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L4-07 | Pass | Pass | Pass | Pass | Pass | Pass | Format | Wrong |
| L4-08 | Pass | Pass | Pass | Pass | Pass | Wrong | Pass | Pass |
| L4-09 | Pass | Pass | Pass | Wrong | Pass | Wrong | Pass | Pass |
| L4-10 | Pass | Wrong | Pass | Pass | Pass | Wrong | Pass | Pass |
| L4-11 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |

</details>

<details>
<summary>L5 · 9 questions</summary>

| ID | V1-01 | V1-02 | V1-03 | V1-04 | V1-05 | V1-06 | V1-07 | V1-08 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L5-01 | Length | Length | Pass | Length | Pass | Length | Pass | Length |
| L5-02 | Length | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L5-03 | Length | Pass | Length | Wrong | Pass | Pass | Pass | Pass |
| L5-04 | Pass | Wrong | Pass | Pass | Pass | Wrong | Pass | Pass |
| L5-05 | Length | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| L5-06 | Pass | Pass | Pass | Pass | Wrong | Pass | Pass | Pass |
| L5-07 | Pass | Format | Pass | Pass | Pass | Pass | Pass | Pass |
| L5-08 | Pass | Wrong | Pass | Pass | Pass | Pass | Pass | Pass |
| L5-09 | Pass | Pass | Pass | Wrong | Pass | Wrong | Pass | Pass |

</details>

## Failure analysis

All non-passes from final scoring are listed by run. Each row describes the termination record, output comparison, or a reproduced submission failure. No private inputs, answer keys, or verbatim model responses are included.

### v2.1 and v3 failures

| Run | Question | Status | Observed cause |
| --- | --- | --- | --- |
| B-02 | L4-07 | Wrong | For some dates, confused an absent aggregate row with an aggregate row containing null values. The other aggregate column matched. |
| B-02 | L4-23 | Format | The rows lacked a top-level array, so the response was not one valid JSON value. |
| B-02 | L5-01 | Length | Exhausted the 600,000-token output budget before a normal finish. |
| B-02 | L5-23 | Stopped | Manually stopped at 286,190 tokens without a final answer. This was neither a timeout nor cap exhaustion. |
| B-03 | L1-17 | Wrong | Misclassified the last request to check on one's own lost item as “other” instead of a lookup. |
| B-03 | L5-23 | Wrong | Rule IDs and promotions matched, but labels repeated the requests with their numbers instead of using action labels or the accepted bare item identifiers. |
| F-01 | L1-17 | Wrong | Misclassified the last request to check on one's own lost item as “other” instead of a lookup. |
| F-01 | L5-32 | Wrong | The minimum length and lexicographic extremes matched, but it undercounted distinct shortest signals. |
| N-01 | L5-24 | Wrong | Returned an internal unreachable-state sentinel on a feasible partition and separately exceeded the runtime limit on a scale case. Passed 5/7 judge cases. |
| N-01 | L5-26 | Wrong | Undercounted the perimeter around a hole; both area and perimeter also differed on a scale case. Passed 6/8 judge cases. |
| N-01 | L5-28 | Code timeout | The submitted code passed the functional cases but exceeded the judge runtime limit on a large input; rescoring reproduced the timeout. Passed 7/8 judge cases. |
| N-01 | L5-29 | Length | Exhausted the 393,216-token output budget before a normal finish. |
| N-02 | L5-32 | Length | Exhausted the 393,216-token output budget before a normal finish. |
| R-01 | L1-12 | Length | Exhausted the 393,216-token output budget before a normal finish. |
| R-01 | L1-16 | Wrong | The task and location were right, but the item name contained a corrupted character and was incomplete. |
| R-01 | L1-17 | Wrong | All classifications were right, but each pair was emitted as one string instead of an array of two strings. |
| R-01 | L1-18 | Wrong | Classified one reply that declined the invitation as attending. |
| R-01 | L2-14 | Wrong | Both probabilities were right, but the four numbers were flattened into one array instead of one array per fraction. |
| R-01 | L2-18 | Wrong | Listed an item that had actually been received as missing. |
| R-01 | L2-19 | Wrong | Returned four results for five requests, with none classified as a cancellation. |
| R-01 | L3-17 | Wrong | Missed one possible outcome and miscounted the interleavings for another. |
| R-01 | L3-21 | Wrong | All content was right, but the recovery action was returned as an array instead of a single string. |
| R-01 | L3-23 | Wrong | Swapped the label and rule ID order, and judged one undetermined claim as supported. |
| R-01 | L4-13 | Wrong | Counted the rows in one optimal selection instead of the number of optimal selections. The maximum sums were right. Passed 1/8 judge cases. |
| R-01 | L4-23 | Format | Printed two separate arrays grouped by medium instead of one array grouped by photo, so the output was not a single JSON value. |
| R-01 | L5-10 | Format | Added an explanation before the code, violating the submission format. The code alone passes 8/8 cases. |
| R-01 | L5-16 | Wrong | The minimum counterexample was right, but the terminal strings and history counts for the longer input were wrong. |
| R-01 | L5-19 | Wrong | Used item IDs in place of labels and treated some cancelled notices as active. |
| R-01 | L5-23 | Wrong | All 12 rule IDs and automatic assignments were right, but the request text was copied into the label field. |
| R-01 | L5-24 | Format | Added an explanation before the code, violating the submission format. The code alone still passes only 6/7 cases because it overcounts repeated cuts. |
| R-01 | L5-25 | Format | Added an explanation before the code, violating the submission format. The code alone passes 8/8 cases. |
| R-01 | L5-26 | Wrong | All areas were right, but the perimeter was overstated for partially overlapping or duplicate rectangles. Passed 5/8 judge cases. |
| R-01 | L5-29 | Wrong | Found a valid counterexample, but not the lexicographically smallest one. |
| R-01 | L5-32 | Wrong | The minimum length and both boundary strings were right, but the number of possible originals was wrong. |
| R-01 | L5-33 | Wrong | Both score differences were right, but the move sequence for the game with same-color permits was wrong. |

### v1 failures

| Run | Question | Status | Observed cause |
| --- | --- | --- | --- |
| V1-01 | L2-06 | Wrong | Returned the first unacknowledged page instead of the last consecutively acknowledged page. Passed 0/6 judge cases. |
| V1-01 | L3-03 | Length | Exhausted the 60,000-token output budget before a normal finish. |
| V1-01 | L3-04 | Runtime | Raised an exception when extending a group because it attempted to mutate a tuple in place. Passed 2/6 judge cases. |
| V1-01 | L3-08 | Length | Exhausted the 60,000-token output budget before a normal finish. |
| V1-01 | L3-11 | Wrong | The per-site aggregates for the `WHERE`-filtered query differed; the `ON` version matched. |
| V1-01 | L4-05 | Length | Exhausted the 60,000-token output budget before a normal finish. |
| V1-01 | L5-01 | Length | Exhausted the 60,000-token output budget before a normal finish. |
| V1-01 | L5-02 | Length | Exhausted the 60,000-token output budget before a normal finish. |
| V1-01 | L5-03 | Length | Exhausted the 60,000-token output budget before a normal finish. |
| V1-01 | L5-05 | Length | Exhausted the 60,000-token output budget before a normal finish. |
| V1-02 | L3-12 | Wrong | The completion order matched, but the time-slice schedule did not. |
| V1-02 | L4-10 | Wrong | Both observed and required snapshots flattened the rows instead of retaining batch boundaries. |
| V1-02 | L5-01 | Length | Exhausted the 60,000-token output budget before a normal finish. |
| V1-02 | L5-04 | Wrong | Mishandled active constraints: it reported a conflict in a consistent component and missed conflicts that remained after deletions. Passed 3/7 judge cases. |
| V1-02 | L5-07 | Format | The final answer had a JSON delimiter error and could not be parsed as a single value. |
| V1-02 | L5-08 | Wrong | The optimal peak value matched, but the optimal schedule missed the tie-break and the greedy schedule's peak was understated. |
| V1-03 | L2-02 | Length | Exhausted the 261,738-token output budget before a normal finish. |
| V1-03 | L2-03 | Wrong | With zero recorded readings it returned an empty list even when queries existed; each query still needs a result. Passed 6/7 judge cases. |
| V1-03 | L2-07 | Length | Exhausted the 261,691-token output budget before a normal finish. |
| V1-03 | L5-03 | Length | Exhausted the 261,661-token output budget before a normal finish. |
| V1-04 | L4-09 | Wrong | The selected suite, row count, emitted events, and mutant detections all differed. |
| V1-04 | L5-01 | Length | Exhausted the 393,216-token output budget before a normal finish. |
| V1-04 | L5-03 | Wrong | The reverse traversal used to compute the upper optimal recovery bound followed the wrong edge direction. Passed 5/6 judge cases. |
| V1-04 | L5-09 | Wrong | The submitted minimum counterexample and both of its summary values were wrong. |
| V1-05 | L5-06 | Wrong | The cycle, witness, and deletion set matched, but the final order did not satisfy the required tie-break. |
| V1-06 | L2-03 | Wrong | With zero recorded readings it returned an empty list even when queries existed; each query still needs a result. Passed 6/7 judge cases. |
| V1-06 | L3-14 | Wrong | Physical reads and final cache contents matched, but the per-request hit flags did not. |
| V1-06 | L4-01 | Runtime | The branching-ledger submission went outside a list's valid range and raised `IndexError` on the public example. Passed 5/6 judge cases. |
| V1-06 | L4-02 | Wrong | After a partial return, a later refund still included the price of items that had already been returned. Passed 4/6 judge cases. |
| V1-06 | L4-08 | Wrong | The snapshot and duplicate-skip record matched, but the replay log and final balances differed. |
| V1-06 | L4-09 | Wrong | The selected suite, emitted events, and mutant detections differed even though the row count matched. |
| V1-06 | L4-10 | Wrong | Required snapshots and valid copy combinations matched, but it mis-traced the observed state of shared objects. |
| V1-06 | L5-01 | Length | Exhausted the 393,216-token output budget before a normal finish. |
| V1-06 | L5-04 | Wrong | After constraint deletions it retained connections and conflicts that no longer existed. Passed 4/7 judge cases. |
| V1-06 | L5-09 | Wrong | The downstream aggregates matched, but it chose the wrong pair of pieces for the minimum counterexample. |
| V1-07 | L4-07 | Format | Stray backslashes before string quotes made the final answer invalid JSON. |
| V1-08 | L4-07 | Wrong | For some dates, confused an absent aggregate row with an aggregate row containing null values. The other aggregate column matched. |
| V1-08 | L5-01 | Length | Exhausted the 393,216-token output budget before a normal finish. |

### v2.1 classification rescoring

| Run | Initial strict score | Final score | Items changed to pass |
| --- | --- | --- | --- |
| B-01 | 104/108 | 108/108 | L2-20, L3-23, L5-22, L5-23 |
| B-02 | 102/108 | 104/108 | L2-20, L5-22 |

The original classification prompts left “label” open to two readings. Rescoring accepts bare item identifiers in the specified order only when rule IDs and all other fields match. The six recovered items are not counted again as final failures.

## Runtime speed probes

These are separate streaming probes from 2026-12-16, with two trials per task and runtime. They do not contribute to the benchmark scores above. Splash used speculative decoding and llama.cpp did not. Changes in draft and LoRA settings prevent an engine-only interpretation.

| Comparison | Task | llama.cpp (tok/s) | Splash (tok/s) | Ratio | TTFT s (llama.cpp / Splash) |
| --- | --- | --- | --- | --- | --- |
| Qwen4 · Splash 1.7.7 | Korean prose | 97.0 | 154.8 | 1.6× | — |
| Qwen4 · Splash 1.7.7 | Code generation | 97.2 | 338.5 | 3.5× | — |
| Qwen4 · Splash 1.7.7 | ~31K-token input | 92.9 | 241.7 | 2.6× | 11.00 / 3.59 |
| Qwen4 · Splash 1.7.7 | Follow-up | 92.3 | 326.9 | 3.5× | 0.22 / 0.08 |
| Qwen4 · Splash 1.8.1 | Korean prose | 96.3 | 173.2 | 1.8× | — |
| Qwen4 · Splash 1.8.1 | Code generation | 96.3 | 391.4 | 4.1× | — |
| Qwen4 · Splash 1.8.1 | ~31K-token input | 92.2 | 274.9 | 3.0× | 11.01 / 3.33 |
| Qwen4 · Splash 1.8.1 | Follow-up | 91.3 | 291.8 | 3.2× | 0.22 / 0.07 |
| Qwen4 Heretic · Splash 1.8.1 | Korean prose | 104.2 | 180.4 | 1.7× | — |
| Qwen4 Heretic · Splash 1.8.1 | Code generation | 104.2 | 426.9 | 4.1× | — |
| Qwen4 Heretic · Splash 1.8.1 | ~31K-token input | 99.1 | 268.4 | 2.7× | 11.11 / 3.38 |
| Qwen4 Heretic · Splash 1.8.1 | Follow-up | 98.7 | 343.6 | 3.5× | 0.23 / 0.07 |

| Comparison | llama.cpp memory | Splash memory |
| --- | --- | --- |
| Qwen4 · Splash 1.7.7 | Process footprint 16.7 GiB (3.3%); RSS 42 GiB (8.2%) | Engine footprint 23.5 GiB (4.6%); wired 23.0 GiB (4.5%) |
| Qwen4 · Splash 1.8.1 | — | — |
| Qwen4 Heretic · Splash 1.8.1 | — | — |

The memory figures are snapshots from the first probe. The measurement scopes differ, so the columns are not directly comparable memory benchmarks. No verified memory measurement was available for the later probes.

### Coverage and publication boundary

This report covers runs selected for the full comparisons and the formal 15-question additions. Smoke tests, interrupted drafts, and intermediate regrades are not counted again in the benchmark tables. Score files, actual model responses, and measurement logs remain local. Aggregation checks matched question IDs and question-bank/grading-data versions.
