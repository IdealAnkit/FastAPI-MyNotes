<div align="center">

# 💧 MyNotes

### _A sleek notes app with a glass & water aesthetic_

[![FastAPI](https://img.shields.io/badge/FastAPI-0.135.1-009688?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com)
[![MongoDB](https://img.shields.io/badge/MongoDB-Atlas-47A248?style=for-the-badge&logo=mongodb)](https://www.mongodb.com/atlas)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python)](https://python.org)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=for-the-badge&logo=bootstrap)](https://getbootstrap.com)
[![Live](https://img.shields.io/badge/🚀%20Live%20Demo-fastapi--mynotes.onrender.com-00C897?style=for-the-badge)](https://fastapi-mynotes.onrender.com)

<br/>

![MyNotes Screenshot](UI/mainPage.png.jpg)

</div>

---

## ✨ Features

> 🔵 &nbsp;**Add Notes** — Write notes with a title, content, and importance flag
> 🔴 &nbsp;**Delete Notes** — Remove notes with a single click
> ⭐ &nbsp;**Mark as Important** — Highlight critical notes with a glowing badge
> 🎨 &nbsp;**Glass & Water UI** — Frosted glassmorphism with animated ocean gradients
> ⚡ &nbsp;**Fast & Async** — Powered by FastAPI's async request handling

---

## 🖥️ Preview

<div align="center">

| Feature | Description                                        |
| :-----: | :------------------------------------------------- |
|   🌊    | Animated deep-ocean gradient background            |
|   🪟    | Frosted glass cards with `backdrop-filter: blur()` |
|   🔵    | Glowing cyan headings & interactive inputs         |
|   🔴    | Ghost-style delete button with red glow on hover   |
|   ⭐    | Pill-shaped glowing "IMPORTANT" badge              |

</div>

---

## 🛠️ Tech Stack

<div align="center">

|     Layer      |        Technology        |
| :------------: | :----------------------: |
|  **Backend**   |    FastAPI + Uvicorn     |
|  **Database**  | MongoDB Atlas (PyMongo)  |
| **Templates**  |          Jinja2          |
|  **Frontend**  | Bootstrap 5 + Custom CSS |
| **Validation** |         Pydantic         |

</div>

---

## 📁 Project Structure

```
MyNotes/
│
├── 📄 main.py                  # App entry point
├── 📄 .env                     # ⚠️ Secret config (not committed to Git)
├── 📄 .gitignore               # Excludes .env, .venv, __pycache__
│
├── 📂 routes/
│   └── note.py                 # All note routes (GET, POST, DELETE)
│
├── 📂 models/
│   └── note.py                 # Pydantic data model
│
├── 📂 schemas/
│   └── note.py                 # MongoDB → dict serializers
│
├── 📂 config/
│   └── db.py                   # MongoDB connection (reads from .env)
│
├── 📂 templates/
│   └── index.html              # Jinja2 HTML template
│
├── 📂 static/
│   └── style.css               # Glass & water CSS theme
│
└── 📂 UI/
    └── mainPage.png.jpg        # App screenshot
```

---

## ⚙️ Getting Started

### 1️⃣ &nbsp;Clone the repository

```bash
git clone <repo-url>
cd MyNotes
```

### 2️⃣ &nbsp;Create & activate virtual environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

### 3️⃣ &nbsp;Install dependencies

```bash
pip install fastapi uvicorn "pymongo[srv]" jinja2 python-multipart python-dotenv
```

### 4️⃣ &nbsp;Configure environment variables

Create a `.env` file in the project root:

```env
MONGO_URI=mongodb+srv://<user>:<password>@<cluster>.mongodb.net
```

> ⚠️ **Never commit `.env` to Git.** It is already listed in `.gitignore`.

### 5️⃣ &nbsp;Run the server

```bash
uvicorn main:app --reload
```

🌐 Open **[https://fastapi-mynotes.onrender.com](https://fastapi-mynotes.onrender.com)** in your browser.

---

## 📡 API Reference

| Method | Endpoint       | Description                       |
| :----: | :------------- | :-------------------------------- |
| `GET`  | `/`            | Fetch & display all notes         |
| `POST` | `/`            | Create a new note                 |
| `POST` | `/delete/{id}` | Delete a note by MongoDB ObjectId |

---

## 🗄️ MongoDB Document Schema

```json
{
  "_id": "ObjectId (auto-generated)",
  "title": "Note Title",
  "content": "Note body text",
  "important": true
}
```

---

<div align="center">

Made with 💙 using **FastAPI** & **MongoDB**

<br/>

<img src="https://avatars.githubusercontent.com/u/155890684?v=4" width="50" style="border-radius: 50%"/>
<br><b>👨‍💻 Development</b>
<br><sub>
<a href="https://github.com/IdealAnkit">IdealAnkit</a><br>
Lead Developer
</sub>

</div>
