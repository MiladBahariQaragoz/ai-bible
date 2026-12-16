# Time-series foundation models (TSFMs)

> From model-landscape.md §10. [V] = provider repo/paper/blog; [U] = secondary. TiREx tested 2026-12-16 (below).

## Trigger
You have numeric series (demand, load, sensors, metrics, prices) and need a forecast or anomaly signal without hand-building ARIMA/LSTM.

## Pick by scenario

### Willing to pay: TimeGPT (Nixtla) hosted API
- Console https://nixtla.io / docs https://docs.nixtla.io [U]; pay-per-call pricing on their pricing page [U]. Use when you want a managed zero-shot forecast API with no infra.

### Free / local / private: TiREx (35M, CPU-ok) — TESTED
- **TiREx** (NX-AI, 35M params, xLSTM-based, zero-shot, quantile outputs) — `pip install tirex-ts` [V pypi.org/project/tirex-ts, github.com/NX-AI/tirex]; license: NXAI community license (check terms for commercial use) [V repo README]. Other open picks: **Amazon Chronos-2** (github.com/amazon-science/chronos-forecasting [U]), **Salesforce Moirai 2.0 small** (11.4M, CC BY-NC 4.0 — non-commercial [V HF Salesforce/moirai-2.0-R-small]; library `pip install uni2ts` [V github.com/SalesforceAIResearch/uni2ts]), **TimesFM 2.5** (200M) [U].
- Hardware: TiREx 35M runs on CPU in well under a second per series [tested below].
- Setup + minimal code:
```bash
pip install tirex-ts torch   # CPU torch: pip install torch --index-url https://download.pytorch.org/whl/cpu
```
```python
import math, torch
from tirex import load_model
model = load_model("NX-AI/TiRex")            # CPU backend by default
data = torch.tensor([math.sin(i / 6.0) for i in range(96)])
quantiles, means = model.forecast(context=data, prediction_length=24)
print(means.shape, means[0, :6])
```
- **Tested 2026-12-16 in fresh venv (tirex-ts 1.4.2, torch 2.16.0+cpu, Python 3.14): works**, real output: `means shape: (1, 24)` / `next-6 forecast (mean): [-0.302, -0.46, -0.601, -0.725, -0.834, -0.928]` — correctly continues the daily sine wave.

### Free hosted tier
- Nixtla TimeGPT has a limited free tier for evaluation [U docs.nixtla.io]; otherwise self-host the open models above.

## Edge uses
- Grid / energy load forecasting with covariates (Chronos-2 on system-imbalance; Decathlon runs weekly demand forecasting for tens of thousands of SKUs on Chronos-2 via AWS): https://aws.amazon.com/blogs/machine-learning/how-decathlon-runs-demand-forecasting-at-scale-with-chronos-2/ [V]; https://www.ml6.eu/en/blog/chronos-2-meets-the-grid-forecasting-system-imbalance-with-a-time-series-foundation-model [U]
- Anomaly detection in observability — forecast expected metric behavior, flag deviations (Datadog Toto, open weights): https://www.datadoghq.com/blog/datadog-time-series-foundation-model/ [V]; https://arxiv.org/html/2505.14766v1 [V]
- Retail demand planning for new SKUs with no history (zero-shot): https://tsfm.ai/blog/retail-demand-planning-tsfms [U]
- Weather nowcasting 0–6 h fused with radar priors: https://arxiv.org/html/2603.21768 [V]
- IoT predictive maintenance on vibration/temperature streams: https://www.tigerdata.com/learn/foundation-models-predictive-maintenance [U]

## When NOT to use
A tiny single series with a strong seasonal pattern — classical ETS/ARIMA is often enough and cheaper [U].
