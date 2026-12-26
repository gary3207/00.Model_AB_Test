[한국어](failures.md) · English

# Why answers failed

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · [Overall rankings (cloud included)](overall.en.md) · [Difficulty, speed and memory](performance.en.md) · [Results by question](questions.en.md) · **Why answers failed** · [Benchmark and method](method.en.md)

Causes were confirmed by comparing answers with the key or rerunning the submitted code. Details that would reveal an answer are omitted.

- **Wrong answer:** a value or judgment was wrong, or the submitted code failed a test. Answers wrong in both content and format count here.
- **Format error:** the content matches the key, but JSON syntax, array structure, label wording, or extra explanation broke the required format. It still counts as a failure.
- **No answer:** the output cap ran out or the run was stopped manually.

| Rank | Configuration | Engine | Passed | Wrong answer | Format error | No answer | Total failed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 🥇 | Claude Opus 5.6 (high) | Anthropic Cloud | 123/123 | 0 | 0 | 0 | **0** |
| 🥈 | GPT‑6.2 Sol (high) | OpenAI Cloud | 123/123 | 0 | 0 | 0 | **0** |
| 🥉 | Claude Sonnet 5.6 (xhigh) | Anthropic Cloud | 123/123 | 0 | 0 | 0 | **0** |
| 4 | GPT‑6.3 Astra (high) | OpenAI Cloud | 123/123 | 0 | 0 | 0 | **0** |
| 5 | Claude Opus 5.6 (medium) | Anthropic Cloud | 122/123 | 1 | 0 | 0 | **1** |
| 6 | GPT‑6.3 Astra (medium) | OpenAI Cloud | 121/123 | 2 | 0 | 0 | **2** |
| 7 | GPT‑6.1 Terra (xhigh) | OpenAI Cloud | 121/123 | 2 | 0 | 0 | **2** |
| 8 | Muse Glimmer 1.5 | llama.cpp | 121/123 | 2 | 0 | 0 | **2** |
| 9 | GPT‑6.2 Sol (medium) | OpenAI Cloud | 120/123 | 2 | 1 | 0 | **3** |
| 10 | Mistral 5 Nano | llama.cpp | 120/123 | 1 | 1 | 1 | **3** |
| 11 | Claude Haiku 5.5 (high) | Anthropic Cloud | 119/123 | 1 | 2 | 1 | **4** |
| 12 | Claude Haiku 5.5 (xhigh) | Anthropic Cloud | 119/123 | 2 | 1 | 1 | **4** |
| 13 | Muse Glimmer 1.5<br>+ DFlash (muse‑inference) | muse‑inference | 119/123 | 4 | 0 | 0 | **4** |
| 14 | Muse Glimmer 1.5<br>+ DFlash | llama.cpp | 119/123 | 3 | 0 | 1 | **4** |
| 15 | Claude Sonnet 5.6 (high) | Anthropic Cloud | 118/123 | 2 | 3 | 0 | **5** |
| 16 | Claude Haiku 5.5 (medium) | Anthropic Cloud | 118/123 | 2 | 3 | 0 | **5** |
| 17 | DeepSeek V4.1 Flash 12.14 | llama.cpp | 118/123 | 2 | 1 | 2 | **5** |
| 18 | Claude Sonnet 5.6 (medium) | Anthropic Cloud | 115/123 | 2 | 6 | 0 | **8** |
| 19 | GPT‑6.1 Terra (medium) | OpenAI Cloud | 115/123 | 7 | 1 | 0 | **8** |
| 20 | Mistral 5 Flash | llama.cpp | 114/123 | 0 | 9 | 0 | **9** |
| 21 | GPT‑6.1 Terra (high) | OpenAI Cloud | 114/123 | 7 | 2 | 0 | **9** |
| 22 | Qwen3.8 Flash Next | llama.cpp | 113/123 | 2 | 1 | 7 | **10** |
| 23 | GPT‑6 Luna (xhigh) | OpenAI Cloud | 107/123 | 12 | 4 | 0 | **16** |
| 24 | Qwen4 35B A3B<br>+ LoRA | llama.cpp | 103/123 | 11 | 6 | 3 | **20** |
| 25 | GPT‑6 Luna (high) | OpenAI Cloud | 103/123 | 17 | 3 | 0 | **20** |
| 26 | GPT‑6 Luna (medium) | OpenAI Cloud | 99/123 | 21 | 3 | 0 | **24** |
| 27 | Qwen4 35B A3B<br>+ LoRA<br>+ DFlash | Splash 1.8.1 | 91/123 | 24 | 6 | 2 | **32** |

