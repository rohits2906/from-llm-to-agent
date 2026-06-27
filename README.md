# 🤖 AI Masterclass Demo — Agentic AI for Working Professionals

> **"Don't just use AI tools. Become the person who builds AI-powered solutions."**

A complete, interactive masterclass demo built for working professionals — Python developers, software engineers, embedded engineers, and DevOps engineers — who want to turn their existing skills into AI advantage.

---

## 📸 What's Inside

| File | Description |
|------|-------------|
| `index.html` | Full interactive presentation page (open in browser — no server needed) |
| `agent_code/agent.py` | LangChain agent setup using Groq LLM |
| `agent_code/tools.py` | All tool definitions (`@tool` decorated Python functions) |
| `agent_code/main.py` | Entry point — run agents for any domain/role |
| `agent_code/requirements.txt` | All pip dependencies |
| `agent_code/.env.example` | API key template |

---

## 🚀 Quick Start

### Option 1 — Just open the demo page (no setup needed)
```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/ai-masterclass-demo.git
cd ai-masterclass-demo

# Open in browser — works 100% offline
open index.html          # macOS
start index.html         # Windows
xdg-open index.html      # Linux
```

### Option 2 — Run the actual Python agent

**Step 1: Clone and set up environment**
```bash
git clone https://github.com/YOUR_USERNAME/ai-masterclass-demo.git
cd ai-masterclass-demo/agent_code

# Create virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate       # macOS/Linux
.venv\Scripts\activate          # Windows
```

**Step 2: Install dependencies**
```bash
pip install -r requirements.txt
```

**Step 3: Set up your API key**
```bash
cp .env.example .env
# Open .env and add your Groq API key
# Get a FREE key at: https://console.groq.com
```

**Step 4: Run the agent**
```bash
python main.py
```

---

## 🎯 Role-Based Agent Goals

Open `main.py` and change `SELECTED_GOAL` to switch between demos:

```python
# 🐍 Python Developer — auto-fix failing tests
SELECTED_GOAL = GOAL_PYTHON_DEV

# ⚙️ DevOps Engineer — incident response at 2am
SELECTED_GOAL = GOAL_DEVOPS

# 🔌 Embedded Engineer — generate C init code from datasheet
SELECTED_GOAL = GOAL_EMBEDDED

# 📊 Data Analyst — find why Q3 revenue dropped
SELECTED_GOAL = GOAL_DATA_ANALYST

# 🖥️ Backend Developer — generate FastAPI CRUD API
SELECTED_GOAL = GOAL_BACKEND_DEV
```

---

## 🧠 How the Agent Works — The ReAct Loop

```
User Goal
    │
    ▼
┌─────────────────────────────────────────────┐
│                                             │
│  ① THINK  →  What should I do next?        │
│      │                                      │
│  ② ACT    →  Call a tool (Python function) │
│      │                                      │
│  ③ OBSERVE → Read the tool's output        │
│      │                                      │
│  Goal achieved? ──No──► back to ①          │
│      │                                      │
│     Yes                                     │
└──────┼──────────────────────────────────────┘
       ▼
  Final Answer
```

**Key insight:** The LLM never *runs* your code — it *decides* to call a function. You write the function. LangChain handles the loop.

---

## 🛠️ Available Tools

| Tool | Role | What it does |
|------|------|-------------|
| `run_tests(file)` | Python Dev | Runs pytest and returns pass/fail + tracebacks |
| `read_file(path)` | All | Reads any file from disk |
| `write_file(path, content)` | All | Writes/creates any file |
| `search_web(query)` | All | DuckDuckGo search for docs/solutions |
| `query_logs(service, n)` | DevOps | Fetches last N journalctl log lines |
| `scale_pod(service, n)` | DevOps | Kubectl scale deployment |
| `create_jira_ticket(...)` | DevOps | Creates incident ticket |
| `send_slack_alert(...)` | DevOps | Sends Slack notification |
| `run_sql(query)` | Data Analyst | Runs SQL and returns markdown table |

### Adding your own tool (takes 30 seconds)
```python
from langchain.tools import tool

@tool
def my_custom_tool(input_param: str) -> str:
    """
    Describe exactly what this tool does and when to use it.
    The LLM reads this docstring to decide when to call this tool.
    """
    # your Python code here
    return "result"
```
Then add it to the `tools = [...]` list in `agent.py`. Done.

---

## 🗂️ Project Structure

