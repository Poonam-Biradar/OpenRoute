# 🚀 OpenRoute – Intelligent AI Chat Router

OpenRoute is a full-stack AI-powered chat platform that automatically routes user queries to the most suitable large language model (LLM). It provides a seamless chat experience with optimized responses, real-time updates, and an intuitive user interface.

---

## 📌 Features

* 🤖 AI Chat Interface
* 🔀 Intelligent Model Routing
* 💬 Real-time Chat with Firebase
* 📜 Chat History Sidebar
* ⚡ Fast and Responsive UI
* 🔐 User-based Conversations

---

## 🖥️ Tech Stack

### Frontend

* React.js
* Vite
* Tailwind CSS
* Firebase (Firestore)

### Backend

* FastAPI
* Python
* Uvicorn

---

## ⚙️ Installation & Setup

### 🔹 1. Clone the repository

```bash id="2x8nva"
git clone https://github.com/Poonam-Biradar/OpenRoute.git
cd OpenRoute
```

---

### 🔹 2. Setup Backend

```bash id="5s8kzv"
cd backend/SRM-backend/backend

python -m venv venv
venv\Scripts\activate

pip install -r req.txt

python -m uvicorn app.main:app --reload
```

Backend runs at: http://127.0.0.1:8000

---

### 🔹 3. Setup Frontend

```bash id="9zk3lm"
cd frontend/smart-ai-hub

npm install
npm run dev
```

Frontend runs at: http://localhost:5173

---

## 🔗 How It Works

1. User enters a query
2. Backend processes the request
3. The system selects the most suitable LLM
4. Response is displayed in the chat interface

---
