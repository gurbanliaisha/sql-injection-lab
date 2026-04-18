# SQL Injection Vulnerable FastAPI Lab

## 🧠 Overview
This project is a deliberately vulnerable web application built using **FastAPI** and **SQLite** to demonstrate SQL Injection attacks in a controlled and educational environment.

It is designed for learning **web security fundamentals**, especially authentication bypass techniques.

---

## ⚙️ Tech Stack
- FastAPI (Python backend)
- SQLite database
- HTML / CSS / JavaScript frontend
- Burp Suite for testing

---

## ⚠️ Security Vulnerability

### 🔴 SQL Injection
The `/api/login` endpoint is vulnerable due to unsafe string concatenation:

```python
query = f"SELECT id, username, email FROM users WHERE username = '{username}' AND password = '{password}'"