```
ai-masterclass-demo/
│
├── index.html                  ← Interactive presentation (open in browser)
│
├── agent_code/
│   ├── agent.py                ← LangChain agent + Groq LLM setup
│   ├── tools.py                ← All @tool decorated functions
│   ├── main.py                 ← Entry point with goals for each role
│   ├── requirements.txt        ← pip dependencies
│   └── .env.example            ← API key template
│
├── .gitignore
└── README.md
```

---

## 🏗️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **LLM** | `llama3-8b-8192` via [Groq](https://groq.com) (free tier, blazing fast) |
| **Agent Framework** | [LangChain](https://python.langchain.com) |
| **Agent Type** | Tool-calling agent (ReAct pattern) |
| **Vector DB** | ChromaDB / FAISS (for RAG tools) |
| **Embeddings** | `all-MiniLM-L6-v2` via HuggingFace |
| **Tracing** | [LangSmith](https://smith.langchain.com) (optional) |
| **Frontend** | Vanilla HTML + CSS + JS (zero dependencies, works offline) |

---

## 📚 Curriculum Context

This demo is part of a full **Generative AI Masterclass** covering:

```
Module 1 → LLM Fundamentals       (tokenization, prompting, hallucinations)
Module 2 → Embeddings & RAG        (Word2Vec → BERT, ChromaDB, FAISS, pipelines)
Module 3 → LangChain               (LCEL, memory, chains, LangSmith)
Module 4 → Agentic AI  ← YOU ARE HERE
           (ReAct loop, tools, multi-agent, end-to-end projects)
Module 5 → LLMOps & Deployment     (LangGraph, production patterns, CI/CD for AI)
```

---

## 💡 Interactive Demo Features

The `index.html` page includes:

- **Orbital role selector** — shows how AI applies to each professional role
- **Live terminal demo** — animated typewriter output for 3 scenarios
- **★ Agentic AI visualization** — watch the agent THINK → ACT → OBSERVE in real time
  - Switch between 5 roles mid-demo
  - Adjustable animation speed
  - Live output panel with metrics
- **ReAct loop explainer** — interactive click-through of each loop step
- **4-tab code viewer** — `agent.py`, `tools.py`, `main.py`, `requirements.txt` with copy buttons
- **Learning roadmap** — curriculum arc from beginner → production

---

## 🔑 Getting Your API Keys

### Groq API (Required — Free)
1. Go to [console.groq.com](https://console.groq.com)
2. Sign up (free)
3. Create API key
4. Add to `.env` as `GROQ_API_KEY=...`

### LangSmith (Optional — Free tier available)
1. Go to [smith.langchain.com](https://smith.langchain.com)
2. Sign up
3. Create API key
4. Add to `.env` as `LANGCHAIN_API_KEY=...`
5. Set `LANGCHAIN_TRACING_V2=true`

LangSmith lets you see every reasoning step the agent takes — like a debugger for AI.

---

## 🌐 Deploy the Demo Page

### GitHub Pages (Free — recommended)
```bash
# In your GitHub repo settings:
# Settings → Pages → Source → Deploy from branch → main → / (root)
# Your page will be live at: https://YOUR_USERNAME.github.io/ai-masterclass-demo
```

### Netlify (Free — drag and drop)
1. Go to [netlify.com](https://netlify.com)
2. Drag the `index.html` file onto the deploy area
3. Get a live URL instantly

### Local (no internet needed)
```bash
open index.html  # works completely offline
```

---

## 🙋 FAQ

**Q: Do I need to install anything to run the HTML demo?**
No. Open `index.html` directly in Chrome/Firefox. Everything is self-contained.

**Q: Which Python version is needed?**
Python 3.9 or higher recommended.

**Q: Is Groq really free?**
Yes — Groq has a generous free tier (6000 RPM on llama3-8b-8192) that's more than enough for demos and learning.

**Q: Can I use OpenAI instead of Groq?**
Yes. Replace `ChatGroq` in `agent.py` with `ChatOpenAI` from `langchain_openai` and set `OPENAI_API_KEY` in `.env`.

**Q: How do I add more tools for my specific domain?**
See the "Adding your own tool" section above — it takes under 1 minute.

---

## 📄 License

MIT License — free to use, modify, and share for educational purposes.

---

## 👨‍🏫 About

Built as part of an AI Masterclass curriculum for working professionals. Covers the full journey from LLM fundamentals to production-grade agentic AI systems.

**Stack:** Python · LangChain · Groq · ChromaDB · FAISS · LangSmith

---

*If this helped you, ⭐ star the repo — it helps others find it!*
