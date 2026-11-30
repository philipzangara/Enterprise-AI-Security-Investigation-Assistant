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
| Claude Sonnet 5.5 | $0.03 | 9/10 | 9/10 | ✅ | 9.5/10 |
| Claude Opus 5.5 | $0.07 | 9.5/10 | 9.5/10 | ✅ | 9.5/10 |

*GPT-5 initially produced truncated JSON until output constraints were added.

---

# Key Findings

## Qwen2.5-Coder-14B

### Benefits

- Zero API cost and runs locally
- Fast response times
- Reliable JSON formatting once constrained
- Strong fit for homelab, air-gapped, or private deployments

### Drawbacks

- Higher tendency to over-infer from limited telemetry
- Frequently treats MITRE ATT&CK mappings as confirmed activity
- Less consistent at stating uncertainty when evidence is incomplete

### Example
- **Alert:** `MITRE T1110`
- **Model Output:** `"Brute force attack detected on MySQL server."`
- **Assessment:** The alert alone does not confirm a successful attack or compromise.
---

## GPT-5

### Benefits

- Strong structured output generation
- Clear, concise triage recommendations
- Better uncertainty handling than local baseline models

### Drawbacks

- Highest cost in this evaluation batch
- Initially produced truncated JSON before output constraints were tightened
- Slightly more assertive than Claude when evidence is ambiguous

### Example

- **Model Output:** `"Potential brute-force activity detected."`
- **Assessment:** More cautious than Qwen, though still slightly more certain than the underlying alert evidence supports.

---

## Claude Sonnet 5.5

### Benefits

- Best overall value (strong reasoning at lower cost than Opus)
- Accurate MITRE ATT&CK technique and tactic interpretation
- Well-calibrated handling of unknowns and ambiguity
- Consistent structured JSON output

### Drawbacks

- Slightly less granular investigation detail than Claude Opus 5.5

### Example

- **Model Output:** `"Alert data alone does not confirm a successful login or compromise."`

---

## Claude Opus 5.5

### Benefits

- Highest overall investigation quality and security reasoning
- Strongest nuance in ATT&CK context and analyst-style explanations

### Drawbacks

- Higher token cost than Sonnet
- More verbose responses

### Example

- **Model Output:** `"EICAR is a standard antivirus test file, so this likely reflects AV testing."`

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

Key Takeaways:

- Pydantic validation immediately caught malformed or incomplete fields before downstream use.
- Enforcing explicit output constraints resolved truncated JSON responses in GPT-5.
- Structured outputs significantly improved reliability.
- Requiring *unknowns* and *missing_information* encouraged analysts to verify log evidence rather than rely on model assumptions.

---

# Cost Efficiency

| Model | Cost (5 Alerts) | Best Fit |
|---------|---------:|---------|
| Qwen2.5-Coder-14B | $0.00 | Local, private, or zero-egress environments |
| GPT-5 | $0.10 | High-clarity structured summaries where cost is secondary |
| Claude Sonnet 5.5 | $0.03 | Best balance of cost, speed, and investigation quality |
| Claude Opus 5.5 | $0.07 | Deepest reasoning on high-priority or complex alerts |

---

# Conclusion

### Best Overall Value

**Claude Sonnet 5.5**

Delivers near-Opus security reasoning and calibrated uncertainty at less than half the cost of Opus.

### Best Quality

**Claude Opus 5.5**

Produces the most thorough analyst-style reasoning and nuanced alert interpretation.

### Best Local Model

**Qwen2.5-Coder-14B**

Provides practical baseline triage at zero token cost for local and privacy-sensitive setups.