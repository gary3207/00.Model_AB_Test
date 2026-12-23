> 🇰🇷 한국어: [README.md](README.md)

# Model_AB_Test

A **Korean-language benchmark that compares the coding and reasoning abilities of local open-weight models separately**. Each model gets one attempt at each of the same questions in a fresh conversation. v1 consists of coding tasks that ask models to write functions using the Python 3.9 standard library, and reasoning tasks that ask them to read and answer questions about code, SQL, state, and constraints.

## Benchmark results

[**Read the A/B benchmark report**](RESULTS.en.md) · [한국어 보고서](RESULTS.md)

The report covers v1, v2.1, and v3 scores, descriptions and outcomes for 123 questions, failure diagnostics, generation throughput, and memory. The public prompt and collector release described below remains v1.

## Public v1 question set

| Difficulty | Coding | Reasoning | Total |
|---|---:|---:|---:|
| Easy | 6 | 4 | 10 |
| Lower intermediate | 7 | 5 | 12 |
| Intermediate | 8 | 6 | 14 |
| Upper intermediate | 6 | 5 | 11 |
| Hard | 5 | 4 | 9 |
| Total | 32 | 24 | 56 |

- [All questions and examples](문항목록_v1.md)
- [JSONL input for the models](모델용_문제_v1.jsonl) — Submit only the `prompt` from each line.
- [`source/collect.py`](source/collect.py) — Collects answers from a running local llama.cpp server. It does not download model files or start the server.

## Example run

Run the commands below on a Mac with a local llama.cpp server already running. Python 3.9 or later is required. For `--expect`, specify a unique substring of the actual model file path. Adjust the filename and port for your environment.

```bash
mkdir -p source/runs
python3 -B source/collect.py source/runs/model-a-smoke.jsonl \
  --port 8080 --expect GLM-5.3-Flash --only L1-01 L1-10
```

To collect answers for all questions, omit `--only`. Run the two models one at a time and save their results to separate files. Use the same inputs and run conditions. To apply the same output limit, specify the same `--cap` and check the actual `max_tokens` value recorded for each run. `--effort-label` is for logging only and does not change reasoning effort.

## Scoring and what is public

A coding question passes only if it passes all public examples and private tests. A reasoning question passes only if its values and types match those in the expected JSON answer. Accuracy is compared **by difficulty level and response type**, with separate counts for incorrect answers, formatting errors, context and output limits, timeouts, and server errors. The collector records generation request times and token counts separately from accuracy.

**This public repository alone does not support full automated scoring.** To limit what data models are exposed to, it omits the answers, reference solutions, hidden tests, the full scorer, and actual model responses. Public questions may find their way into model training data, so account for possible exposure in later evaluations. The v1 difficulty levels reflect the criteria used to write the questions. The benchmark does not assess the ability to explore real repositories or call tools.
