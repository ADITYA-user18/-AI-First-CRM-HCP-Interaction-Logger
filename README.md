# 🧬 AI-First CRM – HCP Interaction Logger

An AI-powered, full-stack CRM module for pharmaceutical field representatives to log interactions with Healthcare Professionals (HCPs) through natural language — no manual form-filling required.

> Built for the **AI-First CRM HCP Module** technical assignment.
# Demo Page
<img width="1918" height="908" alt="image" src="https://github.com/user-attachments/assets/3a33ff89-586b-41d9-9d54-16bcfdba1bb2" />




## 🎥 Demo

**Split-screen interface:** AI chat on the right fills the form on the left automatically.

| AI Chat Input | Result |
|---|---|
| `"Today I met with Dr. Smith, a Cardiologist at City Hospital..."` | Fills entire form |
| `"Change the sentiment to negative"` | Updates only sentiment |
| `"Summarize this interaction"` | Writes professional summary |
| `"What follow-up should I take?"` | Suggests 5 action items |

---

## ✨ Features

- **AI-Controlled Form** — The form is populated exclusively via the AI agent. No manual data entry.
- **5 LangGraph Tools** — Each mapped to a specific sales workflow action.
- **Dark / Light Mode Toggle** — Professional UI with Google Inter font.
- **Markdown Rendering** — AI responses display formatted like ChatGPT.
- **MySQL Persistence** — Interaction data saved via SQLAlchemy ORM.
- **Redux State Management** — Global form + chat state handled with Redux Toolkit.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | React 18 (Vite), Redux Toolkit, React-Markdown |
| **Backend** | Python 3.12, FastAPI, Uvicorn |
| **AI Framework** | LangGraph, LangChain |
| **LLM** | Groq API (`llama-3.1-8b-instant`) |
| **Database** | MySQL (via SQLAlchemy + PyMySQL) |
| **Font** | Google Inter |

---

## 🤖 LangGraph Agent & Tools

The LangGraph agent is responsible for managing all HCP interaction workflows. A Python keyword-based intent classifier instantly routes each user message to the correct tool — making exactly **one LLM call per request**.

### The 5 Tools

| # | Tool | Trigger | Description |
|---|---|---|---|
| 1 | `log_interaction` | *"I met with Dr. Smith..."* | Extracts structured JSON from natural language using LLM entity extraction to fill the CRM form |
| 2 | `edit_interaction` | *"Change the name to Dr. John"* | Surgically updates only specified fields while keeping all other data intact |
| 3 | `summarize_interaction` | *"Summarize this interaction"* | Generates a professional 3rd-person CRM summary for management review |
| 4 | `suggest_followup` | *"What follow-up should I take?"* | Acts as an AI pharma sales coach with 5-point follow-up strategy |
| 5 | `get_interaction_insights` | *"Best practices for Oncologists?"* | General pharma sales guidance and HCP engagement strategies |

---

## 📁 Project Structure

```
crm-hcp-module/
├── backend/
│   ├── main.py              # FastAPI app entry point
│   ├── config.py            # Pydantic Settings (env management)
│   ├── database.py          # SQLAlchemy engine + session
│   ├── schemas.py           # Pydantic request/response models
│   ├── requirements.txt     # Python dependencies
│   ├── .env.example         # Environment variable template
│   ├── agent/
│   │   └── hcp_agent.py     # LangGraph tools + intent router
│   ├── models/
│   │   └── interaction.py   # SQLAlchemy ORM model
│   └── routers/
│       ├── chat.py          # POST /api/chat/
│       └── interactions.py  # CRUD /api/interactions/
└── frontend/
    ├── index.html           # Google Inter font, SEO meta tags
    ├── vite.config.js       # Vite + API proxy config
    └── src/
        ├── App.jsx          # Root: dark mode toggle + split layout
        ├── index.css        # Full design system (light + dark)
        ├── main.jsx         # Redux Provider + React Hot Toast
        ├── components/
        │   ├── InteractionForm.jsx   # AI-controlled form (left panel)
        │   └── ChatPanel.jsx         # Chat UI with Markdown (right panel)
        ├── store/
        │   ├── store.js
        │   ├── interactionSlice.js   # fillForm / editForm reducers
        │   └── chatSlice.js
        └── services/
            └── api.js               # Axios client
```

---

## 🚀 Setup & Running

### Prerequisites
- Python 3.10+
- Node.js 18+
- MySQL database (local or cloud — e.g., Aiven)
- Groq API key → [console.groq.com](https://console.groq.com)

### 1. Clone the Repository
```bash
git clone https://github.com/ADITYA-user18/-AI-First-CRM-HCP-Interaction-Logger.git
cd -AI-First-CRM-HCP-Interaction-Logger
```

### 2. Backend Setup
```bash
cd backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your Groq API key and MySQL URL
```

**`.env` file:**
```env
GROQ_API_KEY=gsk_your_key_here
DATABASE_URL=mysql+pymysql://user:password@host:port/dbname
```

**Create MySQL database:**
```sql
CREATE DATABASE crm_hcp;
```

**Start the backend:**
```bash
uvicorn main:app --reload --port 8000
```

### 3. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

Open **http://localhost:5173** in your browser.

---

## 💬 Demo Prompts

Use these in the AI chat panel to demonstrate all 5 tools:

**1. Log Interaction:**
```
Today I met with Dr. Smith, a Cardiologist, at City Hospital. We discussed 
Product X efficacy. Sentiment was very positive. I shared brochures and 
samples. I need to follow up in two weeks about trial results.
```

**2. Edit Interaction:**
```
Sorry, the name was actually Dr. John and the sentiment was negative.
```

**3. Summarize:**
```
Can you summarize this interaction for my manager?
```

**4. Follow-up Suggestions:**
```
What specific follow-up actions should I take based on this meeting?
```

**5. Insights:**
```
What are best practices for engaging a Cardiologist who showed positive interest?
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/chat/` | Send message to LangGraph agent |
| `GET` | `/api/interactions/` | List all saved interactions |
| `POST` | `/api/interactions/` | Save a new interaction |
| `GET` | `/api/interactions/{id}` | Get specific interaction |
| `PUT` | `/api/interactions/{id}` | Update interaction |
| `DELETE` | `/api/interactions/{id}` | Delete interaction |

Interactive API docs: **http://localhost:8000/docs**

---

## 📋 Assignment Checklist

- [x] React UI with Redux for state management
- [x] Python FastAPI backend
- [x] LangGraph AI agent framework
- [x] Groq LLM integration
- [x] MySQL database with SQLAlchemy ORM
- [x] Google Inter font
- [x] 5 LangGraph tools (Log, Edit, Summarize, Follow-up, Insights)
- [x] Split-screen UI (form + chat)
- [x] Natural language form population
- [x] Dark / Light mode toggle
- [x] Markdown-rendered AI responses
