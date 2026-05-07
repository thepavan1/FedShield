# Byzantine-Robust Federated Intrusion Detection for Critical Infrastructure

## 📌 Project Overview

Critical infrastructure systems such as water treatment plants, smart grids, manufacturing industries, and industrial IoT environments are increasingly vulnerable to sophisticated cyber-physical attacks. These systems rely on Industrial Control Systems (ICS), SCADA systems, sensors, actuators, and interconnected communication networks for continuous operation.

Traditional centralized Intrusion Detection Systems (IDS) face major limitations:
- Privacy concerns due to centralized data collection
- Poor adaptability to distributed industrial environments
- Weak robustness against malicious participants
- Difficulty in detecting stealthy and temporal cyber-physical attacks

This project presents a deep learning-based intrusion detection framework with the foundation for Byzantine-resilient federated learning for industrial cybersecurity applications.

The work focuses on:
- Cyber-physical intrusion detection
- Temporal anomaly learning
- Deep learning-based IDS
- Federated learning integration
- Byzantine attack resilience
- Robust aggregation mechanisms
- Industrial cybersecurity research

---

# 🎯 Objectives

1. To develop an AI-based intrusion detection system capable of identifying abnormal cyber-physical behavior in industrial environments.

2. To perform temporal anomaly detection using deep learning sequence models on multivariate industrial sensor data.

3. To design a federated learning-ready IDS architecture for privacy-preserving distributed learning.

4. To simulate Byzantine attacks and evaluate adversarial robustness in collaborative learning systems.

5. To implement robust aggregation strategies for improving reliability and resilience in federated intrusion detection.

---

# ⚠️ Problem Statement

Industrial systems controlling water distribution, power grids, manufacturing pipelines, and smart infrastructure are highly susceptible to cyber-attacks capable of manipulating sensors, actuators, and control processes.

Traditional IDS approaches struggle with:
- Highly imbalanced industrial datasets
- Temporal dependencies in attack behavior
- Privacy constraints in centralized training
- Poor generalization to unseen attacks
- Vulnerability to malicious federated clients

This project addresses these issues by proposing a Transformer-based temporal intrusion detection framework with federated learning extensions and Byzantine-resilient aggregation strategies.

---

# 🏭 Application Domains

The proposed system can be applied in:

- Water Treatment Plants
- Smart Power Grids
- Oil & Gas Monitoring Systems
- Industrial IoT Networks
- SCADA Systems
- Smart Manufacturing
- Chemical Industries
- Smart City Infrastructure

---

# 📊 Dataset Information

## Dataset Used
### BATADAL Dataset
(BATtle of the Attack Detection ALgorithms)

The BATADAL dataset is a publicly available industrial control system dataset designed for cyber-attack detection research in water distribution systems.

### Dataset Characteristics
- Multivariate time-series industrial data
- Realistic sensor and actuator readings
- Simulated cyber-attack scenarios
- Labeled attack and normal operational states

### Data Includes
- Pressure sensors
- Flow sensors
- Tank level measurements
- Pump operations
- Valve states
- Actuator signals

### Labels

| Label | Meaning |
|------|------|
| 0 | Normal Operation |
| 1 | Attack Condition |

---

# 🧠 System Architecture

```text
Industrial Sensor Data
        ↓
Data Preprocessing
        ↓
Feature Engineering
        ↓
Temporal Sequence Generation
        ↓
Transformer-Based IDS
        ↓
Threshold Optimization
        ↓
Intrusion Classification
        ↓
Federated Learning Simulation
        ↓
Byzantine Defense Mechanisms
```

---

# ⚙️ Methodology

## 1. Data Preprocessing

Industrial datasets contain noisy, imbalanced, and temporally dependent information. Multiple preprocessing steps were applied to improve learning quality.

### Preprocessing Steps
- Timestamp sorting
- Time-based splitting
- Missing value handling
- Feature normalization using StandardScaler
- Label generation
- Leakage prevention

