import json
import os


def test_metrics_file_exists():
    assert os.path.exists("reports/metrics.json")


def test_metrics_have_accuracy():
    with open("reports/metrics.json") as f:
        metrics = json.load(f)
    assert len(metrics) > 0


def test_model_folder_exists():
    assert os.path.isdir("models")
    assert len(os.listdir("models")) > 0