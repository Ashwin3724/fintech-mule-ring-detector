# 🕵️ Money Mule Ring Detector

**Graph-based fraud ring detection for FinTech portfolio**

Detects coordinated money mule activity using transaction graphs: fan-in collection points, fan-out dispersal, smurfing (sub-threshold structuring), shared device/IP linkage, and mule activity bursts.

---

## What It Does

Given a stream of payment transactions, the system builds a directed graph of account-to-account flows and applies multiple structural and temporal detectors:

| Pattern | Signal |
|---------|--------|
| **Fan-In** | Many sources → few collection (mule) accounts |
| **Fan-Out** | One source → many destinations (layering / dispersal) |
| **Smurfing** | High volume of small transactions under reporting thresholds |
| **Shared Device / IP** | Multiple accounts controlled from the same device or IP |
| **Mule Burst** | Sudden spike in velocity and volume from an account |

Risk scores are aggregated per account and surfaced in a dark-themed Streamlit dashboard with KPI cards, interactive tables, and Plotly charts.

---

## Architecture (Text Diagram)

```
[Synthetic Tx Generator] → [CSV]
        ↓
[MuleRingDetector]
   ├─ NetworkX DiGraph builder
   ├─ Feature computation (degree, flow, device/IP)
   ├─ Pattern detectors:
   │    • Fan-In (collection)
   │    • Fan-Out (dispersal)
   │    • Smurfing (sub-threshold)
   │    • Shared Device / IP
   │    • Mule Burst (velocity)
   └─ Risk aggregation
        ↓
[Streamlit Dashboard]  (dark fintech UI + Plotly)
```

---

## Tech Stack

- **Python 3.10+**
- **NetworkX** – graph construction & analytics
- **Pandas / NumPy** – data handling
- **Streamlit** – interactive dashboard
- **Plotly** – charts
- **Pytest** – unit tests

No external paid APIs required. All data is synthetic.

---

## How to Run

```bash
# 1. Clone & enter
cd fintech-mule-ring-detector

# 2. Install
pip install -r requirements.txt

# 3. One-command launch (generates data if missing)
python main.py

# Or explicit steps:
python main.py --generate   # create data/transactions.csv
python main.py --test       # run unit tests
streamlit run app/streamlit_app.py
```

---

## Demo Screenshots (Description)

- **Landing / KPI row**: Dark gradient background, neon cyan/purple accents, 5 metric cards (Transactions, Accounts, Rings Detected, High-Risk Accounts, Planted Fraud Tx).
- **Risk Overview tab**: Ranked table with risk badges, risk score histogram.
- **Graph Patterns tab**: Bar chart of detection counts by type + NetworkX stats.
- **Detection Details**: Expandable cards per ring with JSON payload and risk coloring.
- **Account Features**: Scatter of fan-in vs fan-out scores sized by transaction count.

---

## Project Structure

```
fintech-mule-ring-detector/
├── app/
│   └── streamlit_app.py      # Dashboard
├── src/
│   └── graph_detector.py     # Core detection engine
├── data/
│   ├── generate_transactions.py
│   └── transactions.csv      # Generated on first run
├── tests/
│   └── test_detector.py
├── main.py                   # CLI entry point
├── requirements.txt
├── .env.example
└── README.md
```

---

## Future Improvements

- Integrate real-time streaming (Kafka / Redis Streams) instead of batch CSV.
- Add community detection (Louvain / Label Propagation) for larger rings.
- Export alerts to webhook / Slack / case management system.
- Model explainability layer (why this account scored high).
- Deploy as FastAPI + separate frontend for production use.
- Add more sophisticated temporal motifs and cycle detection.

---

## License

MIT – portfolio / educational use. Synthetic data only. Do not use with real customer data without proper compliance review.