<details>
<summary><b>Claude Opus 5.6 (medium)</b> · Anthropic Cloud · 1 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L3-12 | Reasoning | Wrong answer | It queued the job that had just run ahead of one arriving at the same moment, so the later slices and completion order were wrong. |

</details>

<details>
<summary><b>GPT-6.3 Astra (medium)</b> · OpenAI Cloud · 2 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L5-16 | Reasoning | Wrong answer | The minimal counterexample and terminal strings were right, but both history counts were too low. |
| L5-32 | Reasoning | Wrong answer | The minimum length and lexicographic extremes were right, but the number of distinct shortest signals was incorrectly counted as six. |

</details>

<details>
<summary><b>GPT-6.1 Terra (xhigh)</b> · OpenAI Cloud · 2 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-17 | Classification | Wrong answer | The last message, asking whether someone had turned in their own lost item, was classified as other instead of a lookup. |
| L5-19 | Classification | Wrong answer | One item with an approved exception was judged quarantined instead of excepted. |

</details>

<details>
<summary><b>Muse Glimmer 1.5</b> · llama.cpp · 2 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-17 | Classification | Wrong answer | Misclassified the last request to check on one's own lost item as “other” instead of a lookup. |
| L5-32 | Reasoning | Wrong answer | The minimum length and lexicographic extremes matched, but it undercounted distinct shortest signals. |

</details>

<details>
<summary><b>GPT-6.2 Sol (medium)</b> · OpenAI Cloud · 3 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L3-23 | Classification | Format error | All judgments were right, but the label and rule ID were written in swapped order. |
| L5-31 | Reasoning | Wrong answer | The minimum cost and first string were right, but the number of optimal eviction strings was undercounted. |
| L5-33 | Reasoning | Wrong answer | Both score differences were right, but the move string with passes was not the lexicographically smallest. |

</details>

<details>
<summary><b>Mistral 5 Nano</b> · llama.cpp · 3 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-17 | Classification | Wrong answer | Misclassified the last request to check on one's own lost item as “other” instead of a lookup. |
| L5-23 | Classification | Format error | Rule IDs and promotions matched, but labels repeated the requests with their numbers instead of using action labels or the accepted bare item identifiers. |
| L5-32 | Reasoning | No answer | Did not finish within the 393,216-token output cap. |

</details>

<details>
<summary><b>Claude Haiku 5.5 (high)</b> · Anthropic Cloud · 4 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L5-22 | Classification | Wrong answer | One request that clearly lacked permission was judged as permission unknown. The other eight rules were right. |
| L5-23 | Classification | Format error | All 12 rules and automatic assignments were right, but the request text was copied into the label field. |
| L5-29 | Reasoning | Format error | All three requested values were right, but the array contained one extra value that was not requested. |
| L5-33 | Reasoning | No answer | Did not finish within the 128,000-token output cap. |

</details>

<details>
<summary><b>Claude Haiku 5.5 (xhigh)</b> · Anthropic Cloud · 4 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L4-22 | Classification | Wrong answer | It did not treat a resolved case as closed, so two later reports on the same item were judged duplicates of the old case instead of belonging to a new one. |
| L5-23 | Classification | Format error | All 12 rules and automatic assignments were right, but the request text was copied into the label field. |
| L5-31 | Reasoning | Wrong answer | It understated the total cost, and the number of optimal solutions and the eviction order were also wrong. |
| L5-33 | Reasoning | No answer | Did not finish within the 128,000-token output cap. |

</details>

<details>
<summary><b>Muse Glimmer 1.5 + DFlash (muse-inference)</b> · muse-inference · 4 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L5-24 | Coding | Wrong answer | Picked wrong split points and returned less than the maximum on some inputs. (5 of 7 tests passed) |
| L5-28 | Coding | Wrong answer | Returned a segment other than the k-th on some inputs and exceeded the runtime limit on a large one. (5 of 8 tests passed) |
| L5-32 | Reasoning | Wrong answer | The minimum length and both lexicographic ends were right, but it undercounted the distinct shortest sources. |
| L5-33 | Reasoning | Wrong answer | The score differences were right, but the play order with passes was wrong. |

</details>