### Why Time-Based Split?
Random splitting causes temporal leakage in industrial systems. Therefore:
- Earlier timestamps → Training
- Later timestamps → Validation/Test

This preserves realistic deployment conditions.

---

# 🛠️ Feature Engineering

Basic temporal feature engineering was performed to improve anomaly representation.

### Features Used
- Original sensor readings
- Lag-1 features
- Difference features
- Sliding sequence windows

### Example

```python
sensor_t
sensor_t-1
sensor_t - sensor_t-1
```

This helps capture:
- Sudden spikes
- Abrupt drops
- Operational drifts
- Temporal instability

---

# 🔄 Sequence Modeling

Industrial attacks evolve over time and cannot be effectively detected using isolated observations.

### Sequence Configuration

| Parameter | Value |
|------|------|
| Sequence Length | 48 |
| Window Type | Sliding Window |
| Label Strategy | Maximum Label in Window |

### Benefits
- Captures long-term temporal dependencies
- Detects evolving attacks
- Improves contextual anomaly understanding

---

# 🤖 Deep Learning Architecture

## Transformer-Based IDS

A Transformer Encoder architecture was implemented for temporal intrusion detection.

### Model Components
- Multi-Head Self Attention
- Residual Connections
- Layer Normalization
- Feed Forward Layers
- Dense Classification Head

### Advantages
- Learns temporal relationships effectively
- Parallel sequence processing
- Strong contextual representation
- Better anomaly sensitivity

---

# 🧩 Model Architecture Details

| Layer | Description |
|------|------|
| Input Layer | Multivariate Time-Series |
| Transformer Block 1 | Self-Attention + Feed Forward |
| Transformer Block 2 | Temporal Representation |
| Global Pooling | Feature Aggregation |
| Dense Layers | Classification |
| Output Layer | Binary Intrusion Detection |

---

# 🏋️ Training Strategy

Several techniques were used to improve stability and reduce overfitting.

### Techniques Used
- Class-weight balancing
- Focal Loss experiments
- Early stopping
- Learning rate scheduling
- Threshold optimization
- Validation monitoring

### Optimizer
Adam Optimizer

### Loss Functions Explored
- Binary Cross Entropy
- Focal Loss

---

# 📈 Performance Evaluation Metrics

The model was evaluated using:

| Metric | Purpose |
|------|------|
| Accuracy | Overall correctness |
| Precision | False alarm reduction |
| Recall | Attack sensitivity |
| F1 Score | Balanced evaluation |
| AUC-ROC | Classification capability |
| PR Curve | Imbalanced dataset analysis |

---

# 📊 Experimental Results

## Centralized IDS Performance

| Metric | Value |
|------|------|
| F1 Score | 0.30 – 0.66 |
| Precision | ~0.49 – 0.71 |
| Recall | ~0.22 – 0.67 |
| Accuracy | ~0.65 – 0.82 |
| AUC Score | ~0.60 – 0.70 |

### Key Observations
- The IDS successfully detects temporal cyber anomalies.
- Threshold tuning improves balanced detection performance.
- Transformer models capture sequential attack behavior effectively.
- Dataset imbalance significantly affects recall.
- Federated learning introduces additional generalization challenges.

---

# 🌐 Federated Learning Extension

The project extends toward Federated Intrusion Detection Systems (FIDS).

## Why Federated Learning?
Industrial organizations often cannot share sensitive operational data.

Federated learning enables:
- Privacy-preserving collaborative learning
- Distributed IDS training
- Edge-based intelligence
- Decentralized cybersecurity systems

---

# ⚠️ Byzantine Attack Simulation

Malicious clients may poison federated models by sending manipulated updates.

The project simulates:
- Adversarial client behavior
- Poisoned parameter updates
- Federated model corruption

This helps evaluate:
- Robustness of federated IDS
- Reliability of distributed learning
- Byzantine resilience

---

# 🛡️ Byzantine Defense Strategies

The following aggregation mechanisms were explored:

