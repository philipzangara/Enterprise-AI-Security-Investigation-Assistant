# Enterprise AI Security Investigation Assistant

AI-assisted Microsoft Sentinel alert investigation using MITRE ATT&CK enrichment, structured LLM outputs, and model evaluation across local and cloud-hosted LLMs.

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

## Results

- Generates structured security investigations from Microsoft Sentinel alerts
- Enriches alerts with MITRE ATT&CK context
- Supports local and cloud-hosted LLMs
- Validates AI output using Pydantic schemas
- Evaluated across Qwen2.5-Coder-14B, GPT-5, Claude Sonnet 5.5, and Claude Opus 5.5
- Includes unit testing, static analysis, and CI automation

![Analysis Screenshot](docs/images/analysis-sample.png)

## Overview

Enterprise AI Security Investigation Assistant is a local AI-powered application designed to assist security analysts with alert triage, detection analysis, and MITRE ATT&CK enrichment.

The project integrates Microsoft Sentinel security data and local large language models (LLMs) to provide explainable, analyst-focused summaries and recommendations.

The primary goal is to reduce the time required to understand security alerts while maintaining analyst oversight and preserving security boundaries through a read-only architecture.

---

## Example Investigation JSON Output

```json
{
  "summary": "Medium-severity alert mapped to T1110 Brute Force on host corp-psw-27.",
  "evidence": [
    "MITRE T1110 Brute Force",
    "Host: corp-psw-27",
    "Severity: Medium"
  ],
  "conclusions": [
    "Potential brute-force activity detected",
    "Associated with host corp-psw-27"
  ],
  "first_triage_action": "Review authentication logs for failed logins.",
  "unknowns": [
    "Whether attempts succeeded",
    "Source IP addresses"
  ]
}
```
---

## Problem Statement

Security analysts frequently spend time manually:

- Reviewing alerts and incidents
- Understanding detection logic
- Mapping activity to MITRE ATT&CK techniques
- Correlating information across multiple security platforms

This project provides an AI-assisted workflow that transforms raw security telemetry into understandable investigation summaries while maintaining transparency and human decision-making.

---

## Objectives

- Explain security alerts in plain language
- Provide MITRE ATT&CK context and enrichment
- Demonstrate secure integration of enterprise security data with AI systems
- Evaluate local LLM performance for security operations use cases

---

## Core Features

### Structured AI Investigations

Generates validated security investigations containing:

- Summary
- Evidence
- Conclusions
- First Triage Action
- Unknowns
- Missing Information

All outputs are validated using Pydantic schemas before presentation.

### Microsoft Sentinel Alert Ingestion

Retrieves alert data from Microsoft Sentinel using the Azure Monitor Query SDK.

### Alert Normalization

Converts raw Sentinel alert data into a normalized schema, including:

- Hosts
- Accounts
- IP Addresses
- ATT&CK Techniques
- Alert Metadata

### MITRE ATT&CK Enrichment

Enriches ATT&CK technique IDs with:

- Technique Name
- ATT&CK Tactics
- Security Context

Example:

```text
T1110
Brute Force
Credential Access
```

---

## Architecture

```text
Microsoft Sentinel
        │
        ▼
 Alert Retrieval
        │
        ▼
 Alert Normalization
        │
        ▼
 MITRE ATT&CK Enrichment
        │
        ▼
 LLM Analysis
        │
        ▼
 Pydantic Validation
        │
        ▼
 Structured Investigation Output
```

---

## Technology Stack

### AI

- Qwen2.5-Coder-14B-Instruct (Local)
- Claude Sonnet 5.5
- Claude Opus 5.5
- GPT-5
- Structured outputs using Pydantic
- OpenRouter integration

### Backend

- Python

### Data Sources

- Microsoft Sentinel
- MITRE ATT&CK Framework

### Security

- Read-only data access
- Source-grounded responses
- Human-in-the-loop decision making

---

## Configuration

### Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

Authentication uses Azure DefaultAzureCredential and requires an authenticated Azure identity with permission to query the target Log Analytics workspace.

Login with to your Azure Log Analystics Workspace
```powershell
az login
```

Copy `.env.example` to `.env` and configure the required values.

### Example `.env`

```env
# LLM Provider

MODEL_PROVIDER=local

# Local Model

LOCAL_BASE_URL=http://127.0.0.1:9931/v1
LOCAL_MODEL=qwen2.5-coder-14b

# OpenRouter

OPENROUTER_API_KEY=YOUR_API_KEY
OPENROUTER_MODEL=anthropic/claude-opus-5.5

# LLM Settings

TEMPERATURE=0
MAX_TOKENS=3000

# Azure / Sentinel

WORKSPACE_ID=YOUR_WORKSPACE_ID
ALERT_LIMIT=5
```
---

## Usage

Run with a local model:

```powershell
python main.py
```

Run with OpenRouter:

```powershell
python main.py --openrouter --model anthropic/claude-sonnet-5.5
```

Export JSON:

```powershell
python main.py --json
```

Save JSON output:

```powershell
python main.py --json > investigations.json
```

---

## Current Scope

Version 1 focuses on:

- Alert ingestion
- Alert normalization
- MITRE ATT&CK enrichment
- AI-generated security investigations
- Structured JSON outputs
- Multi-model evaluation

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

## Model Evaluation 

| Model | Cost (5 Alerts) | Notes | 
|---------|---------:|---------| 
| Qwen2.5-Coder-14B | $0.00 | Best free/local option | 
| Claude Sonnet 5.5 | $0.03 | Best overall value | 
| Claude Opus 5.5 | $0.07 | Highest-quality investigations | 
| GPT-5 | $0.10 | Strong structured output | 

For detailed findings, including cost, accuracy, hallucination resistance,
and ATT&CK interpretation performance, see:

`docs/model-evaluation.md`

## Learning Goals

This project is intended to demonstrate practical experience with:

- Enterprise AI application development
- Local LLM deployment
- Security-focused AI workflows
- Microsoft security platforms
- AI governance and security controls

---

## Project Status

Version 1 Complete

Implemented Features

- [x] Sentinel alert ingestion
- [x] Alert normalization
- [x] MITRE ATT&CK enrichment
- [x] Structured Pydantic outputs
- [x] Local LLM support
- [x] OpenRouter integration
- [x] Unit testing with pytest
- [x] Static type checking with mypy
- [x] CI validation with GitHub Actions
- [x] Multi-model evaluation framework

---

## Disclaimer

This project is intended for research, education, and portfolio development purposes.

AI-generated outputs should be reviewed by a qualified analyst before being used for operational decision-making.
