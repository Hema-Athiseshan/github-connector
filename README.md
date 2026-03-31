# 🚀 GitHub Connector API (FastAPI)

## 📌 Overview
This project is a GitHub Cloud Connector built using FastAPI.  
It integrates with GitHub’s REST API to perform key operations such as fetching repositories, listing issues, and creating issues.

The application demonstrates:
- External API integration
- Secure authentication using Personal Access Token (PAT)
- Clean and modular backend architecture
- RESTful API design

---

## ✨ Features

- 🔐 Secure authentication using GitHub Personal Access Token
- 📦 Fetch repositories for any GitHub user
- 🐞 List issues from a repository
- 📝 Create a new issue in a repository
- 📄 Interactive API documentation (Swagger UI)

---

## 🛠️ Tech Stack

- Language: Python 3.11
- Framework: FastAPI
- HTTP Client: Requests
- Environment Management: python-dotenv

---

## 📁 Project Structure

```
github-connector/
│
├── app/
│   ├── main.py
│   ├── routes/
│   │   └── github.py
│   ├── services/
│   │   └── github_service.py
│   └── core/
│       └── config.py
│
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository
```
git clone <your-repo-url>
cd github-connector
```

### 2. Create Virtual Environment
```
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file in the root directory and add:

```
GITHUB_TOKEN=your_personal_access_token
```

Generate your token from:
https://github.com/settings/tokens  

Required scope:
- repo

---

## ▶️ Run the Application

```
uvicorn app.main:app --reload
```

---

## 📄 API Documentation

Once the server is running, open:

http://127.0.0.1:8000/docs  

This provides an interactive Swagger UI to test all endpoints.

---

## 🔗 API Endpoints

### Get Repositories
```
GET /repos?username={username}
```

### List Issues
```
GET /issues?owner={owner}&repo={repo}
```

### Create Issue
```
POST /create-issue
```

Parameters:
- owner – GitHub username
- repo – Repository name
- title – Issue title
- body – Issue description

---

## 🧪 Example Usage

- Fetch repositories of a user  
- Retrieve issues from a repository  
- Create a new issue programmatically  

---

## 🚧 Error Handling

The API includes basic error handling for:
- Invalid user or repository  
- Failed API responses from GitHub  
- Missing input parameters  

---

## 🔮 Future Improvements

- OAuth 2.0 authentication support  
- Pagination for large datasets  
- Logging and monitoring  
- Unit and integration tests  

---

## 👨‍💻 Author

Hema Athiseshan

---
