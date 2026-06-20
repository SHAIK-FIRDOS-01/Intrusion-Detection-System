# 🛡️ Intrusion Detection System (IDS)

A full-stack **real-time network intrusion detection system** powered by a **Random Forest** machine learning model. The backend classifies simulated network packets as Normal Traffic, Denial of Service (DoS), or SQL Injection attacks, while a React frontend visualizes predictions live with charts and logs.

---

## 📁 Project Structure

```
ids/
├── Backend/
│   ├── app.py                        # Flask REST API server
│   ├── train.py                      # Model training script (v1)
│   ├── train_model.py                # Model training script (v2 - main)
│   ├── metric.py                     # Evaluation: accuracy, classification report, confusion matrix
│   ├── CROC.py                       # Confusion Matrix + ROC-AUC curve visualization
│   ├── network_traffic_dataset.csv   # Training dataset
│   └── intrusion_detection_model.pkl # Trained Random Forest model (pre-built)
│
├── Frontend/
│   ├── public/
│   └── src/
│       ├── App.js                    # Main React component (dashboard UI)
│       ├── App.css                   # Styling (dark/light theme)
│       └── index.js                  # React entry point
│
└── .gitignore
```

---

## ⚙️ Tech Stack

| Layer     | Technology                          |
|-----------|-------------------------------------|
| ML Model  | Python, scikit-learn (Random Forest)|
| Backend   | Flask, Flask-CORS, joblib, pandas   |
| Frontend  | React 19, Chart.js, Axios, MUI      |
| Styling   | Custom CSS (dark/light theme)       |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Node.js 18+ & npm

---

### 🔧 Backend Setup

```bash
cd Backend

# Install dependencies
pip install flask flask-cors scikit-learn pandas joblib matplotlib

# (Optional) Retrain the model
python train_model.py

# Start the Flask API server
python app.py
```

The API will run at: `http://127.0.0.1:5000`

---

### 🖥️ Frontend Setup

```bash
cd Frontend

# Install dependencies
npm install

# Start the React development server
npm start
```

The app will open at: `http://localhost:3000`

---

## 🔌 API Reference

### `GET /`
Health check — confirms the API is running.

**Response:**
```json
{ "message": "Intrusion Detection API is running!" }
```

---

### `POST /predict`
Classifies a network packet.

**Request Body:**
```json
{
  "packet_size": 512,
  "protocol": 6,
  "src_port": 45231,
  "dst_port": 80
}
```

**Response:**
```json
{ "prediction": "Normal Traffic" }
```

**Possible Predictions:**
| Label | Description |
|-------|-------------|
| `Normal Traffic` | Benign network packet |
| `Denial of Service (DoS)` | DoS attack detected |
| `SQL Injection Attack` | SQL injection attempt detected |

---

## 📊 ML Model Details

- **Algorithm:** Random Forest Classifier (100 estimators)
- **Features:** `packet_size`, `protocol`, `src_port`, `dst_port`
- **Encoding:** One-hot encoding for categorical features
- **Train/Test Split:** 70% / 30%
- **Evaluation Scripts:**
  - `metric.py` — accuracy score, classification report, confusion matrix
  - `CROC.py` — visual Confusion Matrix + multi-class ROC-AUC curves

---

## 🖼️ Dashboard Features

- **Live Bar Chart** — real-time attack frequency visualization
- **Prediction Log** — rolling table of the last 200 classified packets (timestamp, source IP, destination IP, prediction)
- **Attack Frequency Table** — count breakdown by attack type
- **Start / Stop / Reset** controls for the live monitoring session
- **Dark / Light Theme** toggle

---

## 📦 Dataset

The model is trained on `network_traffic_dataset.csv`, a labeled network traffic dataset with the following columns:

- `packet_size` — size of the packet in bytes
- `protocol` — network protocol (e.g., TCP=6, UDP=17)
- `src_port` — source port number
- `dst_port` — destination port number
- `label` — traffic classification (`Normal`, `DoS`, `SQL Injection`)

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'Add your feature'`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

This project is for educational purposes. Feel free to use and modify it.