<details>
<summary><b>Muse Glimmer 1.5 + DFlash</b> · llama.cpp · 4 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L5-24 | Coding | Wrong answer | Returned an internal unreachable-state sentinel on a feasible partition and separately exceeded the runtime limit on a scale case. (5 of 7 tests passed) |
| L5-26 | Coding | Wrong answer | Undercounted the perimeter around a hole; both area and perimeter also differed on a scale case. (6 of 8 tests passed) |
| L5-28 | Coding | Wrong answer | The submitted code passed the functional cases but exceeded the judge runtime limit on a large input; rescoring reproduced the timeout. (7 of 8 tests passed) |
| L5-29 | Reasoning | No answer | Did not finish within the 393,216-token output cap. |

</details>

<details>
<summary><b>Claude Sonnet 5.6 (high)</b> · Anthropic Cloud · 5 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-17 | Classification | Wrong answer | The last message, asking whether someone had turned in their own lost item, was classified as other instead of a lookup. |
| L4-04 | Coding | Format error | An explanation before the code broke the submission format. The code alone passes 7/7 cases. |
| L5-19 | Classification | Wrong answer | It answered only the first of ten items, and also wrote the rule ID in place of its label. |
| L5-24 | Coding | Format error | An explanation before the code broke the submission format. The code alone passes 7/7 cases. |
| L5-25 | Coding | Format error | An explanation before the code broke the submission format. The code alone passes 8/8 cases. |

</details>

<details>
<summary><b>Claude Haiku 5.5 (medium)</b> · Anthropic Cloud · 5 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-17 | Classification | Format error | All four rules were right, but the rule ID was also written in place of the label. |
| L2-12 | Reasoning | Format error | All values were right, but each receipt was returned as a keyed object instead of an array. |
| L4-23 | Classification | Wrong answer | For one of six photos it confused the person to check with the one to skip, so both media judgments were wrong. |
| L5-08 | Reasoning | Wrong answer | Both orders and maximum peaks were right, but one intermediate peak was understated. |
| L5-23 | Classification | Format error | All 12 rules and automatic assignments were right, but the request text was copied into the label field. |

</details>

<details>
<summary><b>DeepSeek V4.1 Flash 12.14</b> · llama.cpp · 5 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L4-07 | Reasoning | Wrong answer | For some dates, confused an absent aggregate row with an aggregate row containing null values. The other aggregate column matched. |
| L4-23 | Classification | Format error | The rows lacked a top-level array, so the response was not one valid JSON value. |
| L5-01 | Coding | No answer | Did not finish within the 600,000-token output cap. |
| L5-23 | Classification | No answer | Stopped manually at 286,190 tokens with no final answer. |
| L5-32 | Reasoning | Wrong answer | The minimum length and last string were right, but it missed one possible original, so the count and first string were wrong. |

</details>

<details>
<summary><b>Claude Sonnet 5.6 (medium)</b> · Anthropic Cloud · 8 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-17 | Classification | Format error | All four rules were right, but the rule ID was also written in place of the label. |
| L4-04 | Coding | Format error | An explanation before the code broke the submission format. The code alone passes 7/7 cases. |
| L4-12 | Coding | Format error | An explanation before the code broke the submission format. The code alone passes 7/7 cases. |
| L4-13 | Coding | Format error | An explanation before the code broke the submission format. The code alone passes 8/8 cases. |
| L5-17 | Reasoning | Wrong answer | The minimum corrections, possible readings, and first permutation were right, but the number of valid permutations was one too low. |
| L5-28 | Coding | Format error | An explanation before the code broke the submission format. The code alone passes 8/8 cases. |
| L5-33 | Reasoning | Wrong answer | The game without passes was right, but the score difference and move order with passes were wrong. |
| L5-35 | Coding | Format error | An explanation before the code broke the submission format. The code alone passes 7/7 cases. |

</details>

<details>
<summary><b>GPT-6.1 Terra (medium)</b> · OpenAI Cloud · 8 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L3-12 | Reasoning | Wrong answer | Ran one job longer than its remaining work, so later slices and the completion order were wrong. |
| L3-23 | Classification | Format error | All judgments were right, but it wrote rule IDs and numbers instead of labels and rule IDs. |
| L4-15 | Reasoning | Wrong answer | The minimum depth and first question were right, but the fixed question set was not the smallest. |
| L5-16 | Reasoning | Wrong answer | The smallest counterexample was right, but the history counts were left empty. |
| L5-30 | Reasoning | Wrong answer | Only stated that it could not compute the answer. |
| L5-31 | Reasoning | Wrong answer | Only stated that it could not compute the answer. |
| L5-32 | Reasoning | Wrong answer | Only stated that it could not compute the answer. |
| L5-33 | Reasoning | Wrong answer | Only stated that it could not compute the answer. |

