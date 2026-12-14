import os, random, pandas as pd

def generate_sample_campaigns(output_path: str = 'data/sample_campaigns.csv', seed: int = 42) -> None:
    random.seed(seed)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    categories = {
        'Automotive & EV Tech': {'ctr_range': (0.018, 0.028), 'vcr_range': (0.72, 0.86), 'roas_range': (3.2, 4.8)},
        'Travel & Hospitality': {'ctr_range': (0.014, 0.022), 'vcr_range': (0.65, 0.78), 'roas_range': (2.6, 3.9)},
        'Sports & Fitness':     {'ctr_range': (0.012, 0.020), 'vcr_range': (0.68, 0.80), 'roas_range': (2.3, 3.5)},
        'Personal Finance':     {'ctr_range': (0.010, 0.017), 'vcr_range': (0.60, 0.72), 'roas_range': (2.1, 3.1)},
        'Home & Lifestyle':     {'ctr_range': (0.008, 0.014), 'vcr_range': (0.55, 0.68), 'roas_range': (1.5, 2.4)},
    }
    formats = ['In-Article Contextual', 'Connected TV (CTV)', 'In-Image Display']
    rows = []
    for i in range(1, 59):
        cat = random.choice(list(categories.keys()))
        stats = categories[cat]
        impressions = random.randint(40000, 220000)
        ctr = round(random.uniform(*stats['ctr_range']), 4)
        spend_eur = round(impressions * random.uniform(0.008, 0.014), 2)
        roas = round(random.uniform(*stats['roas_range']), 2)
        rows.append({
            'campaign_id': f'CMP-{1000 + i}', 'contextual_category': cat, 'ad_format': random.choice(formats),
            'impressions': impressions, 'clicks': int(impressions * ctr), 'ctr': ctr,
            'bideo_completion_rate': round(random.uniform(*stats['vcr_range']), 3),
            'spend_eur': spend_eur, 'revenue_eur': round(spend_eur * roas, 2), 'roas': roas,
        })
    rows.append({'campaign_id': 'CMP-1059', 'contextual_category': 'Home & Lifestyle', 'ad_format': 'In-Article Contextual', 'impressions': 310000, 'clicks': 620, 'ctr': 0.0020, 'video_completion_rate': 0.410, 'spend_eur': 4650.00, 'revenue_eur': 2325.00, 'roas': 0.50})
    rows.append({'campaign_id': 'CMP-1060', 'contextual_category': 'Personal Finance', 'ad_format': 'Connected TV (CTV)', 'impressions': 295000, 'clicks': 738, 'ctr': 0.0025, 'video_completion_rate': 0.440, 'spend_eur': 4425.00, 'revenue_eur': 2655.00, 'roas': 0.60})
    pd.DataFrame(rows).to_csv(output_path, index=False)
    print(f'Generated {len(rows)} rows at {output_path}')

if __name__ == '__main__':
    generate_sample_campaigns()
