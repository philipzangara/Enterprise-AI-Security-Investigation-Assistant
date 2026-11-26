# Enterprise AI Security Investigation Assistant
![CI](https://github.com/philipzangara/Enterprise-AI-SOC-Assistant/actions/workflows/mypy.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Mypy](https://img.shields.io/badge/mypy-passing-blue)
![MITRE ATT&CK](https://img.shields.io/badge/MITRE-ATT%26CK-red)
![LLM](https://img.shields.io/badge/LLM-Local%20%2B%20Cloud-green)

## Recruiter Snapshot
 
This project demonstrates:
 
- Microsoft Sentinel alert ingestion and normalization
- MITRE ATT&CK enrichment using the official ATT&CK framework
- AI-assisted security alert investigation and triage
- Structured AI outputs with Pydantic validation
- Local (Qwen) and cloud (Claude/GPT/Gemini) model integration
- LLM evaluation, prompt engineering, and hallucination reduction
- Python unit testing (pytest), static analysis (mypy), and CI/CD automation

## Overview

Enterprise AI Security Investigation Assistant is a local AI-powered application designed to assist security analysts with alert triage, incident investigation, detection analysis, and MITRE ATT&CK enrichment.

The project integrates Microsoft Sentinel security data, Microsoft Defender XDR alerts, retrieval-augmented generation (RAG), and local large language models (LLMs) to provide explainable, analyst-focused summaries and recommendations.

The primary goal is to reduce the time required to understand security alerts while maintaining analyst oversight and preserving security boundaries through a read-only architecture.

---

## Problem Statement

Security analysts frequently spend time manually:

- Reviewing alerts and incidents
- Understanding detection logic
- Mapping activity to MITRE ATT&CK techniques
- Interpreting KQL detection queries
- Correlating information across multiple security platforms

This project provides an AI-assisted workflow that transforms raw security telemetry into understandable investigation summaries while maintaining transparency and human decision-making.

---

## Objectives

- Explain security alerts in plain language
- Summarize incidents and affected assets
- Interpret detection logic and KQL analytics rules
- Provide MITRE ATT&CK context and enrichment
- Demonstrate secure integration of enterprise security data with AI systems
- Evaluate local LLM performance for security operations use cases

---

## Core Features

### Alert Explanation

Convert raw Sentinel and Defender alerts into analyst-friendly summaries.

Example:

```text
What happened?
Who was affected?
What MITRE techniques apply?
What actions should be taken?
```

---

### Incident Summarization

Generate consolidated summaries from Microsoft Sentinel incidents.

Example:

```text
Incident Overview
Affected Hosts
Severity
MITRE Tactics
Recommended Next Steps
```

---

### Detection Rule Analysis

Explain why an alert triggered and describe the detection logic in understandable language.

Example:

```text
Detection Purpose
Trigger Conditions
Observed Evidence
Potential Risk
```

---

### MITRE ATT&CK Enrichment

Provide context for ATT&CK techniques observed in alerts and incidents.

Example:

```text
T1110.001
Password Guessing

T1059.001
PowerShell
```

---

## Architecture

```text
Microsoft Sentinel
        │
        ▼
 Alert / Incident Retrieval
        │
        ▼
 Data Normalization Layer
        │
        ▼
 Retrieval Layer (MITRE Knowledge Base)
        │
        ▼
 Local LLM
        │
        ▼
 Analyst Summary & Recommendations
```

---

## Technology Stack

### AI

- Local LLM (Qwen, Llama, or equivalent)
- Retrieval-Augmented Generation (RAG)
- LlamaIndex

### Backend

- Python
- FastAPI (planned)

### Data Sources

- Microsoft Sentinel
- Microsoft Defender XDR
- MITRE ATT&CK Framework

### Security

- Read-only data access
- Source-grounded responses
- Human-in-the-loop decision making

---

## Current Scope

Version 1 focuses on:

- Alert explanation
- Incident summarization
- Detection explanation
- MITRE ATT&CK enrichment

The following capabilities are intentionally out-of-scope:

- Automated response actions
- Incident modification
- Alert closure
- SOAR orchestration
- Autonomous investigations

---

## Security Considerations

The system follows several design principles:

- Read-only access to security data
- No autonomous remediation actions
- Analyst review required for all decisions
- Retrieval-grounded responses where possible
- Least privilege access model

---

## Learning Goals

This project is intended to demonstrate practical experience with:

- Enterprise AI application development
- AI agents and orchestration
- Retrieval-Augmented Generation
- Local LLM deployment
- Security-focused AI workflows
- Microsoft security platforms
- AI governance and security controls

---

## Project Status

🚧 Active Development

Current milestone:

- [ ] Build data extraction pipeline
- [ ] Normalize Sentinel alerts
- [ ] Generate AI alert summaries
- [ ] Implement MITRE enrichment
- [ ] Build detection explanation engine
- [ ] Add evaluation framework

---

## Disclaimer

This project is intended for research, education, and portfolio development purposes.

AI-generated outputs should be reviewed by a qualified analyst before being used for operational decision-making.
