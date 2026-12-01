# Lex Bench – Full-Stack Document Intelligence & Management Web App

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Django](https://img.shields.io/badge/Django-5.2%20%7C%20DRF-green?logo=django)
![React](https://img.shields.io/badge/React-18-61DAFB?logo=react)
![REST API](https://img.shields.io/badge/REST%20API-Token%20Auth-purple)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange?logo=mysql)

## 📌 Project Overview
A full-stack document intelligence and management web application built with a **Django REST Framework** backend, **MySQL** ORM models, and a modern **React.js** frontend for asynchronous document upload, automated summarization, search filtering, and live status badge tracking.

---

## 🚀 Key Highlights & Resume Alignments
- **Django RESTful APIs**: Secure endpoints for user registration/login (Token Authentication), file/text document uploads, automated processing, search filtering, and deletion.
- **Dynamic React.js UI**: Modular components (`UploadPanel`, `DocumentList`, `AnalysisSummaryView`) rendering live analysis summaries, search queries, and status/risk badges (`COMPLETED`, `PROCESSING`, `LOW`/`MEDIUM`/`HIGH` risk) without full page reloads.
- **MySQL ORM Integration**: Relational models (`DocumentRecord`, `AnalysisLog`) tracking user ownership, file metadata, extracted JSON clauses, and processing latency logs.

---

## 📂 Repository Structure
```
Lex-Bench-FullStack-Document-App/
├── backend/
│   ├── config/                # Django settings (MySQL & SQLite), URLs
│   ├── documents/             # Models, analyzer engine, DRF views, tests
│   ├── sql/mysql_schema.sql   # MySQL DDL for document metadata & audit logs
│   ├── manage.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/        # UploadPanel, DocumentList, AnalysisSummaryView
│   │   ├── services/api.js    # Fetch API client with multipart upload & token headers
│   │   ├── App.jsx
│   │   └── App.css
│   ├── package.json
│   └── vite.config.js
└── README.md
```

---

## 📊 Running Locally

### 1. Backend
```bash
cd backend
python manage.py migrate
python manage.py test
python manage.py runserver
```

### 2. Frontend
```bash
cd frontend
npm install
npm run dev
```

---

## 👤 Author
**Kunisetty Giridhar Sai**  
- Email: [kunisettygiridharsai@gmail.com](mailto:kunisettygiridharsai@gmail.com)  
- LinkedIn: [linkedin.com/in/kunisetty-giridhar-sai](https://linkedin.com/in/kunisetty-giridhar-sai)  
- GitHub: [github.com/KUNISETTY-GIRIDHAR-SAI](https://github.com/KUNISETTY-GIRIDHAR-SAI)