</details>

<details>
<summary><b>Mistral 5 Flash</b> · llama.cpp · 9 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-17 | Classification | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |
| L2-16 | Classification | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |
| L2-19 | Classification | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |
| L2-20 | Classification | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |
| L3-20 | Classification | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |
| L3-23 | Classification | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |
| L4-07 | Reasoning | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |
| L4-19 | Classification | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |
| L5-22 | Classification | Format error | The content matches the key, but a backslash before every quotation mark made it invalid JSON. It is present in the output before server processing, so the model wrote it. |

</details>

<details>
<summary><b>GPT-6.1 Terra (high)</b> · OpenAI Cloud · 9 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L3-23 | Classification | Format error | All judgments were right, but the label and rule ID were written in swapped order. |
| L4-02 | Coding | Wrong answer | A call was written without parentheses, causing a syntax error. |
| L5-16 | Reasoning | Wrong answer | The smallest counterexample was right, but the history counts were left empty. |
| L5-17 | Reasoning | Wrong answer | The correction count, records, and first ordering were right, but the number of orderings was wrong. |
| L5-23 | Classification | Format error | All judgments were right, but the request text was written in place of the label. |
| L5-30 | Reasoning | Wrong answer | Only stated that it could not compute the answer. |
| L5-31 | Reasoning | Wrong answer | The number of optimal eviction strings and the first one were right, but the minimum cost was understated. |
| L5-32 | Reasoning | Wrong answer | Only stated that it could not compute the answer. |
| L5-33 | Reasoning | Wrong answer | The no-pass case was right, but the case with passes was left empty. |

</details>

<details>
<summary><b>Qwen3.8 Flash Next</b> · llama.cpp · 10 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L2-02 | Coding | No answer | Did not finish within the 261,738-token output cap. |
| L2-03 | Coding | Wrong answer | With zero recorded readings it returned an empty list even when queries existed; each query still needs a result. (6 of 7 tests passed) |
| L2-07 | Coding | No answer | Did not finish within the 261,691-token output cap. |
| L3-16 | Coding | No answer | Did not finish within the 261,778-token output cap. |
| L3-23 | Classification | Format error | All six judgments were right, but the rule ID was also written in place of the label. |
| L5-03 | Coding | No answer | Did not finish within the 261,661-token output cap. |
| L5-11 | Coding | No answer | Did not finish within the 261,755-token output cap. |
| L5-14 | Reasoning | No answer | Did not finish within the 261,749-token output cap. |
| L5-16 | Reasoning | Wrong answer | The minimal counterexample was right, but the final strings and history counts for the long input were wrong. |
| L5-29 | Reasoning | No answer | Did not finish within the 261,823-token output cap. |

</details>

<details>
<summary><b>GPT-6 Luna (xhigh)</b> · OpenAI Cloud · 16 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-11 | Coding | Wrong answer | Counted BAB as well as ABA. (4 of 6 tests passed) |
| L2-10 | Reasoning | Wrong answer | Missed that the first preview row is the same object as the selected row. |
| L2-20 | Classification | Format error | All judgments were right, but an item name was added to each pair. |
| L3-07 | Coding | Wrong answer | Returned the unserved count without subtracting what the root itself processed. (1 of 7 tests passed) |
| L3-13 | Reasoning | Wrong answer | Reported too low a minimum fare for one endpoint and overcounted paths for the other. |
| L3-23 | Classification | Format error | All judgments were right, but the rule ID was also written in place of the label. |
| L4-22 | Classification | Format error | All judgments were right, but an extra closing bracket made the output invalid JSON. |
| L5-08 | Reasoning | Wrong answer | The order and maximum peak were right, but one step's peak was understated. |
| L5-16 | Reasoning | Wrong answer | The smallest counterexample was right, but it listed an unreachable terminal string and wrong history counts. |
| L5-17 | Reasoning | Wrong answer | The correction count and records were right, but the number of orderings and the first one were wrong. |
| L5-19 | Classification | Format error | All judgments were right, but an extra closing bracket made the output invalid JSON. |
| L5-23 | Classification | Wrong answer | Wrote request numbers in place of labels and misjudged two later requests. |
| L5-24 | Coding | Wrong answer | An off-by-one in the range update counted a repeated artist twice, failing on some inputs. (5 of 7 tests passed) |
| L5-29 | Reasoning | Wrong answer | The proposed input was not a counterexample at all. |
| L5-30 | Reasoning | Wrong answer | The worst-case cost and cost sum were right, but the first column and per-column sums were wrong. |
| L5-33 | Reasoning | Wrong answer | Both score differences were right, but the move string with passes was not the lexicographically smallest. |

