import pandas as pd

DEFAULT_CSV_PATH = 'data/sample_campaigns.csv'

def get_category_performance(csv_path: str = DEFAULT_CSV_PATH) -> str:
    df = pd.read_csv(csv_path)
    summary = (
        df.groupby('contextual_category', as_index=False)
        .agg(total_campaigns=('campaign_id', 'count'), avg_ctr=('ctr', 'mean'), avg_vcr=('video_completion_rate', 'mean'), total_spend_eur=('spend_eur', 'sum'), avg_roas=('roas', 'mean'))
        .sort_values(by='avg_roas', ascending=False)
    )
    return summary.round(4).to_json(orient='records', indent=2)

def detect_campaign_anomalies(csv_path: str = DEFAULT_CSV_PATH) -> str:
    df = pd.read_csv(csv_path)
    anomalies = df[(df['spend_eur'] > 3500) & (df['ctr'] < 0.005)]
    cols = ['campaign_id', 'contextual_category', 'ad_format', 'spend_eur', 'ctr', 'roas']
    return anomalies[cols].to_json(orient='records', indent=2)
