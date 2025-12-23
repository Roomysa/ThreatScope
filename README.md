# ThreatScope — Explainable OSINT Intelligence Engine

ThreatScope is a modular, explainable OSINT intelligence engine designed to analyze **one entity at a time** (email, username, IP address, or domain) and produce **evidence-based signals with explicit uncertainty**.

The system is intentionally designed to avoid automatic identity linking, overconfident attribution, or hidden assumptions. Instead, ThreatScope focuses on **signal transparency, scoped analysis, and confidence reasoning**.

---

## 🎯 Problem Statement

Most OSINT tools and platforms suffer from at least one of the following issues:

- Automatic correlation without user intent
- Hidden confidence and black-box scoring
- Identity assumptions presented as facts
- Overwhelming outputs that reduce analyst trust

ThreatScope addresses these issues by enforcing **scope discipline** and treating OSINT as a **reasoning problem**, not a data collection problem.

---

## 🧠 Design Philosophy

ThreatScope is built on four core principles:

### 1. Scope Discipline
- The system analyzes only the entity explicitly provided by the user.
- No automatic expansion to related entities is performed.

### 2. Explainability Over Verdicts
- The system never labels an entity as *malicious* or *safe*.
- Outputs represent **evidence strength**, not conclusions.

### 3. Uncertainty as a First-Class Concept
- Conflicting indicators are explicitly highlighted.
- Missing evidence is clearly reported.

### 4. Analyst-in-the-Loop
- The system supports investigation and reasoning.
- Final judgment remains with the analyst.

---

## 🧩 System Architecture

ThreatScope follows a layered architecture with strict separation of concerns:

CLI / Frontend
↓
Core OSINT Engine
↓
Confidence & Explanation Engine
↓
Entity Intelligence Modules
↓
Signal Models


Each layer has a single responsibility and does not introduce assumptions into other layers.

---

## ⚙️ Core OSINT Engine

The Core OSINT Engine acts as the orchestration layer:

- Routes input to the correct intelligence module
- Enforces single-entity scope
- Collects signals, warnings, and errors
- Invokes confidence analysis
- Produces clean, scoped output

The engine never performs correlation or attribution.

---

## 📊 Confidence & Contradiction Engine

ThreatScope includes an explainable confidence engine that:

- Computes evidence strength using signal **weight**, **reliability**, and **freshness**
- Produces confidence bands: **LOW / MEDIUM / HIGH**
- Detects contradictory indicators
- Highlights missing evidence

Confidence represents **strength of available evidence**, not ground truth.

---

## 🔍 Intelligence Modules

Each module operates independently and produces structured signals.

### Email Intelligence
- Breach exposure analysis using public and authenticated sources
- No assumption of account ownership

### Username Intelligence
- Pattern analysis
- Passive presence verification on public platforms
- No social media scraping

### IP Reputation Intelligence
- AbuseIPDB (human-reported abuse data)
- VirusTotal (multi-engine observation)
- Signals treated independently

### Domain / Phishing Intelligence
- Domain age analysis (RDAP)
- Pattern-based risk indicators
- DNS resolution behavior
- VirusTotal domain reputation

## 🔄 Module Execution Model

ThreatScope executes intelligence modules in a **fail-soft, source-independent manner**:

- Each module runs independently
- Failure of one data source does not stop execution
- Partial results are returned with explicit warnings
- Missing API keys are treated as non-fatal conditions

This ensures:
- Maximum signal recovery
- Transparent data gaps
- No silent failure modes

---

## 🧠 Signal Model

Each signal contains:

- `signal_type`
- `source`
- `weight`
- `reliability`
- `freshness`
- `explanation`

This ensures transparency, auditability, and explainable reasoning.

---

## 🖥️ Usage (CLI)

```bash
python3 main.py email test@example.com
python3 main.py username johndoe
python3 main.py ip 8.8.8.8
python3 main.py domain example.com


