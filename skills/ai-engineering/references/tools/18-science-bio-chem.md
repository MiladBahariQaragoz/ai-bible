# Science / bio / chem models

> From model-landscape.md §18. [V] = first-party lab page; [U] = secondary.

## Trigger
The sequence, structure, or molecule is the input — proteins, genomes, reactions — not general text.

## Pick by scenario

### Willing to pay / free API: AlphaFold Server (protein–ligand, non-commercial)
- https://alphafoldserver.com — free for non-commercial use, no install [V]; AlphaFold 3 by DeepMind/Isomorphic Labs, blog https://blog.google/innovation-and-ai/products/google-deepmind-isomorphic-alphafold-3-ai-model/ [V]. Commercial drug design runs through Isomorphic Labs [V].

### Free / local / private: ESM family, Evo 2, chemistry LLMs
- **ESM** (EvolutionaryScale): ESM2, ESMFold, generative **ESM3** (designed esmGFP, ~500M years from natural proteins) [V biohub.org/blog/esm3-simulating-evolution; repo github.com/facebookresearch/esm]; licenses vary by checkpoint [U].
- **Evo 2** (Arc Institute, 40B, 9T nucleotides, all domains of life, 1M ctx; #1 unsupervised variant-effect prediction) — HF https://huggingface.co/arcinstitute/evo2_40b [U]; license non-commercial [U].
- Chemistry: **ChemDFM**, **nach0** (multimodal chemical FM), **ChemLLM**, ECNU-ChemGPT for reactions/retrosynthesis [U Chemical Reviews 2026 pubs.acs.org/chreay/article/126/4/2484]; ReactionT5v2 demo https://huggingface.co/sagawa/ReactionT5v2-retrosynthesis [U].
- Hardware: ESM2 small on CPU; Evo 2 40B needs big GPU; nach0 multimodal needs GPU.

### Free hosted tier
- AlphaFold Server free (non-commercial) [V]; ESM via EvolutionaryScale API / HF inference [U].

## Edge uses
- Protein–ligand docking at scale inside drug-design engines (IsoDDE): https://blog.google/innovation-and-ai/products/google-deepmind-isomorphic-alphafold-3-ai-model/ [V]
- De novo enzyme design ("molecular scissors", RFdiffusion2, Nature 2026): https://www.ipd.uw.edu/2025/12/rfdiffusion2-efficient-enzymes-from-prompts/ [V]; https://www.nature.com/articles/s41586-026-11143-w [U]
- Variant effect prediction in genomics from sequence alone (Evo 2): https://deepwiki.com/ArcInstitute/evo2/5.1-variant-effect-prediction [U]; paper https://www.nature.com/articles/s41586-026-10176-5 [U]
- Retrosynthesis planning where general LLMs underperform on single steps: https://huggingface.co/sagawa/ReactionT5v2-retrosynthesis [U]

## When NOT to use
General text or general chemistry Q&A — frontier LLMs are competitive there [U]; protein structure specifically → AlphaFold/RoseTTAFold/Boltz, not genomics models [U].
