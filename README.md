 🏥 AI Medical Report Generator

A professional AI-powered Medical Report Generator built using:

- 🔐 Login Authentication
- 🧠 Retrieval-Augmented Generation (RAG)
- 📊 FAISS Vector Database
- 🤖 OpenAI GPT
- 📄 PDF Report Generation
- ⚡ uv Environment Management

This system allows authorized users (Doctors/Admins) to generate structured, hospital-style medical reports and download them as professional PDF documents.

---

## 🚀 Features

- Secure Login Authentication System
- RAG-based Medical Knowledge Retrieval
- Structured AI-Generated Medical Reports
- Professional Hospital-Style Formatting
- Automatic PDF Export
- Secure API Key Handling using `.env`
- Clean Modular Architecture
- uv-based Environment Management

---

## 🧠 How It Works

1. User logs in with valid credentials.
2. User enters patient details (symptoms, diagnosis, test results).
3. System retrieves relevant medical guidelines using FAISS.
4. Retrieved context is injected into OpenAI prompt (RAG).
5. GPT generates a structured medical report.
6. Report is formatted and exported as a professional PDF.

---

## 📂 Project Structure


medical_report_ai/
│
├── app.py # Main Gradio application
├── rag_engine.py # RAG + FAISS logic
├── pdf_generator.py # PDF generation logic
├── data/
│ └── medical_guidelines.txt
├── reports/ # Generated PDF reports
├── .env # OpenAI API key (not pushed to GitHub)
├── .gitignore
└── README.md


---

## 🔐 Demo Login Credentials


Username: doctor1
Password: password123


OR


Username: admin
Password: admin123


---

## ⚙️ Installation Guide (Using uv)

### 1️⃣ Create Virtual Environment

```bash
uv venv
2️⃣ Install Required Dependencies
uv pip install openai gradio python-dotenv faiss-cpu numpy reportlab
3️⃣ Add OpenAI API Key

Create a file named .env in the project root:

OPENAI_API_KEY=your_openai_api_key_here

⚠ Important:

Do NOT upload .env to GitHub.

Ensure .env is included in .gitignore.

4️⃣ Run the Application
uv run app.py

Then open your browser:

http://127.0.0.1:7860
🧪 Example Test Case

Patient Name: Rahul Sharma
Age: 35
Gender: Male
Symptoms: Fever, dry cough, fatigue
Diagnosis: Acute Viral Infection
Test Results: CBC normal

Output:

Structured medical report

Downloadable professional PDF

🛡 Security Measures

API Key stored securely in .env

.gitignore prevents sensitive files from being uploaded

Login authentication required

Modular architecture for easy scaling

🧰 Technology Stack

Python

OpenAI GPT-4o-mini

FAISS

NumPy

ReportLab

Gradio

python-dotenv

uv (Python package manager)

🚀 Future Improvements

Role-Based Access Control (Admin / Doctor)

Database Integration (SQLite / PostgreSQL)

Patient Report History

Cloud Deployment (AWS / Render)

Multi-specialty Medical Knowledge Base

Audit Logging System

⚠ Disclaimer

This project is built for educational and demonstration purposes only.
It is not intended for real clinical decision-making.

👨‍💻 Project Highlights

This project demonstrates:

Retrieval-Augmented Generation (RAG)

Vector Database Integration (FAISS)

Secure AI API Handling

Prompt Engineering

End-to-End AI Application Development

Authentication System Implementation

Professional PDF Report Formatting

⭐ If you found this project useful, consider giving it a star on GitHub.


---

After pasting this:

Run:

```bash
git add README.md
git commit -m "Added professional README"