| Defense Method | Purpose |
|------|------|
| FedAvg | Standard federated averaging |
| FedProx | Handles client drift |
| Multi-Krum | Byzantine-resilient aggregation |

### Key Insight
Multi-Krum demonstrated improved robustness under adversarial client attacks compared to standard FedAvg aggregation.

---

# 📉 Challenges Encountered

Several practical research challenges were identified:

- Severe class imbalance
- Limited industrial attack samples
- Weak attack diversity in BATADAL
- Non-IID client distributions
- Temporal attack sparsity
- Model overfitting challenges

These observations motivated future work involving synthetic cyber-physical dataset generation.

---

# 📊 Visualizations Included

The project includes multiple research-oriented visualizations:

- Confusion Matrix
- Precision-Recall Curve
- F1 vs Threshold Curve
- Sensor Correlation Matrix
- Attack Timeline Analysis
- Training Loss Curves
- Federated Learning Performance Comparison

---

# 📂 Project Structure

```text
project/
│
├── notebooks/
│   ├── centralized_ids.ipynb
│   ├── federated_ids.ipynb
│
├── models/
│   ├── centralized_model.h5
│   ├── fedprox_clean_model.h5
│   ├── krum_defense_model.h5
│
├── results/
│   ├── final_results.csv
│   ├── training_history.csv
│
├── figures/
│   ├── confusion_matrix.png
│   ├── threshold_curve.png
│   ├── pr_curve.png
│
├── scaler.pkl
├── requirements.txt
└── README.md
```

---

# 📦 Saved Outputs

| File | Description |
|------|------|
| centralized_model.h5 | Trained centralized IDS model |
| fedprox_clean_model.h5 | Federated FedProx model |
| krum_defense_model.h5 | Byzantine defense model |
| final_results.csv | Final evaluation metrics |
| training_history.csv | Training history |
| scaler.pkl | Preprocessing scaler |

---

# 🧪 Technologies Used

| Category | Tools |
|------|------|
| Programming | Python |
| Deep Learning | TensorFlow, Keras |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| ML Utilities | Scikit-learn |
| Federated Concepts | FedAvg, FedProx, Multi-Krum |

---

# 🚀 Future Work

Future enhancements include:

- Real-time industrial deployment
- Synthetic cyber-physical attack generation
- Byzantine-resilient federated optimization
- Edge AI deployment
- Explainable AI for IDS decisions
- RAG-enhanced threat intelligence
- Hybrid Transformer-LSTM architectures
- Advanced federated aggregation mechanisms
- Digital twin simulation environments

---

# 👨‍💻 Team Members

This project was developed collaboratively by a multidisciplinary team consisting of students from:

- Computer Science Engineering (CSE)
- Information Science Engineering (ISE)
- Industrial Engineering & Management (IEM)
- Chemical Engineering

---

# 📌 Conclusion

This project presents a deep learning-based intrusion detection framework for industrial cyber-physical systems with the foundation for Byzantine-resilient federated learning.

The proposed approach demonstrates:
- Temporal anomaly detection
- Federated IDS feasibility
- Adversarial robustness experimentation
- Distributed cybersecurity research potential

The work forms a strong foundation for future research in:
- Industrial cybersecurity
- Federated intrusion detection
- Cyber-physical threat intelligence
- Secure collaborative AI systems

The project further emphasizes the importance of:
- Realistic industrial datasets
- Robust federated aggregation
- Privacy-preserving AI
- Resilient cyber-defense architectures

for securing next-generation critical infrastructure systems.

---

# 📖 References

1. BATADAL Dataset – Battle of the Attack Detection Algorithms
2. Vaswani et al. – Attention Is All You Need
3. McMahan et al. – Communication-Efficient Federated Learning
4. Blanchard et al. – Byzantine-Tolerant Machine Learning
5. TensorFlow Documentation
6. Scikit-learn Documentation
7. Research Papers on ICS Cybersecurity and Federated IDS

---
