# Cyber Threat Hunting Using Machine Learning and Log Analysis

## 1. Project Overview

Cyber Threat Hunting Using Machine Learning and Log Analysis is a cybersecurity project that aims to identify suspicious activities and potential cyber threats by analysing user, system, and network logs.

The project combines supervised and unsupervised machine learning techniques to classify known attacks, detect previously unseen anomalous behaviour, and correlate suspicious security events to identify potential attack sequences.

The proposed system uses Random Forest for known attack classification and Isolation Forest for unknown anomaly detection. Security event correlation uses temporal and behavioural attributes to connect related suspicious activities.

## 2. Problem Statement

Existing cybersecurity monitoring systems analyse security logs to detect suspicious activities. However, detecting previously unseen anomalies and correlating isolated events into meaningful attack sequences remains challenging.

The project addresses the limited integration of:

- Known attack classification.
- Unknown anomaly detection.
- Security event correlation.
- Interpretable threat identification.

The proposed approach integrates Random Forest, Isolation Forest, and event correlation to identify potential cyberthreats.

## 3. Project Objectives

1. To collect and preprocess heterogeneous security logs using log parsing, normalization, and feature extraction.
2. To classify known attacks using Random Forest and detect unknown anomalies using Isolation Forest.
3. To correlate suspicious events using temporal and behavioural attributes to identify potential attack sequences.
4. To generate interpretable threat findings using SHAP-based explanations and correlated security events.

## 4. Research Gap

The literature survey identifies the following limitations:

- Limited integration of known attack classification and unknown anomaly detection.
- Insufficient correlation of suspicious events across temporal and behavioural attributes.
- Lack of clear and interpretable attack sequences connecting individual suspicious events to potential cyberthreats.

This project addresses these limitations through machine learning-based detection and security event correlation.

## 5. Proposed Methodology

The proposed system follows these stages:

1. **Data Collection:** Collect security logs from the CERT Insider Threat Test Dataset.
2. **Data Preprocessing:** Clean raw logs, handle missing values, normalize data, and prepare the records for analysis.
3. **Feature Extraction:** Extract relevant user, temporal, and behavioural attributes.
4. **Machine Learning:** Apply Random Forest for known attack classification and Isolation Forest for anomaly detection.
5. **Event Correlation:** Connect suspicious events using temporal and behavioural attributes.
6. **Threat Identification:** Identify suspicious activities and potential attack sequences.
7. **Alert Generation:** Generate alerts for detected threat indicators and present interpretable findings.

## 6. Dataset

**Primary Dataset:** CERT Insider Threat Test Dataset (r4.2)

The dataset contains different categories of user activity logs:

- Logon activity
- File activity
- Email activity
- HTTP activity
- Device activity

The dataset is used to study user behaviour and identify suspicious activities through log analysis and machine learning.

Dataset source: Carnegie Mellon University – CERT Insider Threat Center.

## 7. Algorithms Used

### Random Forest

- Supervised machine learning algorithm.
- Uses multiple decision trees.
- Classifies security events using labelled data.
- Identifies known attack patterns and normal activities.

### Isolation Forest

- Unsupervised anomaly detection algorithm.
- Identifies deviations from normal behavioural patterns.
- Detects unusual activities that may not match known attack patterns.
- Flags anomalous events for further investigation.

### SHAP (Explainable AI)

- Explains the contribution of individual features to model predictions.
- Helps interpret suspicious activities.
- Supports understandable threat findings.

### Security Event Correlation

- Connects related suspicious security events.
- Uses temporal and behavioural attributes.
- Helps identify potential multi-stage attack sequences.

## 8. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Log parsing and data cleaning |
| NumPy | Numerical computation |
| Scikit-learn | Machine learning implementation |
| Random Forest | Known attack classification |
| Isolation Forest | Unknown anomaly detection |
| SHAP | Model explainability |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| VS Code | Development environment |
| Jupyter Notebook | Data analysis and experimentation |
| ELK Stack | Security log indexing and visualization |
| Splunk | Security event searching and monitoring |

## 9. System Architecture

The proposed system consists of four major layers:

1. **Data Collection Layer:** Collects security logs from the CERT dataset.
2. **Data Processing Layer:** Performs data cleaning, normalization, and feature extraction.
3. **Threat Detection Layer:** Applies Random Forest and Isolation Forest to identify known attacks and unusual behaviour.
4. **Output and Reporting Layer:** Correlates suspicious events and generates interpretable threat findings and alerts.

## 10. Expected Outcomes

The proposed system aims to:

- Classify known attack activities.
- Detect previously unseen anomalous behaviour.
- Correlate suspicious events across multiple activities.
- Identify potential attack sequences.
- Provide interpretable threat findings using SHAP.
- Generate alerts for detected threat indicators.

## 11. Hardware and Software Requirements

### Hardware Requirements
- Processor: Intel Core i5 / AMD Ryzen 5 or higher.
- RAM: Minimum 8 GB; 16 GB recommended.
- Storage: Minimum 100 GB free SSD storage.

### Software Requirements
- Operating System: Windows 10/11, Ubuntu Linux, or macOS.
- Python 3.10
- Visual Studio Code
- Jupyter Notebook
- Pandas and NumPy
- Scikit-learn
- Matplotlib and Seaborn
- SHAP

## 12. Project Status

**Current Stage:** Capstone Project – I, Review 2.

The system architecture has been redesigned based on the feedback received during Review 1.

The proposed methodology, dataset, algorithms, technology stack, and system design have been identified.

The next phase focuses on dataset preprocessing, feature extraction, machine learning implementation, event correlation, and system testing.

## 13. Team Members

| Name | Role |
|---|---|
| Trusha Wadaki | Team Lead |
| Soundarya Mallinath Chinchoor | Team Member |
| Atukuli Pranay | Team Member |
| Govindu Bharath Kumar | Team Member |

**Guide:** Dr. Chaithanya B N

**Department:** Computer Science and Engineering

**Institution:** GITAM School of CSE, GITAM (Deemed to be University), Bengaluru.

## 14. References

1. Alghamdi, A. A., & Reger, G. (2020). Pattern extraction for behaviours of multi-stage threats via unsupervised learning. CyberSA 2020.
2. Hassanat Joloudari, J., et al. (2020). Early detection of the advanced persistent threat attack using performance analysis of deep learning. IEEE Access, 8, 186125–186137.
3. Gao, P., et al. (2021). Enabling efficient cyber threat hunting with cyber threat intelligence. IEEE ICDE 2021.
4. Zengy, J., et al. (2022). SHADEWATCHER: Recommendation-guided cyber threat analysis using system audit records. IEEE Symposium on Security and Privacy.
5. Mahmoud, M., Mannan, M., & Youssef, A. (2023). APTHunter: Detecting advanced persistent threats in early stages. Digital Threats: Research and Practice.
6. Chamkar, S. A., et al. (2025). Improving threat detection in Wazuh using machine learning techniques. Journal of Cybersecurity and Privacy.
7. Ibrahim, N., et al. (2025). An optimized hybrid ensemble machine learning model combining multiple classifiers for detecting advanced persistent threats in networks. Journal of Big Data.
8. Younus, Z. S., & Alanezi, M. (2025). Proactive SIEM-Based framework for cyberattack monitoring and classification. Baghdad Science Journal.
9. George, N., et al. (2026). AI-Driven Log Forensics System For Intelligent Threat Detection. International Journal of Advances in Signal and Image Sciences.
