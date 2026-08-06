# 📄 DocAssist

An AI-powered document assistant that lets users upload PDF files, ask questions about their documents, and receive context-aware answers using Retrieval-Augmented Generation (RAG).

---

## ✨ Features

- 📄 Upload PDF documents
- 💬 Multi-chat conversations
- 🧠 Context-aware AI responses using RAG
- 🔎 Semantic search with OpenAI embeddings
- 📂 Separate storage for chats, messages, and embeddings
- 🗑 Delete and clear conversations
- 💾 Persistent chat history
- ⚡ FastAPI backend with React frontend

---

## 🛠 Tech Stack

### Frontend
- React.js
- JavaScript
- CSS

### Backend
- FastAPI
- Python
- OpenAI API

### AI
- GPT-4o Mini
- text-embedding-3-small

### Storage
- JSON
- Local File Storage

---

## 📁 Project Structure

```
ai-research-assistant/
│
├── backend/
│   ├── services/
│   │   ├── llm_service.py
│   │   ├── embedding_service.py
│   │   ├── message_service.py
│   │   ├── chat_service.py
│   │   └── search_service.py
│   │
│   ├── storage/
│   │   ├── chats.json
│   │   ├── messages/
│   │   ├── embeddings/
│   │   └── documents/
│   │
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── components/
│   └── services/
│
└── README.md
```

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/docassist.git
```

### Backend

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn main:app --reload
```

### Frontend

```bash
cd frontend

npm install

npm run dev
```

---

## 🔑 Environment Variables

Create a `.env` file inside the backend folder.

```env
OPENAI_API_KEY=your_openai_api_key
```

---

## 📷 Screenshots

## 📷 Home

![Home](assets/home.png)

## 💬 Chat

![Chat](assets/chat.png)

## 📄 Upload

![Upload](assets/upload.png)
---

## 🔄 Workflow

```
Upload PDF
      │
      ▼
Extract Text
      │
      ▼
Chunk Document
      │
      ▼
Generate Embeddings
      │
      ▼
Store Embeddings
      │
      ▼
User Question
      │
      ▼
Semantic Search
      │
      ▼
Relevant Chunks
      │
      ▼
GPT-4o Mini
      │
      ▼
AI Response
```

---

## 🎯 Future Improvements

- FAISS Vector Database
- Streaming Responses
- User Authentication
- Multiple Document Search
- Cloud Storage
- Dark Mode
- Export Chat History

---

## 👩‍💻 Author

**Rutuja**

Built as a learning project to explore Retrieval-Augmented Generation (RAG), React, FastAPI, and OpenAI APIs.
