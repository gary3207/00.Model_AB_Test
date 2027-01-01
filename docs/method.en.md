[한국어](method.md) · English

# Benchmark and method

[← Home](../README.en.md) · [Open-weight rankings](open-weight.en.md) · [Overall rankings (cloud included)](overall.en.md) · [Coding rankings](coding.en.md) · [Reasoning rankings](reasoning.en.md) · [Summary rankings](summary.en.md) · [Classification rankings](classification.en.md) · [Model details](models.en.md) · [Difficulty, speed and memory](performance.en.md) · [v4.3 scores by round](../ROUND_RESULTS.en.md) · **Benchmark and method**

## Questions (170)

| Level | Coding | Reasoning | Summary | Classification | Total |
| --- | --- | --- | --- | --- | --- |
| L1 | 7 | 5 | 3 | 3 | 18 |
| L2 | 8 | 6 | 3 | 3 | 20 |
| L3 | 10 | 8 | 3 | 3 | 24 |
| L4 | 9 | 10 | 7 | 7 | 33 |
| L5 | 19 | 15 | 7 | 7 | 48 |
| L6 | 7 | 6 | 7 | 7 | 27 |
| Total | 60 | 50 | 30 | 30 | 170 |

- **Coding:** write a function or fix a bug using only the Python standard library. Public examples, hidden tests, and scale tests must all pass.
- **Reasoning:** solve problems about code, SQL, concurrency, games, and optimization.
- **Summary:** pick only confirmed facts from conversations or records and fill the given fields.
- **Classification:** apply prioritized rules in order.

Reasoning, summary, and classification answers must match the expected JSON in value, type, and array order. v4.3 asks for "one JSON array" on array questions and clarifies the wording of L4-30 and L4-31; the answers are the same as in v4.2. In v4.2, L4-31 could be read in two ways, so both answers were accepted.

Configurations marked **v4.3** re-answered the 59 questions reworded in v4.3 and keep their v4.2 results for the 111 unchanged questions. Unmarked configurations show v4.2 scores, so conditions differ slightly.

## Average, majority, and unanimous

All 170 questions are answered 3 times, and the average is **the number of passes in each round, added up and divided by 3**. It is shown to one decimal; rankings use the unrounded value. Area and level scores work the same way, so their sum can differ from the total by 0.1 to 0.2 because of rounding.

| Example | R1 | R2 | R3 | Average |
| --- | --- | --- | --- | --- |
| A | 160 | 163 | 161 | 161.3 |

- **Majority:** questions passed in at least 2 of 3 rounds. It can exceed every single-round score when each round misses different questions.
- **Unanimous (3/3):** questions passed in all 3 rounds; a large gap from the average means results vary between rounds.

Rankings and headline scores use the average only.

## What is a format-only failure?

The content is right but the submission has the wrong shape. The raw count of format errors from the grader is not used; failed answers are checked again against the answer key and tests.

- **Counts:** an object with labels instead of an array, missing outer brackets, extra explanation around the answer, extra words in a key, numbers in quotes
- **Does not count:** any different value or order, code that does not compile, code that fails a test
- When several answers were given, only the last one is checked.
- Most checks are automatic. Answers that cannot be parsed, such as broken brackets, are included only after a manual check and count as wrong until then.

`(+N)` means an average of N format-only failures per round. It is not part of the pass count and only breaks ties.

## Measurement

- **Hardware:** Mac Studio M5 Ultra with 512 GiB unified memory
- **Runs:** one fresh, tool-free request per question, repeated for 3 rounds.
- **Local models:** recommended sampling per model, seeds 42/43/44, 393,216 output tokens, 10,800 s request limit.
- **Cloud models:** called through a subscription that does not accept a seed or sampling settings, so server defaults apply. A one-line default system message required by the subscription is included.
- **Reading the scores:** even with 3 rounds, a difference of a few questions may be chance. Cloud runs and some local runs took place at the same time.

Questions, answers, tests, and model responses are not published, because public questions could leak into training data. The earlier 123-question benchmark used different questions and conditions, so scores are not comparable.
