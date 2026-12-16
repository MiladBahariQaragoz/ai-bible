# LLM judges / reward models

> From model-landscape.md §14. [V] = repo/arxiv (first-party); [U] = secondary.

## Trigger
You are scoring, ranking, or grading LLM outputs at scale — evals, RLHF data curation, A/B scoring, rubric grading — and a prompted frontier LLM as judge is the bottleneck.

## Pick by scenario

### Willing to pay: hosted eval platforms (wired to judges)
- Braintrust, Langfuse, Phoenix, Braintrust eval platforms with hosted judge models [U peterindia.net/LLMAsAJudgeSolutions.html]; Langfuse LLM-as-a-judge docs https://langfuse.com/docs/evaluation/evaluation-methods/llm-as-a-judge [V].

### Free / local / private: dedicated open reward/judge models
- **Prometheus 2** (7B & 8x7B, Apache-2.0, direct assessment + pairwise) [V github.com/prometheus-eval/prometheus-eval]; **Skywork-Reward-Gemma-2-27B** (RewardBench v1 96.1) [U arxiv.org/html/2507.01352v3]; Skywork-Reward-V2-Llama-3.1-8B; GLIDER [U].
- Hardware: 7B judge → CPU slow but works, GPU recommended; 27B reward → GPU.
- Setup + minimal code:
```bash
pip install transformers torch   # CPU torch via download.pytorch.org/whl/cpu
```
```python
from transformers import AutoModelForSequenceClassification, AutoTokenizer
tok = AutoTokenizer.from_pretrained("Skywork/Skywork-Reward-V2-Llama-3.1-8B")
model = AutoModelForSequenceClassification.from_pretrained("Skywork/Skywork-Reward-V2-Llama-3.1-8B", num_labels=1)
# score a (prompt, response) pair with model(**tok(...)).logits
```
- Eval frameworks to wire them into: DeepEval, Ragas, Langfuse, Phoenix, Braintrust [U].

### Free hosted tier
- OpenRouter `:free` models as zero-cost judges for dev [V]; Langfuse open-source self-host [V].

## Edge uses
- RLHF preference-data curation with dedicated reward models ranking candidate responses: https://arxiv.org/html/2507.01352v3 [V]
- Rubric grading of essays / long-form content beyond simple pairwise: https://arxiv.org/html/2607.19219 [V]; rubric library https://github.com/chrisliu298/awesome-rubric-rewards [U]
- Production eval pipelines in CI with Prometheus 2 instead of frontier LLM-as-judge: https://github.com/prometheus-eval/prometheus-eval [V]
- Multimodal brand-safety moderation with chain-of-thought reward models (BLM-Guard): https://arxiv.org/html/2512.20061v1 [V]
- A/B test auto-scoring of campaign variants against rubrics: https://medium.com/@adnanmasood/rubric-based-evals-llm-as-a-judge-methodologies-and-empirical-validation-in-domain-context-71936b989e80 [U]

## When NOT to use
One-off subjective taste checks — a prompted frontier model may suffice [U]; 1.7–27B models need real hardware, so don't self-host a 27B RM on a laptop [U].
