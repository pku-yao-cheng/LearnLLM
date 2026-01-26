# FFN / MLP in LLM

## Overview

The Feed-Forward Network (FFN), also known as the MLP (Multi-Layer Perceptron), is a core component of the Transformer architecture.

---

## Key Concepts (P1)

### 4x Hidden Dimension
- Standard FFN uses an intermediate/hidden dimension that is 4x the model dimension
- For a model with d_model = 4096, the FFN hidden layer is typically 16384
- This expansion provides additional capacity for the model to learn complex patterns

### SwiGLU / GeGLU
- Modern LLMs often replace standard ReLU activation with gated variants
- **SwiGLU** (Swish-Gated Linear Unit): Used in LLaMA, Mistral, and other models
- **GeGLU** (GELU-Gated Linear Unit): Alternative gating mechanism
- Gated activations improve training stability and model quality

### FFN FLOP Dominance
- FFN layers account for approximately 2/3 of the total FLOPs in a Transformer
- This is because FFN operates on the full expanded hidden dimension
- Understanding FFN computation is critical for inference optimization

---

## Architecture

```
FFN(x) = W2 * activation(W1 * x + b1) + b2

SwiGLU variant:
FFN(x) = W2 * (Swish(W1 * x) ⊙ (V * x))
```

Where:
- W1: d_model → d_ff (expansion)
- W2: d_ff → d_model (projection)
- d_ff = 4 * d_model (typically)

---

## Interview Points

- FFN stores "factual knowledge" in the model
- Attention routes information, FFN processes/transforms it
- Quantization of FFN weights is a major focus for model compression
- MoE (Mixture of Experts) replaces dense FFN with sparse expert selection
