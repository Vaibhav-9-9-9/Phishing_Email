# 📧 Phishing Email Detection App

## 🚀 Overview

This project is a **Machine Learning-based web application** built using **Streamlit** that detects whether an email is **Safe** or **Phishing**.

It uses **Natural Language Processing (NLP)** techniques to clean and preprocess text, and a **trained ML model** (`Phishing.pkl`) to classify the email.

---

## 🎯 Features

* 🧠 NLP-based text preprocessing
* 📩 Real-time email classification
* ⚡ Simple and interactive UI using Streamlit
* 🔍 Detects phishing vs safe emails instantly

---

## 🛠️ Tech Stack

* **Python**
* **Streamlit**
* **Scikit-learn (Model)**
* **NLTK (NLP preprocessing)**
* **Pickle (Model loading)**

---

## 📂 Project Structure

```
Chatbot_Project/
│
├── app.py              # Main Streamlit app
├── Phishing.pkl        # Trained ML model
├── requirements.txt    # Dependencies (recommended)
└── README.md           # Project documentation
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone <your-repo-url>
cd Chatbot_Project
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv project_class
```

---

### 3️⃣ Activate environment

**Windows (PowerShell):**

```powershell
.\project_class\Scripts\Activate
```

**Windows (CMD):**

```cmd
project_class\Scripts\activate.bat
```

---

### 4️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

If no requirements file:

```bash
pip install streamlit nltk scikit-learn
```

---

### 5️⃣ Run the application

```bash
streamlit run app.py
```

---

## 🧠 How It Works

### 1. User Input

User enters email text in the input field.

---

### 2. Text Preprocessing (NLP)

The `clean_text()` function performs:

* Remove special characters
* Convert to lowercase
* Tokenization
* Stopword removal
* Lemmatization

Example:

```
"I am clicking this link!!!"
→ "click link"
```

---

### 3. Model Prediction

* Preprocessed text is passed to the trained model
* Model predicts:

  * **Safe Email**
  * **Phishing Email**

---

### 4. Output Display

* ✅ Safe → Green success message
* ❌ Phishing → Red error message

---

## 🧪 Example

**Input:**

```
Congratulations! You won a free iPhone. Click here now!
```

**Output:**

```
Phishing Email ❌
```

---

## 📦 Dependencies

Create a `requirements.txt` file:

```
streamlit
nltk
scikit-learn
```

---

## ⚠️ Important Notes

* Ensure `Phishing.pkl` is in the same directory as `app.py`
* First run will download NLTK datasets automatically
* Do not move the virtual environment after creation

---

## 🔧 Future Improvements

* Add email dataset retraining
* Improve model accuracy with deep learning (LSTM/BERT)
* Add URL detection features
* Deploy on cloud (Streamlit Cloud / AWS / Azure)
* Add file upload for bulk email checking

---

## 👨‍💻 Author

Vaibhav M

---

## 📜 License

This project is for educational purposes.