</details>

<details>
<summary><b>Qwen4 35B A3B + LoRA</b> · llama.cpp · 20 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-18 | Classification | Format error | All judgments were right, but it wrote rule IDs and item numbers instead of labels and rule IDs. |
| L2-19 | Classification | Wrong answer | Returned four results for five requests, with none classified as a cancellation. |
| L2-20 | Classification | Wrong answer | Used item names as labels and applied the unopened-food rule to an item with an opened piece. |
| L3-21 | Summary | Format error | All content was right, but the recovery action was returned as an array instead of a single string. |
| L4-09 | Reasoning | Wrong answer | The selected suite, row count, emitted events, and mutant detections all differed. |
| L4-23 | Classification | Format error | All judgments were right, but the answer was an object keyed by photo instead of an array. |
| L5-01 | Coding | No answer | Did not finish within the 393,216-token output cap. |
| L5-03 | Coding | Wrong answer | The reverse traversal used to compute the upper optimal recovery bound followed the wrong edge direction. (5 of 6 tests passed) |
| L5-09 | Reasoning | Wrong answer | The submitted minimum counterexample and both of its summary values were wrong. |
| L5-10 | Coding | Wrong answer | All areas were right, but the perimeter was overstated for overlapping or duplicate rectangles. (3 of 8 tests passed) |
| L5-11 | Coding | Wrong answer | Marked edges required by every optimal design as optional, and also timed out on a large input. (4 of 7 tests passed) |
| L5-13 | Coding | Wrong answer | Returned more than the minimum cost for some queries after partial range flips. (7 of 9 tests passed) |
| L5-14 | Reasoning | Format error | All five values were right, but without the enclosing array the output was not a single JSON value. |
| L5-15 | Reasoning | Wrong answer | Eliminated too many tickets after the second statement. The other three answers were right. |
| L5-16 | Reasoning | Wrong answer | The minimum counterexample was right, but the terminal strings and history counts for the longer input were wrong. |
| L5-19 | Classification | Format error | All ten rules and notice numbers were right, but the rule ID was also written in place of the label. |
| L5-25 | Coding | Format error | Added an explanation before the code, violating the submission format. The code alone passes 8/8 cases. |
| L5-26 | Coding | Wrong answer | Miscalculated both area and perimeter for partly touching rectangles and layouts with holes. (4 of 8 tests passed) |
| L5-29 | Reasoning | No answer | Did not finish within the 393,216-token output cap. |
| L5-30 | Reasoning | No answer | Did not finish within the 393,216-token output cap. |

</details>

<details>
<summary><b>GPT-6 Luna (high)</b> · OpenAI Cloud · 20 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L3-07 | Coding | Wrong answer | Returned the unserved count without subtracting what the root itself processed. (1 of 7 tests passed) |
| L3-13 | Reasoning | Wrong answer | Reported a lower minimum fare than possible for one endpoint with last color B. |
| L3-23 | Classification | Format error | All judgments were right, but the rule ID was also written in place of the label. |
| L4-09 | Reasoning | Wrong answer | The chosen tests were right, but a suppressed row was listed among the emitted rows of one test. |
| L4-13 | Coding | Wrong answer | Binary-searched a list that was not sorted by end time, failing on some inputs. (7 of 8 tests passed) |
| L4-15 | Reasoning | Wrong answer | The fixed question set was right, but the minimum number of adaptive questions was overstated. |
| L4-16 | Reasoning | Wrong answer | The second-move direction was right, but both score differences by first move were wrong. |
| L4-22 | Classification | Wrong answer | Judged one resolution notice for an open case as unrelated. |
| L4-23 | Classification | Format error | All judgments were right, but an extra closing bracket made the output invalid JSON. |
| L5-07 | Reasoning | Wrong answer | Left out one changed group from the notifications. |
| L5-14 | Reasoning | Wrong answer | Overstated the minimum maximum regret by one; scores and the final assignment were also wrong. |
| L5-16 | Reasoning | Wrong answer | The smallest counterexample was right, but non-terminal strings were counted, giving wrong history counts. |
| L5-17 | Reasoning | Wrong answer | Included a read record not achievable with the minimum correction and miscounted the orderings. |
| L5-19 | Classification | Format error | All judgments were right, but an extra closing bracket made the output invalid JSON. |
| L5-24 | Coding | Wrong answer | Passed the other tests but timed out on one long input. (6 of 7 tests passed) |
| L5-29 | Reasoning | Wrong answer | The proposed input was not a counterexample at all, and the JSON shape was also wrong. |
| L5-30 | Reasoning | Wrong answer | The worst-case cost was right, but the cost sum and first column were wrong. |
| L5-31 | Reasoning | Wrong answer | The minimum cost was right, but the number of optimal eviction strings and the first one were wrong. |
| L5-32 | Reasoning | Wrong answer | Overstated the minimum length by one and gave no other values. |
| L5-33 | Reasoning | Wrong answer | The move strings were not the lexicographically smallest, and the score difference without passes was wrong. |

