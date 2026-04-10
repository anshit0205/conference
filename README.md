# ConferaX — Autonomous Conference Intelligence Engine

A **SOTA multi-agent conference strategy system** built with CrewAI and Groq.
Replicates and extends the Google Opal ConferaX workflow.

---

## 🏗️ Project Structure

```
conferax/
├── main.py                  # Entry point — run this
├── agents.py                # All 8 CrewAI agents
├── tasks.py                 # All 8 tasks with exact prompts
├── crew.py                  # Pipeline orchestration
├── config/
│   └── settings.py          # Model + config settings
├── report/
│   └── html_generator.py    # HTML report generator
├── output/                  # Generated after run (auto-created)
│   ├── strategy_profile.txt
│   ├── sponsor_output.txt
│   ├── speaker_output.txt
│   ├── venue_output.txt
│   ├── pricing_output.txt
│   ├── gtm_output.txt
│   ├── ops_output.txt
│   ├── final_report.txt
│   └── conferax_report.html ← Open in browser
├── .env                     # Your API keys (never commit this)
└── requirements.txt
```

---

## ⚡ Setup (5 minutes)

### 1. Clone / open in VS Code
```bash
cd conferax
```

### 2. Create virtual environment
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your API keys to `.env`
```
GROQ_API_KEY=your_groq_api_key_here
SERPER_API_KEY=your_serper_api_key_here
```

Get free keys:
- **Groq**: https://console.groq.com (free, fast)
- **Serper**: https://serper.dev (100 free searches/month)

### 5. Run ConferaX
```bash
python main.py
```

---

## 🤖 Agent Pipeline

```
USER INPUTS (14 fields)
        │
        ▼
┌─────────────────────────┐
│  1. ORCHESTRATOR        │  → Conference Strategy Profile
│     (Central Brain)     │
└─────────────┬───────────┘
              │ (feeds all agents below)
    ┌─────────┼──────────────┬──────────────┐
    ▼         ▼              ▼              ▼
┌────────┐ ┌────────┐ ┌──────────┐ ┌─────────┐
│2.SPON- │ │3.SPEAK-│ │4. VENUE  │ │5. GTM & │
│  SOR   │ │ ER &   │ │  INTEL   │ │AUDIENCE │
│ INTEL  │ │ AGENDA │ │          │ │DISCOVERY│
└────────┘ └────────┘ └──────────┘ └─────────┘
    │           │           │            │
    └─────────┬─┘           │            │
              ▼             ▼            │
        ┌──────────┐  ┌──────────┐      │
        │6.PRICING │  │7. EVENT  │      │
        │& FOOTFALL│  │   OPS &  │      │
        │          │  │   RISK   │      │
        └────┬─────┘  └────┬─────┘      │
             └─────────────┴────────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │ 8. FINAL REPORT │
                  │   SYNTHESIZER   │
                  └────────┬────────┘
                           │
                           ▼
                  conferax_report.html
```

---

## 🔧 Switching LLMs

In `config/settings.py`:

```python
# Groq (current - fast & free)
GROQ_MODEL = "llama-3.3-70b-versatile"

# To switch to OpenAI, change agents.py get_llm():
# from langchain_openai import ChatOpenAI
# return ChatOpenAI(model="gpt-4o", api_key=os.getenv("OPENAI_API_KEY"))

# To switch to Anthropic Claude:
# from langchain_anthropic import ChatAnthropic
# return ChatAnthropic(model="claude-opus-4-5", api_key=os.getenv("ANTHROPIC_API_KEY"))
```

---

## 🏆 Competitive Advantages Over Opal

| Feature | Google Opal | ConferaX (CrewAI) |
|---------|-------------|-------------------|
| LLM flexibility | Gemini only | Groq / GPT-4o / Claude |
| Web search | Gemini grounding | Serper (real Google results) |
| Local run | No | Yes |
| PDF export | HTML only | HTML + extensible to PDF |
| Memory/Learning | No | Can add with CrewAI memory |
| Custom agents | No | Fully extensible |
| Cost | Google pricing | Groq = free |
| Offline | No | Yes (with Ollama) |

---

## 📝 Notes

- First run takes ~10-15 minutes (8 sequential LLM calls)
- All outputs saved to `/output/` folder
- Open `conferax_report.html` in any browser for the final report
- Groq has rate limits — if you hit them, add `time.sleep(5)` between phases in `crew.py`
