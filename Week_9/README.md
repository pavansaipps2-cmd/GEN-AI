# Week 9: Generative AI — BERT vs. GPT-2 Attention

Compares **tokenization** and **post-softmax attention weights** between `bert-base-uncased` (encoder) and `gpt2` (decoder) using Hugging Face `transformers` and `seaborn` heatmaps in Google Colab (`Week_9_GEN_AI.ipynb`).

## What It Does
1. Loads `bert-base-uncased` and `gpt2` with `attn_implementation="eager"` and `output_attentions=True`.
2. Prompts for an input sentence (or falls back to `DEFAULT_SENTENCE`), e.g., `"this is generative ai class"`.
3. Extracts `outputs.attentions[LAYER_INDEX][0]` with shape `(num_heads, seq_len, seq_len)`—producing `(12, 8, 8)` for BERT and `(12, 7, 7)` for GPT-2 on the sample input.
4. Plots annotated `YlGnBu` heatmaps (`Key tokens` on x-axis, `Query tokens` on y-axis) for `HEAD_INDEX`.

## Key Takeaways
- **Attention scope:** BERT attends bidirectionally across all tokens; GPT-2 uses causal masking to attend only to itself and earlier tokens.
- **Tokenization:** BERT uses WordPiece (`[CLS]`, `[SEP]`, `##` subword prefixes) → `['[CLS]', 'this', 'is', 'genera', '##tive', 'ai', 'class', '[SEP]']`. GPT-2 uses byte-level BPE (`Ġ` for spaces) → `['this', 'Ġis', 'Ġgener', 'ative', 'Ġa', 'i', 'Ġclass']`.
- **Weights & heads:** Each row sums to **1.0**; different layers/heads capture distinct patterns.

## Setup & Settings
```bash
pip install torch transformers matplotlib seaborn