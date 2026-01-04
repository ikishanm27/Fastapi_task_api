# 📝 Task CRUD API – FastAPI

A simple **CRUD REST API** built using **FastAPI**, **SQLAlchemy**, and **PostgreSQL**.

This project demonstrates backend fundamentals:
- API design
- Database integration
- Clean code structure
- Proper HTTP status codes

---

## 🚀 Features

- Create Task
- Get All Tasks
- Update Task (PATCH)
- Delete Task
- Swagger UI for testing

---

## 🛠️ Tech Stack

- FastAPI
- SQLAlchemy
- PostgreSQL
- Uvicorn

---

## 📂 Project Structure

CRUD/
├── app/
│ ├── main.py
│ ├── db.py
│ ├── models.py
│ ├── schemas.py
│ ├── routers.py
│ └── services.py
├── venv/
├── requirements.txt
└── README.md


---

## ▶️ How to Run Locally

## 1. Clone Repository
```bash
git clone https://github.com/your-username/task-crud-fastapi.git
cd task-crud-fastapi

## 2. Create Virtual Environment

python -m venv venv
venv\Scripts\activate

## 3. Install Dependencies

pip install -r requirements.txt

## 4. Run Server from CRUD directory

uvicorn main:app --reload


