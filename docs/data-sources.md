# Data Sources

This document describes the data sources currently used by the Enterprise AI Security Investigation Assistant.

---

# Overview

| Data Source | Purpose | Status |
|------------|----------|----------|
| SecurityAlert | Security alert ingestion and analysis | ✅ Implemented |
| MITRE ATT&CK Knowledge Base | ATT&CK enrichment and context | ✅ Implemented |

---

# SecurityAlert

## Purpose

SecurityAlert is the primary data source for the application.

Alerts are retrieved from Microsoft Sentinel and normalized into a consistent schema before being analyzed by the LLM.

## Key Fields

### Alert Metadata

- AlertName
- AlertSeverity
- Status
- Description
- ProviderName
- AlertLink

### ATT&CK Context

- Techniques

### Normalized Entities

- Hosts
- Accounts
- IP Addresses

## Example Alert Types

### Brute Force

```text
Cyber-Defense-Final-MySQLpsw27
```

### Registry Run Key Persistence

```text
SOC-BUILD-PERSIST-RUNKEY-T1547.001
```

### Identity Discovery

```text
SOC-BUILD-DISCOVERY-IDENT-T1033
```

### Data Staging

```text
SOC-BUILD-COLLECT-DATASTAGED-T1074
```

---

# MITRE ATT&CK Knowledge Base

## Purpose

Provides enrichment for ATT&CK technique identifiers observed in Sentinel alerts.

The application uses a local ATT&CK dataset to enrich technique IDs with:

- Technique name
- ATT&CK tactics
- Investigation context

## Example Enrichment

Input:

```text
T1110
```

Output:

```text
Brute Force
Credential Access
```

---

# Version 1 Data Flow

```text
SecurityAlert
      ↓
Normalization
      ↓
MITRE ATT&CK Enrichment
      ↓
LLM Analysis
      ↓
Pydantic Validation
      ↓
Structured Investigation
```

---

# Version 1 Scope

Implemented:

✅ SecurityAlert

✅ MITRE ATT&CK Knowledge Base

Not Implemented:

❌ SecurityIncident

❌ DeviceProcessEvents

❌ DeviceLogonEvents

❌ Microsoft Defender XDR telemetry

❌ Threat Intelligence feeds

---

# Future Data Sources

Potential future enhancements:

- SecurityIncident
- DeviceProcessEvents
- DeviceLogonEvents
- DeviceNetworkEvents
- ThreatIntelIndicators
- AuditLogs
- CloudAppEvents

These data sources are intentionally excluded from Version 1 to keep the project focused on alert analysis and ATT&CK enrichment.