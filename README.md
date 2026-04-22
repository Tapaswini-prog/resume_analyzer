# 📄 AI Resume Analyzer & Job Matcher

An AI-powered web application that analyzes resumes and matches them with job descriptions using Natural Language Processing (NLP) and Machine Learning.

---

## 🚀 Overview

This project allows users to upload their resume (PDF) and compare it with a job description to:

- Calculate a **match score**
- Extract **skills from resume**
- Identify **required job skills**
- Highlight **missing skills**
- Provide feedback for improvement

---

## 🎯 Features

- 📎 Upload Resume (PDF)
- 📝 Paste Job Description
- 🎯 Match Score Calculation (TF-IDF + Cosine Similarity)
- ✅ Extracted Resume Skills
- 📌 Required Job Skills
- ❌ Missing Skills Detection
- 🔥 Smart Feedback System
- 🌐 Interactive Streamlit UI

---

## 🧠 Tech Stack

- **Python**
- **Pandas, NumPy**
- **Scikit-learn**
- **NLP (TF-IDF Vectorization)**
- **Streamlit**
- **PyPDF2**

---resume_analyzer/
│
├── src/
│ ├── resume_parser.py
│ ├── job_matcher.py
│ ├── utils.py
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore

---

## ⚙️ How to Run Locally

### 1️⃣ Clone the repository
```bash
git clone https://github.com/Tapaswini-prog/resume_analyzer.git
cd resume_analyzer
Install dependencies:-
pip install -r requirements.txt
Run the application:-
streamlit run app.py
📊 How It Works
Resume text is extracted from PDF
Job description is taken as input
TF-IDF vectorization is applied
Cosine similarity calculates match score
Skills are extracted using keyword matching
Missing skills are identified
📸 Example Output
Match Score: 78%
Skills in Resume: Python, ML, Pandas
Missing Skills: SQL, NLP
🔮 Future Improvements
Add Deep Learning (BERT / LLM)
Improve skill extraction using NLP models
Deploy on cloud (Streamlit Cloud / AWS)
Add resume suggestions and scoring system
👩‍💻 Author

Tapaswini Das
B.Tech CSE (AI & ML)
Passionate about Machine Learning, NLP & AI applications

## 📁 Project Structure
