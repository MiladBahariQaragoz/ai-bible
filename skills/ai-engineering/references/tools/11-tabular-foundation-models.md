# Tabular foundation models (TabPFN-style)

> From model-landscape.md §11. [V] = repo/license/paper; [U] = secondary.

## Trigger
Classification or regression on a small/medium table (up to ~10k–100k rows) where you'd otherwise reach for XGBoost — especially with few labels.

## Pick by scenario

### Willing to pay: TabPFN Cloud API (Prior Labs)
- Prior Labs hosts TabPFN as a managed API (priorlabs.ai) [V priorlabs.ai/industries/finance-insurance]; console/signup via their site. **License caution: newer TabPFN weights (v2.5+, v3.x) are non-commercial licensed — check before commercial use** [V github.com/PriorLabs/TabPFN license notes].

### Free / local / private: TabPFN v2 (older open releases) / TabICL / TabDPT / TabFM
- **TabPFN**: one forward pass, seconds on GPU; repo https://github.com/PriorLabs/TabPFN [V]; Nature paper https://www.nature.com/articles/s41586-024-08328-6 [U]. Older releases under open license; v2.5+ restricted [V/U].
- **TabICL, TabDPT, TabFM** (TabFM accepted ICML 2026, Inria) [U]; TabFM blog https://research.google/blog/introducing-tabfm-a-zero-shot-foundation-model-for-tabular-data/ [V].
- Hardware: inference in one forward pass — seconds on GPU, CPU works for small tables (minutes).
- Setup + minimal code:
```bash
pip install tabpfn   # or tabicl; see github.com/PriorLabs/TabPFN for current install
```
```python
from tabpfn import TabPFNClassifier
import pandas as pd
df = pd.read_csv("churn.csv"); X, y = df.drop(columns=["churn"]), df["churn"]
clf = TabPFNClassifier().fit(X[:-100], y[:-100])
print(clf.predict_proba(X[-100:]))
```

### Free hosted tier
- TabPFN demo/ playground on priorlabs.ai for evaluation [U]; OpenRouter `:free` small models can do naive row classification but are not TFMs [V].

## Edge uses
- Churn prediction from a raw CSV in ~5 lines, no tuning, beating tuned LightGBM on small customer tables: https://dreaming.press/posts/how-to-predict-churn-from-a-csv-with-tabpfn.html [U]; https://www.pecan.ai/blog/tabpfn-churn-prediction/ [U]
- Credit scoring / loan default risk where labeled defaults are scarce (empirical review): https://arxiv.org/html/2605.18147 [V]
- Kaggle playground competitions — TabPFN is a standard strong baseline; TabPFN-3.5 reportedly beat the winning Otto Kaggle solution with default settings: https://www.marktechpost.com/2026/09/15/prior-labs-releases-tabpfn-3-5-a-tabular-foundation-model-that-beats-the-winning-otto-kaggle-solution-with-default-settings/ [U]
- Privacy-preserving synthetic tabular data for sharing/testing (with documented privacy-attack caveats): https://mindfulmodeler.substack.com/p/the-state-of-tabular-foundation-models [U]
- Clinical trial / survival prediction from small tabular datasets: https://arxiv.org/abs/2606.12006v1 [V]

## When NOT to use
Very large tables (millions of rows) — GBDTs (XGBoost/CatBoost/LightGBM) still competitive [U]; streaming/online learning where a TFM can't update incrementally [U].
