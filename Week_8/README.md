# Scaled Dot-Product & Multi-Head Attention

A minimal PyTorch implementation of **Scaled Dot-Product Attention** and **Multi-Head Attention** (`main.py`).

## Core Formula

$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{Q K^T}{\sqrt{d_k}}\right) V$$

* **Input ($X$):** $\text{Token Embedding} + \text{Positional Embedding} \rightarrow$ projected into $Q, K, V$.
* **Causal Mask (`causal=True`):** Sets future tokens to $-\infty$ before `softmax`.
* **Multi-Head:** Splits `embed_dim` across `num_heads`, runs attention in parallel, merges, and applies $W^O$.

## Run

```bash
pip install torch
python main.py
```

## Tensor Shapes

* **Single-Head:** `Q, K, V` `[1, 3, 4]` $\rightarrow$ Weights `[1, 3, 3]` $\rightarrow$ Output `[1, 3, 4]`
* **Multi-Head (`2` heads):** Input `[1, 3, 8]` $\rightarrow$ Weights `[1, 2, 3, 3]` $\rightarrow$ Output `[1, 3, 8]`