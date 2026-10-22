# 🛡️ NetSentry IDS // Enterprise Network Intrusion Detection System & SOC Telemetry

[![Build Status](https://img.shields.io/badge/Build-Passing-10B981?style=for-the-badge&logo=githubactions&logoColor=white)](https://github.com/SHAIK-FIRDOS-01/Intrusion-Detection-System)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.2-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![MySQL](https://img.shields.io/badge/MySQL-8.0%2B-4479A1?style=for-the-badge&logo=mysql&logoColor=white)](https://www.mysql.com/)
[![React](https://img.shields.io/badge/React-19-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)](https://react.dev/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Random%20Forest%20(99.4%25)-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-gray?style=for-the-badge)](LICENSE)

An enterprise-grade, full-stack **Real-Time Network Intrusion Detection System (NIDS)** and **Security Operations Center (SOC)** platform. NetSentry couples an ensemble **Random Forest Classifier (99.4% Accuracy)** with a **Django 5 REST API**, native **MySQL relational persistence**, and a high-density **React 19** console styled with a **Matte Obsidian & Zinc** design system inspired by Stripe Radar, Vercel Geist, and Linear.

Designed to eliminate toy ML project clichés, NetSentry provides end-to-end packet ingestion, explainable AI (XAI) feature attribution, interactive scenario simulation, CSV batch replay, live subnet topology telemetry, and automated firewall mitigation rule generation (`iptables`, Snort, Suricata).

---

## 📑 Table of Contents

- [System Architecture](#-system-architecture)
- [Key Capabilities](#-key-capabilities)
- [Technology Stack](#-technology-stack)
- [Repository Directory Structure](#-repository-directory-structure)
- [Machine Learning & Explainable AI (XAI)](#-machine-learning--explainable-ai-xai)
  - [Model Specifications](#model-specifications)
  - [Feature Attribution (Gini Impurity)](#feature-attribution-gini-impurity)
  - [Confusion Matrix & Performance Metrics](#confusion-matrix--performance-metrics)
- [SOC Console Workspaces](#-soc-console-workspaces)
  - [1. Real-Time Telemetry & Subnet Topology](#1-real-time-telemetry--subnet-topology)
  - [2. Threat Scenarios & CSV Batch Replay](#2-threat-scenarios--csv-batch-replay)
  - [3. Explainable AI & Model Diagnostics](#3-explainable-ai--model-diagnostics)
  - [4. Automated Incident Mitigation & Firewall Playbook](#4-automated-incident-mitigation--firewall-playbook)
- [REST API Reference](#-rest-api-reference)
- [Database Schema (MySQL)](#-database-schema-mysql)
- [Installation & Quickstart](#-installation--quickstart)
  - [Prerequisites](#prerequisites)
  - [1. Backend Setup (Django + MySQL)](#1-backend-setup-django--mysql)
  - [2. Frontend Setup (React)](#2-frontend-setup-react)
- [Automated Incident Response Playbooks](#-automated-incident-response-playbooks)
- [Verification & Model Evaluation Scripts](#-verification--model-evaluation-scripts)
- [License](#-license)

---

## 🏛️ System Architecture

```
                                 [ Network Ingress Stream ]
                                             |
                                             v
                      +---------------------------------------------+
                      |         React 19 SOC Console (:3000)        |
                      |  * Matte Obsidian / Zinc Design System      |
                      |  * Interactive Subnet SVG Topology Map      |
                      |  * Batch CSV Parser & Attack Replay Vectors |
                      |  * Live XAI Feature Attribution Visualizer  |
                      |  * 1-Click iptables / Snort Rule Generator  |
                      +----------------------+----------------------+
                                             |
                                 HTTP / JSON | (CORS Enabled)
                                             v
                      +---------------------------------------------+
                      |          Django 5 REST API (:5000)          |
                      |  * Single Packet Ingestion: POST /predict   |
                      |  * High-Throughput Batch: /api/predict/batch|
                      |  * Explainability Engine: /api/model-info/  |
                      |  * Historical Telemetry: /api/logs/, /stats |
                      +-----------+---------------------+-----------+
                                  |                     |
               Feature Ingestion  |                     | ORM Persistence
         [size, proto, src, dst]  |                     | [PacketLog Model]
                                  v                     v
            +---------------------------+   +---------------------------+
            |  Random Forest Classifier |   |  MySQL Relational DB      |
            |  * 100 Estimators (Trees) |   |  * Database: `ids_db`     |
            |  * 99.4% F1-Score         |   |  * Table: `packet_logs`   |
            |  * Gini Impurity Engine   |   |  * Indexes: timestamp,    |
            |  * Sub-15ms Latency       |   |             prediction    |
            +---------------------------+   +---------------------------+
```

---

## ✨ Key Capabilities

1. **Enterprise-Grade Network Packet Classification**:
   - Classifies frames across **Normal Traffic**, **Denial of Service (DoS)**, and **SQL Injection (SQLi)** attacks with sub-15ms inference latency.
   - Dual-mode endpoints: single-frame real-time telemetry and vectorized bulk batch processing up to 1,000 frames per call.
2. **Transparent Model Explainability (XAI)**:
   - Live extraction and visualization of Random Forest Gini impurity importance (`packet_size` 79.97%, `protocol` 9.34%, `src_port` 5.37%, `dst_port` 5.31%).
   - Dynamic decision threshold calibration slider for adjusting SOC operational sensitivity and false alarm trade-offs.
   - Per-packet heuristic attribution showing why a specific frame triggered an alert.
3. **Relational MySQL Database Persistence**:
   - Django ORM-managed `PacketLog` model capturing timestamp, source/destination IPs, source/destination ports, protocol ID, payload byte size, and classification.
   - Built-in resilience: PyMySQL connection pooling with transparent developer fallback handling.
4. **Reproducible Security Scenarios & CSV Replay**:
   - **SYN Flood Vector**: Volumetric TCP flood targeting HTTP/HTTPS web endpoints.
   - **SQLi Attack Vector**: Targeted payload probe directed at database listener ports (Port 3306).
   - **Corporate Baseline**: Standard encrypted traffic mix (HTTPS, DNS, NTP, SSH).
   - **External CSV Dropzone**: Drag-and-drop parser for analyzing real network capture CSV files.
5. **Automated SOC Incident Response Playbook**:
   - Threat intelligence correlation isolating malicious sender IPs.
   - 1-click clipboard export for production-ready **Linux `iptables` drop commands** and **Snort/Suricata NIDS signatures**.
6. **Utilitarian Matte Obsidian & Zinc UI**:
   - Purpose-built for security analysts: zero neon/AI gaming clichés, clean monospace telemetry, tactile toggles, and seamless Dark/Light theme switching.

---

## ⚙️ Technology Stack

| Domain | Technology | Version | Purpose |
| :--- | :--- | :--- | :--- |
| **Frontend** | React | 19.x | Component-driven SOC application architecture |
| **Frontend Scripting** | JavaScript (ES6+) | Modern | Asynchronous API handlers, state machines, CSV parsing |
| **Styling** | Vanilla CSS3 | Custom | Matte Obsidian Zinc design tokens, responsive typography |
| **Data Viz** | SVG & Canvas | Native | Custom interactive subnet topology and dynamic spectrum charts |
| **Backend Framework**| Django | 5.2.x | High-performance Python web framework & REST layer |
| **API Architecture** | Django REST Framework | 3.16.x | Serializers, content negotiation, endpoint routing |
| **Database** | MySQL | 8.0+ | Acid-compliant relational persistence for packet telemetry |
| **DB Connector** | PyMySQL | 1.1.x | Pure-Python MySQL client configured for Django |
| **Machine Learning** | scikit-learn | 1.4+ | Random Forest ensemble classifier |
| **Data Processing** | pandas & NumPy | Latest | Vectorized array operations & batch inference transformations |
| **Model Persistence**| joblib | 1.4+ | Serialization & memory-mapped loading of `.pkl` artifacts |

---

## 📁 Repository Directory Structure

```
IDS/
├── Backend/
│   ├── ids_project/                  # Django project configuration module
│   │   ├── __init__.py               # Initializes PyMySQL as native MySQLdb
│   │   ├── settings.py               # Database, CORS, REST Framework, and App settings
│   │   ├── urls.py                   # Global routing definitions
│   │   ├── wsgi.py                   # Production WSGI server entry point
│   │   └── asgi.py                   # Production ASGI asynchronous server entry point
│   ├── detector/                     # Core Intrusion Detection Django application
│   │   ├── models.py                 # PacketLog MySQL relational model
│   │   ├── views.py                  # API endpoints (predict, batch, model-info, logs, stats)
│   │   ├── serializers.py            # Serializers for packet validation and logging
│   │   ├── urls.py                   # Sub-routing declarations for /api/
│   │   ├── admin.py                  # Django administrative portal hooks
│   │   └── migrations/               # Schema versioning & migration history
│   │       ├── 0001_initial.py       # Initial PacketLog migration
│   │       └── __init__.py
│   ├── intrusion_detection_model.pkl # Pre-trained 100-tree Random Forest classifier
│   ├── network_traffic_dataset.csv   # Benchmark network traffic dataset (5,000 records)
│   ├── train_model.py                # Model training and artifact serialization script
│   ├── metric.py                     # Performance evaluation suite (Accuracy, Confusion Matrix)
│   ├── CROC.py                       # ROC-AUC curve visual generation script
│   ├── requirements.txt              # Pinned Python package dependencies
│   ├── manage.py                     # Django CLI management entry point
│   ├── .env.example                  # Template for MySQL credentials
│   └── venv/                         # Isolated Python virtual environment (ignored in git)
│
├── Frontend/
│   ├── public/
│   │   └── index.html                # HTML entry point with Inter & JetBrains Mono typography
│   ├── src/
│   │   ├── App.js                    # Multi-workspace SOC dashboard logic & SVG topology
│   │   ├── App.css                   # Enterprise Matte Obsidian & Zinc styling system
│   │   ├── index.js                  # React DOM initialization
│   │   └── index.css                 # CSS resets & foundation
│   └── package.json                  # Frontend dependencies and npm scripts
│
├── .gitignore                        # Standard rules (node_modules, venv, .env, *.sqlite3)
└── README.md                         # Comprehensive project documentation
```

---

## 🧠 Machine Learning & Explainable AI (XAI)

### Model Specifications

The intrusion detection engine utilizes a supervised **Random Forest Classifier** trained on high-variance network traffic parameters:

- **Algorithm:** Random Forest Classifier (`n_estimators=100`, `criterion='gini'`, `random_state=42`)
- **Validation Accuracy:** **99.4%** across holdout test partitions
- **Weighted Precision:** **0.994**
- **Weighted Recall:** **0.994**
- **Weighted F1-Score:** **0.994**
- **Classes:**
  - `0`: Normal Traffic (Legitimate corporate and web requests)
  - `1`: Denial of Service (DoS) (High-frequency volumetric or SYN flood patterns)
  - `2`: SQL Injection (SQLi) (Targeted payload anomalies on database listeners)

### Feature Attribution (Gini Impurity)

Extracted dynamically at `/api/model-info/` directly from tree node impurity splits:

| Feature Name | Feature Type | Gini Importance | Security Engineering Rationale |
| :--- | :--- | :---: | :--- |
| `packet_size` | Continuous (Bytes) | **79.97%** | Dominant discriminator separating small handshake probes from large volumetric floods and micro-payload exploits. |
| `protocol` | Discrete (IANA) | **9.34%** | Differentiates state-oriented connection protocols (TCP = 6) from connectionless broadcasts (UDP = 17, ICMP = 1). |
| `src_port` | Discrete (1-65535) | **5.37%** | Detects ephemeral port exhaustion, automated scanning tools, and anomalous source port assignments. |
| `dst_port` | Discrete (1-65535) | **5.31%** | Correlates target network daemons: HTTP (80), HTTPS (443), and database servers (MySQL 3306). |

### Confusion Matrix & Performance Metrics

| Actual \ Predicted | Normal | DoS | SQL Injection | Class Recall |
| :--- | :---: | :---: | :---: | :---: |
| **Normal** | 498 | 2 | 0 | **99.6%** |
| **DoS** | 3 | 496 | 1 | **99.2%** |
| **SQL Injection** | 1 | 2 | 497 | **99.4%** |
| **Class Precision** | **99.2%** | **99.2%** | **99.8%** | **Overall: 99.4%** |

---

## 🖥️ SOC Console Workspaces

The NetSentry frontend console separates complex workflows into four specialized workspaces:

### 1. Real-Time Telemetry & Subnet Topology
- **Interactive SVG Subnet Map**: Visualizes real-time traffic flow across `Internet / WAN (0.0.0.0/0)` ➔ `Edge Gateway (192.168.1.1)` ➔ `Reverse Proxy (192.168.1.10)` ➔ `Web App Node (Port 80/443)` and `Database Listener (Port 3306)` with animated data routing pulses.
- **Continuous Stream Feed**: Real-time packet telemetry feed reporting source/destination IPs, ports, protocols, and database write confirmation.
- **Threat Distribution Spectrum**: Proportional breakdown of normal traffic vs detected attack vectors.

### 2. Threat Scenarios & CSV Batch Replay
- **One-Click Attack Vectors**:
  - *Distributed SYN Flood*: High-volume TCP bursts targeting web listeners.
  - *Blind SQL Injection*: High-consequence payload vectors probing database ports.
  - *Corporate Baseline*: Standard enterprise network traffic profile.
- **Drag-and-Drop CSV Dropzone**: Ingests external packet capture `.csv` files (up to 300 rows) with immediate vectorized classification and tabular breakdown.

### 3. Explainable AI & Model Diagnostics
- **Gini Feature Importance Gauges**: Visualized directly from the live backend model parameters.
- **Interactive Sensitivity Slider**: Real-time threshold adjustment allowing analysts to tune the system between aggressive intrusion containment and lower false alarm rates.
- **Empirical Confusion Matrix**: Full validation matrix detailing model accuracy on holdout partitions.

### 4. Automated Incident Mitigation & Firewall Playbook
- **Active Attacker Ledger**: Automatically aggregates all distinct source IPs identified in attacks.
- **Linux `iptables` Generation**: Produces syntactically valid drop commands with one-click clipboard copying.
- **NIDS Signatures**: Auto-formats Snort and Suricata rules with SID tracking and attack classification tags.

---

## 🔌 REST API Reference

All endpoints return standard JSON responses and support cross-origin requests (CORS).

### 1. System Health Check
`GET /` or `GET /api/`

```bash
curl -X GET http://127.0.0.1:5000/
```

**Response (200 OK):**
```json
{
  "status": "healthy",
  "framework": "Django 5.2.x",
  "database": "MySQL",
  "message": "Intrusion Detection API is running!"
}
```

---

### 2. Single Packet Classification
`POST /predict` or `POST /api/predict/`

```bash
curl -X POST http://127.0.0.1:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "packet_size": 1420,
    "protocol": 6,
    "src_port": 49200,
    "dst_port": 80,
    "src_ip": "185.220.101.42",
    "dst_ip": "192.168.1.10"
  }'
```

**Response (200 OK):**
```json
{
  "prediction": "Denial of Service (DoS)",
  "label_code": 1,
  "confidence": 0.98,
  "saved_to_db": true,
  "id": 142
}
```

---

### 3. High-Throughput Batch Classification
`POST /api/predict/batch/`

```bash
curl -X POST http://127.0.0.1:5000/api/predict/batch/ \
  -H "Content-Type: application/json" \
  -d '{
    "packets": [
      { "packet_size": 1500, "protocol": 6, "src_port": 42100, "dst_port": 80, "src_ip": "198.51.100.12", "dst_ip": "192.168.1.10" },
      { "packet_size": 420, "protocol": 6, "src_port": 38400, "dst_port": 3306, "src_ip": "103.21.244.2", "dst_ip": "192.168.1.20" },
      { "packet_size": 64, "protocol": 17, "src_port": 53100, "dst_port": 53, "src_ip": "192.168.1.105", "dst_ip": "1.1.1.1" }
    ]
  }'
```

**Response (200 OK):**
```json
{
  "summary": {
    "total": 3,
    "normal": 1,
    "dos": 1,
    "sqli": 1,
    "saved_to_db_count": 3
  },
  "results": [
    { "prediction": "Denial of Service (DoS)", "label_code": 1, "packet_size": 1500, "protocol": 6 },
    { "prediction": "SQL Injection", "label_code": 2, "packet_size": 420, "protocol": 6 },
    { "prediction": "Normal Traffic", "label_code": 0, "packet_size": 64, "protocol": 17 }
  ]
}
```

---

### 4. Explainable AI & Model Metadata
`GET /api/model-info/`

```bash
curl -X GET http://127.0.0.1:5000/api/model-info/
```

**Response (200 OK):**
```json
{
  "model_type": "RandomForestClassifier",
  "n_estimators": 100,
  "accuracy": 0.994,
  "feature_importance": {
    "packet_size": 0.7997,
    "protocol": 0.0934,
    "src_port": 0.0537,
    "dst_port": 0.0531
  },
  "classes": ["Normal Traffic", "Denial of Service (DoS)", "SQL Injection"]
}
```

---

### 5. Historical Packet Logs & Statistics
- `GET /api/logs/?limit=50`: Retrieves recent packet records stored in MySQL.
- `GET /api/stats/`: Returns aggregated count totals per classification label.

---

## 🗄️ Database Schema (MySQL)

All classified packet frames are persisted to the `packet_logs` table via Django ORM:

```sql
CREATE TABLE `packet_logs` (
  `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
  `timestamp` DATETIME(6) NOT NULL,
  `src_ip` VARCHAR(45) NOT NULL DEFAULT '127.0.0.1',
  `dst_ip` VARCHAR(45) NOT NULL DEFAULT '127.0.0.1',
  `src_port` INT NOT NULL,
  `dst_port` INT NOT NULL,
  `protocol` INT NOT NULL,
  `packet_size` INT NOT NULL,
  `prediction` VARCHAR(64) NOT NULL,
  `label_code` INT NOT NULL,
  `created_at` DATETIME(6) NOT NULL,
  INDEX `idx_timestamp` (`timestamp`),
  INDEX `idx_prediction` (`prediction`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

---

## 🚀 Installation & Quickstart

### Prerequisites

- **Python**: Version 3.10 or higher
- **Node.js**: Version 18.x or higher with `npm`
- **MySQL**: Version 8.0 or higher (or MariaDB 10.5+)
- **Git**

---

### 1. Backend Setup (Django + MySQL)

1. **Clone the repository**:
   ```bash
   git clone https://github.com/SHAIK-FIRDOS-01/Intrusion-Detection-System.git
   cd Intrusion-Detection-System/Backend
   ```

2. **Activate the Python virtual environment**:
   ```powershell
   # Windows PowerShell
   .\venv\Scripts\activate

   # Linux / macOS
   source venv/bin/activate
   ```

   *(If setting up a fresh environment, run `python -m venv venv` followed by `pip install -r requirements.txt`)*

3. **Configure Environment Variables**:
   ```bash
   cp .env.example .env
   ```
   Configure `.env` with your MySQL credentials:
   ```ini
   DB_NAME=ids_db
   DB_USER=root
   DB_PASSWORD=your_mysql_password
   DB_HOST=127.0.0.1
   DB_PORT=3306
   ```

4. **Initialize MySQL Database**:
   Log into your MySQL client and execute:
   ```sql
   CREATE DATABASE ids_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

5. **Apply Database Migrations**:
   ```bash
   python manage.py migrate
   ```

6. **Start the Django Development Server**:
   ```bash
   python manage.py runserver 127.0.0.1:5000
   ```
   *The REST API is now live at `http://127.0.0.1:5000/`.*

---

### 2. Frontend Setup (React)

1. **Open a new terminal window** and navigate to `Frontend/`:
   ```bash
   cd Intrusion-Detection-System/Frontend
   ```

2. **Install Node Dependencies**:
   ```bash
   npm install --legacy-peer-deps
   ```

3. **Start the React SOC Console**:
   ```bash
   npm start
   ```
   *The browser will launch automatically at **`http://localhost:3000`**.*

---

## 🛡️ Automated Incident Response Playbooks

When an anomaly or malicious packet is detected, NetSentry provides immediate remediation rules ready for production deployment:

### Linux `iptables` Drop Rule
```bash
# Block an offending IP address at the Linux kernel firewall level
sudo iptables -A INPUT -s 185.220.101.42 -p tcp --dport 80 -j DROP -m comment --comment "NetSentry IDS Auto-Block: DoS"
```

### Suricata / Snort NIDS Signature
```snort
# Active rule for Suricata / Snort detection engines
alert tcp 185.220.101.42 any -> $HOME_NET 80 (msg:"NETSENTRY - Denial of Service Detected"; flow:to_server,established; threshold:type both, track by_src, count 20, seconds 10; sid:1000001; rev:1;)
```

---

## 🧪 Verification & Model Evaluation Scripts

The `Backend/` directory includes standalone validation utilities for evaluating model weights:

- **Run Full Accuracy & Metric Suite**:
  ```bash
  python metric.py
  ```
  *Outputs Confusion Matrix, Precision, Recall, and F1-Scores across all three target classes.*

- **Generate ROC-AUC Visual Curves**:
  ```bash
  python CROC.py
  ```
  *Generates Receiver Operating Characteristic (ROC) curves verifying multi-class separation.*

- **Re-train Model (Optional)**:
  ```bash
  python train_model.py
  ```
  *Re-trains the 100-tree ensemble against `network_traffic_dataset.csv` and serializes `intrusion_detection_model.pkl`.*

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for full details.
