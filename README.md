# 🧠 Alzheimer’s Detection System

An intelligent system to **predict Alzheimer’s disease** using both **clinical data** and **brain image analysis**.
This project combines **Machine Learning + Deep Learning + Web Interface** to provide early-stage detection support.

---

## 🚀 Features

* 🔍 **Data-Based Prediction**
  Predict Alzheimer’s using patient clinical data

* 🧠 **Image-Based Detection**
  Detect Alzheimer’s from MRI/brain scan images using deep learning models

* 💬 **Interactive Chat Interface**
  User-friendly chatbot for guidance and system interaction

* 🌐 **Streamlit Web App**
  Clean and simple UI for easy usage

---

## 🛠️ Tech Stack

| Category      | Technologies  |
| ------------- | ------------- |
| Language      | Python        |
| ML Models     | Scikit-learn  |
| DL Models     | PyTorch       |
| Frontend      | Streamlit     |
| Data Handling | Pandas, NumPy |

---

## 📂 Project Structure

```
Alzheimer-s_detection/
│
├── Alzheimers_Prediction_System-main/
│   ├── data/                 # Dataset
│   ├── model/                # ML models (.pkl)
│   ├── Image_based_Alzehimer/
│   │   └── Alzheimer_Detection-main/
│   │       ├── Models/       # Deep learning models (.pth)
│   │       ├── Src/          # App code
│   │
│   ├── streamlit_app.py      # Main app
│   ├── requirements.txt
│
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/Haris2707/Alzheimer-s_detection.git
cd Alzheimer-s_detection
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the application

```bash
streamlit run Alzheimers_Prediction_System-main/streamlit_app.py
```

---

## 📊 How It Works

### 🔹 Data-Based Model

* Takes patient details as input
* Uses trained ML model (.pkl)
* Outputs prediction result

### 🔹 Image-Based Model

* Accepts MRI/brain scan images
* Uses CNN / EfficientNet models
* Predicts Alzheimer’s stage

---

## 📸 Screenshots

> *(Add screenshots here for better presentation)*

---

## ⚠️ Note

* Large model files (.pth, .pkl) are included for demonstration
* For production, consider using **cloud storage or Git LFS**

---

## 🎯 Future Improvements

* Deploy on cloud (Streamlit Cloud / Render)
* Improve model accuracy
* Add real-time API integration
* Enhance UI/UX

---

## 👨‍💻 Author

**Haris Ali**
📧 GitHub: https://github.com/Haris2707

---

## ⭐ If you like this project

Give it a ⭐ on GitHub — it helps a lot!
