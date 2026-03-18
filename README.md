# 🚀 AI-Powered DevOps Monitoring System (AIOps + MLOps)

An intelligent monitoring platform that integrates **DevOps, MLOps, and AIOps** to detect anomalies in real-time using machine learning.

---

## 📌 Overview

This project simulates a production-grade system where:

* Applications generate metrics
* Prometheus collects real-time data
* A machine learning model detects anomalies
* Alerts are triggered automatically

---

## 🧠 Architecture

```
App → Prometheus → ML Model API → Anomaly Detection → Alert
```

---

## ⚙️ Tech Stack

### 🔧 DevOps

* Docker
* GitHub Actions

### 📊 Monitoring

* Prometheus

### 🧠 MLOps

* Scikit-learn
* FastAPI

### 🤖 AIOps

* Isolation Forest (Anomaly Detection)

---

## 📂 Project Structure

```
aiops-mlops-monitoring/
│
├── app/                # Sample app generating metrics
├── api/                # ML model API
├── ml-models/          # Training + model files
├── monitoring/         # Prometheus config
├── docker/             # Docker setup
├── .github/workflows/  # CI/CD
```

---

## ▶️ Getting Started

### 1️⃣ Clone the repository

```
git clone https://github.com/Rishikesh-991/aiops-mlops-monitoring.git
cd aiops-mlops-monitoring
```

---

### 2️⃣ Run the system

```
docker-compose up --build
```

---

## 🌐 Services

| Service    | URL                   |
| ---------- | --------------------- |
| App        | http://localhost:8000 |
| ML API     | http://localhost:8001 |
| Prometheus | http://localhost:9090 |

---

## 🧪 Usage

### Generate traffic

```
curl http://localhost:8000/
```

### Manual prediction

```
curl "http://localhost:8001/predict?value=0.8"
```

### Automatic anomaly detection

```
curl http://localhost:8001/auto-detect
```

---

## 🤖 How It Works

1. Application generates response time metrics
2. Prometheus scrapes `/metrics` endpoint
3. ML model fetches metrics using Prometheus API
4. Model predicts:

   * ✅ Normal
   * 🚨 Anomaly
5. System logs or triggers alerts

---

## 🔥 Features

* Real-time monitoring with Prometheus
* ML-based anomaly detection
* Automated metric collection
* Microservices architecture
* Dockerized deployment

---

## 🚀 Future Improvements

* Grafana dashboards
* Slack/Email alerts
* Kubernetes deployment
* Auto-retraining pipeline

---



## 📜 License

MIT License

---

## ⭐ Support

If you like this project, consider giving it a star ⭐
