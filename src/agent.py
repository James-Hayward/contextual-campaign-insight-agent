from pydantic import BaseModel, Field
from pydantic_ai import Agent
from tools import detect_campaign_anomalies, get_category_performance

class CampaignRecommendation(BaseModel):
    top_performing_category: str = Field(description="Best contextual category by ROAS and CTR.")
    anomalies_flagged: list[str] = Field(description="Campaign IDs with abnormal spend or CTR drops.")
    budget_reallocation_action: str = Field(description="Data-backed budget shift recommendation.")
    confidence_score: float = Field(ge=0.0, le=1.0, description="Confidence score between 0 and 1.")

agent = Agent(
    "google:gemini-3.5-flash-lite",
    output_type=CampaignRecommendation,
    system_prompt="You are a Data Scientist on a contextual advertising Insights team. Always call both data tools before writing your recommendation.",
)

@agent.tool_plain
def fetch_category_performance() -> str:
    return get_category_performance()

@agent.tool_plain
def check_campaign_anomalies() -> str:
    return detect_campaign_anomalies()

if __name__ == "__main__":
    print("Running agent...")
    result = agent.run_sync("Analyse the current contextual ad campaign dataset and provide an executive recommendation.")
    print(result.output.model_dump_json(indent=2))
