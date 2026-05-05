# Byzantine-Robust Federated Intrusion Detection for Critical Infrastructure

## 🔍 Problem Statement
Critical infrastructure systems (water treatment, power grids, etc.) are vulnerable to cyber-physical attacks. Traditional centralized intrusion detection systems (IDS) struggle with:
- Data privacy constraints
- Poor generalization to unseen attacks
- Vulnerability to model poisoning in collaborative learning

This project proposes a robust IDS using deep learning and sets the foundation for federated, Byzantine-resilient detection.

---

## 📊 Dataset
- Dataset: BATADAL (Water Distribution System)
- Type: Multivariate time-series (sensor + actuator data)
- Labels: Normal (0), Attack (1)

---

## 🧠 Methodology

### 1. Data Preprocessing
- Time-based split (no leakage)
- Feature scaling using StandardScaler
- Minimal feature engineering (lag1, diff1)

### 2. Sequence Modeling
- Sequence length: 48
- Sequence label: max(label in window)

### 3. Model Architecture
- Transformer Encoder (2 blocks)
- Multi-head attention
- Dense classification head

### 4. Training Strategy
- Class-weight balancing
- Early stopping
- No data leakage
- Threshold tuning for optimal F1

---

## 📈 Results

| Metric | Value |
|------|------|
| F1 Score | **0.64 – 0.66** |
| Precision | ~0.62 |
| Recall | ~0.67 |
| Accuracy | ~0.65 |

### Key Insight:
- Model generalizes well to unseen attack scenarios
- Balanced detection performance
- Maximum theoretical F1 ≈ 0.70

---

## 📊 Visualizations
- Confusion Matrix
- Precision-Recall Curve
- F1 vs Threshold Curve

---

## 📦 Files
- `transformer_ids_model.h5` — trained model
- `scaler.pkl` — preprocessing scaler
- `test_predictions.csv` — predictions
- `metrics.txt` — evaluation report
- `figures/` — plots

---

## 🚀 Future Work
- Federated Learning (multi-node IDS)
- Byzantine attack resilience (Krum, Median)
- Real-time deployment

---

## 👨‍💻 Authors
- Team of 4 (CSE, ISE, Chemical, IEM)

---

## 📌 Conclusion
This work demonstrates a robust and generalizable IDS for industrial systems, forming the baseline for secure federated intrusion detection.