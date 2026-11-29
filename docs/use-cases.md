# Use Cases

This document describes the supported Version 1 workflows for the Enterprise AI Security Investigation Assistant.

---

## Alert Investigation

Analyze Microsoft Sentinel alerts and generate a structured security investigation.

Input:

```text
SOC-BUILD-PERSIST-RUNKEY-T1547.001
```

Output:

```text
Summary
Evidence
Conclusions
First Triage Action
Unknowns
Missing Information
```

---

## MITRE ATT&CK Enrichment

Enrich ATT&CK technique identifiers observed in Sentinel alerts.

Input:

```text
T1110
```

Output:

```text
Technique: Brute Force
Tactic: Credential Access
```

---

## Brute Force Analysis

Analyze alerts associated with ATT&CK T1110.

Example Alert:

```text
Cyber-Defense-Final-MySQLpsw27
```

Example Output:

```text
Potential brute-force activity detected.

Unknowns:
- Source IP addresses
- Targeted accounts
- Whether authentication succeeded
```

---

## Persistence Analysis

Analyze registry Run Key persistence alerts.

Example Alert:

```text
SOC-BUILD-PERSIST-RUNKEY-T1547.001
```

Example Output:

```text
Possible persistence activity detected.

Recommended First Triage Action:
Review the registry key write event and identify
the writing process and user.
```

---

## Identity Discovery Analysis

Analyze ATT&CK discovery activity.

Example Alert:

```text
SOC-BUILD-DISCOVERY-IDENT-T1033
```

Example Output:

```text
Potential user discovery activity detected.

Unknowns:
- Executing account
- Command used
- Whether activity was authorized
```

---

## Structured JSON Export

Generate machine-readable investigation results.

Command:

```powershell
python main.py --json
```

Output:

```json
{
  "alert_name": "...",
  "hosts": [],
  "accounts": [],
  "ips": [],
  "techniques": [],
  "analysis": {
    "summary": "...",
    "evidence": [],
    "conclusions": []
  }
}
```

Use Cases:

- IOC extraction
- Automation workflows
- API integration
- Investigation archiving

---

## Model Evaluation

Compare investigation quality across multiple models.

Tested Models:

- Qwen2.5-Coder-14B-Instruct
- GPT-5
- Claude Sonnet 5.5
- Claude Opus 5.5

Evaluation Areas:

- Accuracy
- ATT&CK interpretation
- Hallucination resistance
- Structured output quality
- Cost efficiency

See:

```text
docs/model-evaluation.md
```

---

## Local-Only Security Analysis

Run the complete investigation workflow without external AI services.

Example:

```powershell
python main.py
```

Model:

```text
Qwen2.5-Coder-14B-Instruct
```

Benefits:

- No API cost
- Privacy-preserving
- Homelab-friendly deployment