</details>

<details>
<summary><b>GPT-6 Luna (medium)</b> · OpenAI Cloud · 24 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L2-01 | Coding | Wrong answer | Removed newlines and non-breaking spaces, although only spaces and tabs should be normalized. (4 of 5 tests passed) |
| L2-19 | Classification | Format error | All five rules were right, but the rule ID was also written in place of the label. |
| L3-12 | Reasoning | Wrong answer | All execution slices were right, but two jobs were swapped in the completion order. |
| L3-23 | Classification | Format error | All judgments were right, but it wrote rule IDs and numbers instead of labels and rule IDs. |
| L4-11 | Reasoning | Wrong answer | Allocated a new block at an address overlapping memory still in use. |
| L4-15 | Reasoning | Wrong answer | The fixed question set was right, but the minimum number of adaptive questions was overstated. |
| L4-23 | Classification | Format error | All judgments were right, but an extra closing bracket made the output invalid JSON. |
| L5-01 | Coding | Wrong answer | Correct on the other tests, but timed out on one long input. (6 of 7 tests passed) |
| L5-07 | Reasoning | Wrong answer | Miscalculated the newly added group and missed one group that changed only temporarily. |
| L5-08 | Reasoning | Wrong answer | Both orders and maximum peaks were right, but some intermediate peaks were understated. |
| L5-10 | Coding | Wrong answer | All areas were right, but horizontal edges were left out of the perimeter. (1 of 8 tests passed) |
| L5-12 | Coding | Wrong answer | Did not fall back to overlapping prefixes when a banned-word match broke, so it allowed forbidden strings. (4 of 9 tests passed) |
| L5-14 | Reasoning | Wrong answer | The first four values were right, but the final max-min assignment was wrong. |
| L5-15 | Reasoning | Wrong answer | Did not narrow the candidates after the second statement. The other three answers were right. |
| L5-16 | Reasoning | Wrong answer | The minimum counterexample was right, but the terminal strings and history counts for the longer input were wrong. |
| L5-17 | Reasoning | Wrong answer | The minimum correction count and first order were right, but it missed half of the possible readings and miscounted the orders. |
| L5-22 | Classification | Wrong answer | Rejected one authorized request as unauthorized. The rules for the other eight were right. |
| L5-23 | Classification | Wrong answer | Copied the request text into the label field and also applied the wrong rule to two of twelve requests. |
| L5-24 | Coding | Wrong answer | Undercounted even on the public example, and also timed out on a large input. (0 of 7 tests passed) |
| L5-29 | Reasoning | Wrong answer | Found no counterexample and returned an empty array. |
| L5-30 | Reasoning | Wrong answer | The optimal cost, first test column, and per-column costs were all wrong. |
| L5-31 | Reasoning | Wrong answer | The total cost, number of optimal solutions, and eviction order were all wrong. |
| L5-32 | Reasoning | Wrong answer | Overestimated the minimum length, so the count and both boundary strings were also wrong. |
| L5-33 | Reasoning | Wrong answer | The score differences and move sequences were wrong for both games. |

</details>

<details>
<summary><b>Qwen4 35B A3B + LoRA + DFlash</b> · Splash 1.8.1 · 32 failed</summary>

