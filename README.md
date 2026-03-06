# 🤖 AI Customer Support Chatbot

An intelligent **AI-powered customer support chatbot** that answers user queries using **Retrieval Augmented Generation (RAG)**.
The system retrieves relevant knowledge from a local knowledge base and generates accurate responses using an LLM.

This project demonstrates how modern AI assistants like **ChatGPT, Gemini, and Claude** use **vector databases and retrieval systems** to provide contextual answers.

---

## 🚀 Features

* 💬 ChatGPT-style chat interface
* 🧠 Retrieval-Augmented Generation (RAG)
* 📚 Custom knowledge base using FAQ data
* ⚡ Fast API backend
* 🗂 Vector database for semantic search
* 💻 Fully responsive modern UI
* ⏳ Typing animation & loading indicators
* 📜 Conversation history
* 🧩 Modular architecture for easy scaling

---

## 🛠 Tech Stack

### Frontend

* React.js
* Vite
* CSS / Tailwind
* Axios

### Backend

* Python
* FastAPI
* Uvicorn

### AI & Data

* Ollama (LLM runtime)
* Llama3 Model
* ChromaDB (Vector Database)
* RAG Architecture

---

## 📂 Project Structure

```
ai-support-bot
│
├── backend
│   ├── main.py
│   ├── rag.py
│   └── requirements.txt
│
├── frontend
│   ├── src
│   │   ├── App.jsx
│   │   ├── Sidebar.jsx
│   │   ├── ChatArea.jsx
│   │   ├── main.jsx
│   │   ├── chat.jsx
│   │   ├── chatLayout.jsx
│   │   ├── chatWindow.jsx
│   │   └── index.css
│   │
│   └── package.json
│
├── data
│   └── faq.txt
│
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```
git clone https://github.com/YOUR_USERNAME/ai-support-bot.git
cd ai-support-bot
```

---

### 2️⃣ Backend Setup

Install dependencies

```
pip install fastapi uvicorn chromadb requests
```

Start server

```
cd backend
py -m uvicorn main:app --reload
```

Backend runs at

```
http://127.0.0.1:8000
```

---

### 3️⃣ Install Ollama

Download:

https://ollama.com

Run model:

```
ollama run llama3
```

---

### 4️⃣ Frontend Setup

```
cd frontend
npm install
npm run dev
```

Frontend runs at

```
http://localhost:5173
```

---

## 🧠 How It Works (RAG)

1. User sends a question
2. System searches the **vector database**
3. Relevant information is retrieved
4. Context + question is sent to **LLM**
5. AI generates an accurate answer

```
User Question
      ↓
Vector Search (ChromaDB)
      ↓
Retrieve Context
      ↓
Send to LLM (Llama3)
      ↓
AI Generated Answer
```

---

## 📚 Knowledge Base

The chatbot reads data from:

```
data/faq.txt
```

Example:

```
Our support email is support@company.com
Our office hours are Monday to Friday 9AM to 6PM
The company is located in Hyderabad, India
```

You can add **any company information** to build a custom support assistant.

---

## 🎯 Use Cases

* Customer Support Automation
* Company FAQ Bot
* AI Website Assistant
* SaaS Product Support
* Internal Knowledge Base AI

---

## 🌐 Future Improvements

* Authentication system
* Admin dashboard
* Chat history database
* Multi-language support
* Streaming responses
* Cloud deployment

---

## 👨‍💻 Author

**Veeranjaneyulu Makkela**

🎓 B.Tech ECE Graduate
💻 Full Stack Developer
🤖 AI Enthusiast

🔗 Portfolio
https://githanji.github.io/Anjisportfolio/

🔗 LinkedIn
https://www.linkedin.com/in/anjis/

🔗 GitHub
https://github.com/githanji

---

## ⭐ Support

If you like this project, please ⭐ star the repository.
