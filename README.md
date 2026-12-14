Contextual Campaign Insight Agent

An automated commercial insights prototype built with Python, pandas, and PydanticAI that combines deterministic data analysis tools with LLM tool calling and schema-validated structured outputs to evaluate contextual advertising performance across Web and Connected TV (CTV) formats.

Why This Architecture?

Standard LLM prompts frequently hallucinate arithmetic or return inconsistent prose when asked to analyse tabular performance data. This agent separates computation from synthesis:
1. Deterministic Tool Execution (pandas): All aggregations, ROAS comparisons, and statistical anomaly checks run in tested Python functions—never inside LLM token generation.
2. Schema-Enforced Structured Outputs (Pydantic / PydanticAI): The agent's final commercial report is validated against a strict CampaignRecommendation Pydantic model, guaranteeing machine-readable JSON output ready for downstream BI pipelines or automated alerts.

Architecture

Show Code
Download diagram SVG

Tech Stack

• Agent Framework & Validation: PydanticAI, Pydantic v2
• Data Processing: Python 3.11+, pandas
• Testing & Quality: pytest

Repository Structure

Show Code
Download diagram SVG

Quickstart

1. Clone & install dependencies:bash
git clone https://github.com/<your-username>/contextual-campaign-insight-agent.git
cd contextual-campaign-insight-agent
pip install -r requirements.txt
Use code with caution.
2. Generate the dataset & run unit tests:bash
python src/generate_data.py
pytest
Use code with caution.
3. Run the insight agent:bash
set GEMINI_API_KEY="your-api-key"   # Or export GEMINI_API_KEY="your-api-key" on Mac/Linux
python src/agent.py
Use code with caution.

Example Structured Output

json
{
  "top_performing_category": "Automotive & EV Tech",
  "anomalies_flagged": ["CMP-1059", "CMP-1060"],
  "budget_reallocation_action": "Pause campaigns CMP-1059 and CMP-1060 due to abnormal spend and CTR drops (sub-0.3% CTR, ROAS < 1.0). Reallocate freed budget from underperforming Home & Lifestyle and Personal Finance segments into the top-performing Automotive & EV Tech category (avg ROAS 3.83, avg CTR 2.24%).",
  "confidence_score": 0.95
}
Use code with caution.