| Question | Area | Type | Cause |
| --- | --- | --- | --- |
| L1-12 | Reasoning | No answer | Did not finish within the 393,216-token output cap. |
| L1-16 | Summary | Wrong answer | The task and location were right, but the item name contained a corrupted character and was incomplete. |
| L1-17 | Classification | Format error | All classifications were right, but each pair was emitted as one string instead of an array of two strings. |
| L1-18 | Classification | Wrong answer | Classified one reply that declined the invitation as attending. |
| L2-03 | Coding | Wrong answer | With zero recorded readings it returned an empty list even when queries existed; each query still needs a result. (6 of 7 tests passed) |
| L2-14 | Reasoning | Format error | Both probabilities were right, but the four numbers were flattened into one array instead of one array per fraction. |
| L2-18 | Summary | Wrong answer | Listed an item that had actually been received as missing. |
| L2-19 | Classification | Wrong answer | Returned four results for five requests, with none classified as a cancellation. |
| L3-14 | Reasoning | Wrong answer | Physical reads and final cache contents matched, but the per-request hit flags did not. |
| L3-17 | Reasoning | Wrong answer | Missed one possible outcome and miscounted the interleavings for another. |
| L3-21 | Summary | Format error | All content was right, but the recovery action was returned as an array instead of a single string. |
| L3-23 | Classification | Wrong answer | Swapped the label and rule ID order, and judged one undetermined claim as supported. |
| L4-01 | Coding | Wrong answer | The branching-ledger submission went outside a list's valid range and raised `IndexError` on the public example. (5 of 6 tests passed) |
| L4-02 | Coding | Wrong answer | After a partial return, a later refund still included the price of items that had already been returned. (4 of 6 tests passed) |
| L4-08 | Reasoning | Wrong answer | The snapshot and duplicate-skip record matched, but the replay log and final balances differed. |
| L4-09 | Reasoning | Wrong answer | The selected suite, emitted events, and mutant detections differed even though the row count matched. |
| L4-10 | Reasoning | Wrong answer | Required snapshots and valid copy combinations matched, but it mis-traced the observed state of shared objects. |
| L4-13 | Coding | Wrong answer | Counted the rows in one optimal selection instead of the number of optimal selections. The maximum sums were right. (1 of 8 tests passed) |
| L4-23 | Classification | Wrong answer | It output two separate arrays grouped by medium instead of one array by photo, and one print judgment was also wrong. |
| L5-01 | Coding | No answer | Did not finish within the 393,216-token output cap. |
| L5-04 | Coding | Wrong answer | After constraint deletions it retained connections and conflicts that no longer existed. (4 of 7 tests passed) |
| L5-09 | Reasoning | Wrong answer | The downstream aggregates matched, but it chose the wrong pair of pieces for the minimum counterexample. |
| L5-10 | Coding | Format error | Added an explanation before the code, violating the submission format. The code alone passes 8/8 cases. |
| L5-16 | Reasoning | Wrong answer | The minimum counterexample was right, but the terminal strings and history counts for the longer input were wrong. |
| L5-19 | Classification | Wrong answer | Used item IDs in place of labels and treated some cancelled notices as active. |
| L5-23 | Classification | Format error | All 12 rule IDs and automatic assignments were right, but the request text was copied into the label field. |
| L5-24 | Coding | Wrong answer | Added an explanation before the code, violating the submission format. The code alone still passes only 6/7 cases because it overcounts repeated cuts. |
| L5-25 | Coding | Format error | Added an explanation before the code, violating the submission format. The code alone passes 8/8 cases. |
| L5-26 | Coding | Wrong answer | All areas were right, but the perimeter was overstated for partially overlapping or duplicate rectangles. (5 of 8 tests passed) |
| L5-29 | Reasoning | Wrong answer | Found a valid counterexample, but not the lexicographically smallest one. |
| L5-32 | Reasoning | Wrong answer | The minimum length and both boundary strings were right, but the number of possible originals was wrong. |
| L5-33 | Reasoning | Wrong answer | Both score differences were right, but the move sequence for the game with same-color permits was wrong. |

</details>

In classification questions, an answer that used only the bare item names (such as 가, ①, a, or 1) in order as labels passes when the rules and all other values are right, because “label” could be read either way. The same rule applies to every configuration. In summary question L1-16, the source text uses both a full and a short name for the same item, so either name is accepted.
