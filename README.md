# 📝 NotesApp-Python-FastAPI

A simple CRUD notes web app built with **FastAPI**, **MongoDB**, and **Jinja2 Templates**.

## 🚀 Features
- Create new notes using HTML form
- Display all notes on homepage
- Uses MongoDB (via PyMongo)
- Jinja2 templating
- Async FastAPI routes

## 🛠️ Tech Stack
- Python 3.10+
- FastAPI
- Uvicorn
- Jinja2
- PyMongo

## ▶️ Run Locally

```bash
git clone https://github.com/kamranzafar4343/NotesApp-Python-FastAPI.git
cd NotesApp-Python-FastAPI
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
