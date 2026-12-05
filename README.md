
## 🖥️ Application Preview

<div align="center">

<img src="Screenshot%202026-12-05%20221212.png" width="95%"/>

<img src="Screenshot%202026-12-05%20221223.png" width="95%"/>

<img src="Screenshot%202026-12-05%20221338.png" width="95%"/>

</div>

---

<div align="center">

# ⚡ EcoPulse AI

### Intelligent IoT Energy Prediction System

*Predict. Optimize. Conserve.*

![Python](https://img.shields.io/badge/Python-3.13-C2185B?style=for-the-badge&logo=python&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine_Learning-Random_Forest-DB2777?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-Live_App-EC4899?style=for-the-badge&logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-C2185B?style=for-the-badge)

<a href="https://ecopulse-ai-nishkha.streamlit.app/">
<img src="https://img.shields.io/badge/EXPLORE_LIVE_DEMO-FF1493?style=for-the-badge&logo=streamlit&logoColor=white"/>
</a>

</div>

---

## 🌷 Overview

EcoPulse AI is a machine learning prototype designed to predict energy consumption and estimate the remaining battery lifetime of Internet of Things (IoT) devices.

The application combines Random Forest Regression with an interactive energy analytics dashboard, providing users with insights into simulated device energy usage.

---

## ✨ Key Features

- IoT energy consumption prediction
- Average power estimation
- Battery lifetime estimation
- Interactive device configuration
- Real-time model inference
- Adjustable battery capacity
- Battery status visualization
- Professional dark and pink dashboard

---

## 🔬 Machine Learning Workflow

```mermaid
flowchart TD
    A[Synthetic IoT Dataset] --> B[Data Preparation]
    B --> C[Training and Testing Split]
    C --> D[Random Forest Regression]
    D --> E[Model Evaluation]
    E --> F[Trained ML Model]
    F --> G[Streamlit Dashboard]

    style A fill:#831843,color:#fff
    style D fill:#be185d,color:#fff
    style G fill:#db2777,color:#fff
```

---

## 📊 Dataset

The model is trained using 2,000 synthetic IoT sensor records.

| Feature | Description |
|---|---|
| Voltage | Device operating voltage |
| Current | Electrical current consumption |
| Temperature | Device temperature |
| Battery Level | Remaining battery percentage |
| Active Time | Device operating duration |
| Energy Consumption | Prediction target |

### Dataset Distribution

- Total records: 2,000
- Training records: 1,600
- Testing records: 400
- Training split: 80%
- Testing split: 20%

---

## 🧠 Machine Learning Model

**Algorithm:** Random Forest Regressor

**Number of estimators:** 100

**Evaluation metrics:**

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

The model learns energy consumption patterns from synthetic sensor readings and predicts energy usage for new device configurations.

---

## 📈 Sample Prediction

| Parameter | Value |
|---|---:|
| Voltage | 3.7 V |
| Current | 120 mA |
| Temperature | 30°C |
| Battery Level | 80% |
| Active Time | 45 minutes |
| Battery Capacity | 2000 mAh |

### Prediction Results

| Metric | Result |
|---|---:|
| Energy Consumption | 0.3432 Wh |
| Average Power | 0.4576 W |
| Estimated Battery Life | 12.94 hours |
| Available Battery Energy | 5.92 Wh |

---

## 💻 Technology Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,github,vscode&theme=dark"/>

</div>

| Technology | Purpose |
|---|---|
| Python | Core programming |
| NumPy | Numerical computing |
| Pandas | Data processing |
| Scikit-learn | Machine learning |
| Joblib | Model serialization |
| Matplotlib | Model visualization |
| Google Colab | Model development and training |
| Streamlit | Interactive web application |
| GitHub | Version control |
| Streamlit Cloud | Application deployment |

---

## 📂 Project Structure

```text
EcoPulse-AI/
│
├── app.py
├── generate_dataset.py
├── ecopulse_model.pkl
├── requirements.txt
├── README.md
└── LICENSE
```

---

## 🚀 Run Locally

Clone the repository:

```bash
git clone https://github.com/nishkha-ansi/EcoPulse-AI.git
```

Navigate to the project folder:

```bash
cd EcoPulse-AI
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

Python 3.13 is recommended.

---

## 🔮 Future Enhancements

- Real-world IoT sensor data integration
- Energy consumption forecasting
- Supercapacitor-assisted energy management
- Intelligent battery optimization
- Real-time hardware monitoring
- Comparison of machine learning algorithms
- Advanced energy analytics

---

## ⚠️ Project Limitations

This project is an educational machine learning prototype trained on synthetic data generated using an electrical energy formula.

Battery lifetime estimates assume constant power consumption and a nominal battery voltage of 3.7 V.

The model has not yet been validated using real-world IoT hardware. The analytical energy formula provides a direct baseline for comparison with the ML model.

---

## 👩‍💻 Developer

<div align="center">

### Nishkha Ansi P

B.Tech Computer Science and Engineering  
Artificial Intelligence & Machine Learning  
SRM Institute of Science and Technology

[![GitHub](https://img.shields.io/badge/GitHub-C2185B?style=for-the-badge&logo=github&logoColor=white)](https://github.com/nishkha-ansi)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-DB2777?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/nishkha-ansi/)
[![Email](https://img.shields.io/badge/Email-EC4899?style=for-the-badge&logo=gmail&logoColor=white)](mailto:nishkhaansip@gmail.com)

---

*Creating. Learning. Growing.*

**Built with curiosity, code and a passion for technology.**

</div>
