# Model Evaluation

## Objective

Evaluate local and cloud-hosted LLMs for Microsoft Sentinel alert triage and investigation generation.

Models were evaluated using identical:

- Sentinel alerts
- MITRE ATT&CK enrichment
- Security analyst prompt
- Structured Pydantic output schema

---

# Comparison Summary

| Model | Cost (5 Alerts) | Accuracy | Security Reasoning | JSON Reliability | Overall |
|---------|---------:|---------:|---------:|---------:|---------:|
| Qwen2.5-Coder-14B | $0.00 | 6.5/10 | 6/10 | ✅ | 7/10 |
| GPT-5 | $0.10 | 8.5/10 | 8/10 | ✅* | 8/10 |
| Claude Sonnet 5.5 | $0.03 | 9/10 | 9/10 | ✅ | **10/10** |
| Claude Opus 5.5 | $0.07 | 9.5/10 | 9.5/10 | ✅ | 9/10 |

*GPT-5 initially produced truncated JSON until output constraints were added.

---

# Key Findings

## Qwen2.5-Coder-14B

### Benefits

- Completely free
- Runs locally
- Good JSON compliance
- Fast response times
- Excellent for homelab and private deployments

### Drawbacks

- More likely to over-infer
- Often treats ATT&CK mappings as evidence
- Less effective at expressing uncertainty

### Example

Alert:

```text
MITRE T1110
```

Output:

```text
Brute force attack detected on MySQL server.
```

The alert did not actually confirm an attack occurred.

---

## GPT-5

### Benefits

- Strong structured output generation
- Good triage recommendations
- Concise and easy-to-read findings
- Better uncertainty handling than local models

### Drawbacks

- Highest cost in testing
- Initially produced truncated JSON
- Slightly more assertive than Claude when evidence is limited

### Example

Output:

```text
Potential brute-force activity detected.
```

Better than Qwen, but still more confident than the available evidence supports.

---

## Claude Sonnet 5.5

### Benefits

- Best cost-to-quality ratio
- Strong ATT&CK interpretation
- Excellent handling of uncertainty
- Consistent JSON generation
- High-quality investigation guidance

### Drawbacks

- Slightly less detailed than Opus

### Example

Output:

```text
Alert data alone does not confirm a successful login or compromise.
```

---

## Claude Opus 5.5

### Benefits

- Highest-quality investigations
- Best security reasoning
- Best ATT&CK interpretation
- Most analyst-like output

### Drawbacks

- Higher cost than Sonnet
- More verbose output

### Example

Output:

```text
EICAR is a standard antivirus test file, so this likely reflects AV testing.
```

---

# Structured Output Reliability

All models were evaluated using a Pydantic schema:

```python
class AlertAnalysis(BaseModel):
    summary: str
    evidence: list[str]
    conclusions: list[str]
    first_triage_action: str
    unknowns: list[str]
    missing_information: list[str]
```

Lessons learned:

- Pydantic validation immediately exposed malformed outputs.
- GPT-5 required output constraints to prevent truncated JSON.
- Structured outputs significantly improved reliability compared to free-form responses.

---

# Cost Efficiency

| Model | Cost | Recommendation |
|---------|---------:|---------|
| Qwen2.5-Coder-14B | $0.00 | Best free/local option |
| GPT-5 | $0.10 | Good quality, highest cost |
| Claude Sonnet 5.5 | $0.03 | Best overall value |
| Claude Opus 5.5 | $0.07 | Highest quality |

---

# Conclusion

### Best Overall Value

**Claude Sonnet 5.5**

Delivered nearly Opus-level security reasoning at less than half the cost and produced the best balance of:

- Accuracy
- Cost
- ATT&CK interpretation
- Hallucination resistance
- Structured output quality

### Best Quality

*Claude Opus 5.5**

Produced the strongest analyst-style investigations and the most accurate interpretation of security alerts.

### Best Local Model

**Qwen2.5-Coder-14B**

Provided acceptable security investigations at zero token cost and remains an excellent option for privacy-focused local deployments.