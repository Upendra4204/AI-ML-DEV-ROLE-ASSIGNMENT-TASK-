# 🔍 AI-ML-DEV-ROLE-ASSIGNMENT – Task 1 (Name Matcher)

This project is built as part of the **AI/ML Developer Assignment – Task 1**.  
The goal is to build a **Name Matching System** that finds the closest names from a dataset when a user starts typing.  

The application is implemented using:
- **FastAPI** (backend)
- **Sentence-Transformers** (to generate embeddings)
- **FAISS** (vector similarity search)
- **HTML + CSS + JavaScript** (frontend with live suggestions)

---

## 🎥 Demo Video
A full demo of the project being **executed, tested, and run locally** is available here:  
👉 [Google Drive Demo Video](https://drive.google.com/file/d/1WYXQGZRUk_luWtfLE9OVhlqd3tNhfMze/view?usp=sharing)

---

## 📂 Project Structure
task1_name_matcher/
│── app.py # FastAPI backend (API + serve frontend)
│── utils.py # Embedding + FAISS similarity functions
│── names.txt # Dataset (50 names starting with S)
│── requirements.txt # Dependencies
│── templates/
└── index.html # Frontend (HTML + CSS + JS for live search)
│── README.md # Documentation

---

## ⚙️ Setup Instructions

### 1. Clone the Repo
```bash
git clone https://github.com/Upendra4204/AI-ML-DEV-ROLE-ASSIGNMENT-TASK-.git
cd AI-ML-DEV-ROLE-ASSIGNMENT-TASK-
2. Create Virtual Environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # (Linux/Mac)
venv\Scripts\activate      # (Windows)
3. Install Dependencies
pip install -r requirements.txt
4. Run the FastAPI Server
http://127.0.0.1:8000/

