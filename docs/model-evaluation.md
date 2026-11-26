## Model Evaluation Results

### Qwen2.5-Coder-14B-Instruct

Strengths:
- Fast
- Free
- Correctly identifies major alert themes
- Good structured JSON compliance

Weaknesses:
- More likely to over-infer
- Often treats ATT&CK mappings as confirmed activity
- Less careful with uncertainty

### Claude Opus 5.5

Strengths:
- Strong distinction between evidence and conclusions
- Correctly handles uncertainty
- Better security domain reasoning
- Better ATT&CK interpretation

Weaknesses:
- Higher cost
- Slower response times

### Conclusion

Claude produced the highest quality security investigations, while Qwen provided acceptable low-cost analysis suitable for homelab and experimentation.