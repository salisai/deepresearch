# DeepResearch

An autonomous AI research assistant that takes a single query and returns a fully written, detailed research report. Built on the OpenAI Agents SDK with a multi-agent pipeline. Reading 7 different web pages is very difficult and time-consuming. Why not just through one prompt get all knowledge of seven pages and take less time to read it. Isn't it a good usecase?

---

<br/>

## How It Works

DeepSearch uses four specialized agents that work in sequence. Each agent does one job and passes its output to the next. But th search agent internally searches concurrently.

```
Your Query
    │
    ▼
┌─────────────────┐
│  Planner Agent  │  Breaks your query into 7 targeted web search terms
└────────┬────────┘
         │  WebSearchPlan (structured)
         ▼
┌─────────────────┐
│  Search Agent   │  Runs all 7 searches concurrently, summarizes each
└────────┬────────┘
         │  list of search summaries
         ▼
┌─────────────────┐
│  Writer Agent   │  Synthesizes everything into a 1000+ word report
└────────┬────────┘
         │  ReportData (summary + full report + follow-up questions)
         ▼
┌─────────────────┐
│   Push Agent    │  Sends a desktop notification when done
└─────────────────┘
```
---
<br/>

### The Agents

**1. Planner Agent** (`planner_agent.py`)
Takes your raw query and thinks about the best way to research it. Returns a structured plan of 7 search terms(you can change it), each with a reason for why that search is useful. Uses `gpt-4o-mini`.

**2. Search Agent** (`search_agent.py`)
Receives one search term at a time and searches the web for it. Returns a concise 2-3 paragraph summary of the findings. All 5 searches run concurrently to save time. Uses `gpt-4o-mini`.

**3. Writer Agent** (`writer_agent.py`)
Receives the original query and all 5 search summaries. Writes a full research report in markdown — minimum 1000 words, with headers, analysis, and conclusions. Also produces a short 2-3 sentence summary and suggested follow-up questions. Uses `gpt-4o` (the only agent worth the upgrade — it's writing long-form content).

**4. Push Agent** (`push_agent.py`)
Sends a desktop notification with the short summary when the report is ready. Uses `plyer` for native OS notifications — no external service needed. Uses `gpt-4.1-nano`.

---

## Project Structure

```
deepsearch/
├── main.py                  ← Entry point, run this
├── .env                     ← Your API key goes here
├── requirements.txt
└── src/
    ├── __init__.py
    ├── research_manager.py  ← Orchestrates the full pipeline
    ├── planner_agent.py     ← Agent 1: plans searches
    ├── search_agent.py      ← Agent 2: searches the web
    ├── writer_agent.py      ← Agent 3: writes the report
    └── push_agent.py        ← Agent 4: sends notification
```

<br/>

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/salisai/deepsearch.git
cd deepsearch
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Your `requirements.txt` should contain:

```
openai-agents
python-dotenv
plyer
requests
pydantic
```

### 4. Set up your API key

Create a `.env` file in the root of the project:

```
OPENAI_API_KEY=sk-your-key-here
```

You can get your key from [platform.openai.com](https://platform.openai.com).

---

## Running It

```bash
python main.py
```


Type your query in `main.py` and run it. 
```bash
python main.py
```
You'll see live status updates in the terminal as each stage completes:

```
View trace: https://platform.openai.com/traces/trace?trace_id=...
Planning searches...
Planned 5 searches. Searching the web...
Searching... 1/5 completed
Searching... 2/5 completed
...
Completed 5 searches. Writing report...
Report written. Sending notification...
Done! Research complete.

# Your Full Report in Markdown
...
```

When complete, a desktop notification will pop up with a short summary of the findings.

---

<br/>

## Tracing

Every run generates a trace link printed at the start:

```
View trace: https://platform.openai.com/traces/trace?trace_id=xxx
```

Open this in your browser to see a full step-by-step breakdown of every agent call, tool use, input, and output. Extremely useful for debugging or understanding what the agents are doing under the hood.

---

<br/>

## Notes

- The full pipeline typically takes **1-2 minutes** depending on query complexity
- The writer agent uses `gpt-4o` — this is intentional. Long-form synthesis needs the stronger model. All other agents use `mini` or `nano` to keep costs low
- Search context is set to `low` to minimize token usage without sacrificing summary quality
- The 5 searches run **concurrently** — if it were sequential it would take 5× longer

---

<br/>

## Coming Soon

- Web interface (React or Next.js)
- Export report to `.md` or `.pdf` file
- Adjustable search depth
- Follow-up question chaining

---
