"""
Unit tests for MuleRingDetector.
"""

import pytest
import pandas as pd
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.graph_detector import MuleRingDetector
from data.generate_transactions import generate_synthetic_transactions


@pytest.fixture
def sample_df():
    """Small deterministic dataset for tests."""
    data = {
        "tx_id": ["t1", "t2", "t3", "t4", "t5", "t6", "t7", "t8"],
        "src_account": ["A1", "A2", "A3", "A4", "A1", "A5", "A6", "A7"],
        "dst_account": ["M1", "M1", "M1", "M1", "B1", "M1", "M1", "M1"],
        "amount": [1200.0, 800.0, 950.0, 1100.0, 5000.0, 700.0, 600.0, 900.0],
        "timestamp": pd.date_range("2025-01-01", periods=8, freq="h"),
        "device_id": ["D1", "D1", "D1", "D2", "D3", "D1", "D1", "D1"],
        "ip_address": ["IP1", "IP1", "IP1", "IP2", "IP3", "IP1", "IP1", "IP1"],
        "beneficiary_id": ["M1", "M1", "M1", "M1", "B1", "M1", "M1", "M1"],
        "is_fraud": [1, 1, 1, 1, 0, 1, 1, 1],
        "fraud_type": ["fan_in"] * 4 + [None] + ["fan_in"] * 3
    }
    return pd.DataFrame(data)


def test_graph_build(sample_df):
    detector = MuleRingDetector(sample_df)
    assert detector.G.number_of_nodes() > 0
    assert detector.G.number_of_edges() > 0
    assert "M1" in detector.G.nodes


def test_fan_in_detection(sample_df):
    detector = MuleRingDetector(sample_df)
    fan_ins = detector.detect_fan_in(min_in_degree=3, max_out_degree=2, min_amount=1000)
    assert len(fan_ins) >= 1
    centers = [r["center"] for r in fan_ins]
    assert "M1" in centers


def test_shared_device_detection(sample_df):
    detector = MuleRingDetector(sample_df)
    shared = detector.detect_shared_device_ip(min_accounts=3)
    assert len(shared) >= 1
    devices = [s["key"] for s in shared if s["type"] == "shared_device"]
    assert "D1" in devices


def test_feature_computation(sample_df):
    detector = MuleRingDetector(sample_df)
    feats = detector.compute_account_features()
    assert not feats.empty
    assert "fan_in_score" in feats.columns
    assert "account" in feats.columns


def test_run_all(sample_df):
    detector = MuleRingDetector(sample_df)
    results = detector.run_all_detections()
    assert "fan_in" in results
    assert "shared_device_ip" in results
    assert isinstance(results["fan_in"], list)


def test_risk_summary(sample_df):
    detector = MuleRingDetector(sample_df)
    detector.run_all_detections()
    summary = detector.get_risk_summary()
    assert isinstance(summary, pd.DataFrame)
