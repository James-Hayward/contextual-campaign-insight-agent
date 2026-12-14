# Contextual Campaign Insight Agent

An automated commercial insights prototype built with **Python**, **pandas**, and **PydanticAI** that combines deterministic data analysis tools with LLM tool calling and schema-validated structured outputs to evaluate contextual advertising performance across Web and Connected TV (CTV) formats.

---

## Why This Architecture?
Standard LLM prompts frequently hallucinate arithmetic or return inconsistent prose when asked to analyse tabular performance data. This agent separates **computation** from **synthesis**:
1. **Deterministic Tool Execution (`pandas`):** All aggregations, ROAS comparisons, and statistical anomaly checks run in tested Python functions--never inside LLM token generation.
2. **Schema-Enforced Structured Outputs (`Pydantic` / `PydanticAI`):** The agent's final commercial report is validated against a strict `CampaignRecommendation` Pydantic model, guaranteeing machine-readable JSON output ready for downstream BI pipelines or automated alerts.

---

## Architecture

```mermaid
flowchart TD
    A[("Campaign Performance CSV<br/>(60 Web & CTV Contextual Campaigns)")] --> B["Deterministic Python Tools (pandas)"]
    B --> C["get_category_performance()<br/>Aggregates CTR, VCR & ROAS by Vertical"]
    B --> D["detect_campaign_anomalies()<br/>Flags High-Spend / Sub-0.3% CTR Outliers"]
    C --> E{"PydanticAI Agent<br/>(gemini-3.5-flash-lite + Tool Calling)"}
    D --> E
    E --> F["CampaignRecommendation Schema<br/>(Pydantic v2 Validation)"]
    F --> G(["Validated Executive JSON Brief"])

    style A fill:#1e293b,stroke:#38bdf8,color:#f8fafc
    style E fill:#0f172a,stroke:#a855f7,color:#f8fafc
    style G fill:#064e3b,stroke:#34d399,color:#f8fafc
```

---

## Tech Stack
* **Agent Framework & Validation:** `PydanticAI`, `Pydantic v2`
* **Data Processing:** `Python 3.11+`, `pandas`
* **Testing & Quality:** `pytest`

---

## Repository Structure

```text
├─ data/
│   └─ sample_campaigns.csv      # 60 simulated Web & CTV contextual ad campaigns (with injected anomalies)
├─ src/
│   ├─ generate_data.py          # Reproducible synthetic dataset generator
│   ├─ tools.py                  # Deterministic pandas aggregation & anomaly-detection tools
│   └─ agent.py                  # PydanticAI agent definition, tool registration & structured schema
╠─ tests/
    └─ test_tools.py             # Unit tests verifying metric calculations & anomaly detection
攜─ requirements.txt
└─ README.md
```

---

## Quickstart

1. **Clone & install dependencies:**
   ```bash
   git clone https://github.com/<your-username>/contextual-campaign-insight-agent.git
   cd contextual-campaign-insight-agent
   pip install -r requirements.txt
   ```
2. **Generate the dataset & run unit tests:**
   ```bash
   python src/generate_data.py
   pytest
   ```
3. **Run the insight agent:**
   ```bash
   set GEMINI_API_KEY="your-api-key"   # Or export GEMINI_API_KEY="your-api-key" on Mac/Linux
   python src/agent.py
   ```

---

## Example Structured Output

```json
{
  "top_performing_category": "Automotive & EV Tech",
  "anomalies_flagged": [
    "CMP-1059",
    "CMP-1060"
  ],
  "budget_reallocation_action": "Pause campaigns CMP-1059 and CMP-1060 due to abnormal spend and CTR drops (sub-0.3% CTR, ROAS < 1.0). Reallocate freed budget from underperforming Home & Lifestyle and Personal Finance segments into the top-performing Automotive & EV Tech category (avg ROAS 3.83, avg CTR 2.24%).",
  "confidence_score": 0.95
}
```
