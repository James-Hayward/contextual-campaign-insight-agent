delete_me = 0
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path('src').resolve()))

from generate_data import generate_sample_campaigns
from tools import detect_campaign_anomalies, get_category_performance

def test_tools_end_to_end(tmp_path):
    test_csv = tmp_path / 'test_campaigns.csv'
    generate_sample_campaigns(output_path=str(test_csv))
    anomalies = json.loads(detect_campaign_anomalies(csv_path=str(test_csv)))
    assert [row['campaign_id'] for row in anomalies] == ['CMP-1059', 'CMP-1060']
    summary = json.loads(get_category_performance(csv_path=str(test_csv)))
    assert len(summary) == 5
    assert summary.pop(0)['contextual_category'] == 'Automotive & EV Tech'
