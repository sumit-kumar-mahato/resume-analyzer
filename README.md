# Skill Gap Analyzer 🧠

**AI-powered resume & job description analysis using LangChain + LangGraph + Groq**

## Quick Start

```bash
# 1. Clone/Create project
mkdir skill-gap-analyzer && cd skill-gap-analyzer

# 2. Create .env
echo "GROQ_API_KEY=gsk_your_key_here" > .env

# 3. Install
pip install -r requirements.txt

# 4. Run
streamlit run app.py
```

**Open:** http://localhost:8501

## 📦 What's Inside

- **state.py** - Shared state (TypedDict)
- **agents.py** - 8 agents (state → state pattern)
- **graph.py** - LangGraph orchestration
- **app.py** - Streamlit UI + deployment ready
- **prompts.py** - LLM prompts
- **pdf_parser.py** - PDF utilities

## ✨ Features

✅ Resume PDF upload & parsing
✅ Job description analysis
✅ Semantic skill matching
✅ Gap identification & evaluation
✅ Learning path recommendations
✅ Interactive Q&A
✅ Streamlit Cloud ready

## 🎯 How It Works

```
Upload Resume + JD
    ↓
JD_AGENT extracts requirements
    ↓
RESUME_AGENT extracts skills
    ↓
GAP_AGENT matches skills (semantic)
    ↓
EVALUATION_AGENT rates fit
    ↓
RECOMMENDATION_AGENT creates learning paths
    ↓
Display results + interactive chat
```

## 🚀 Deploy

```bash
# Streamlit Cloud
1. Push to GitHub
2. Visit https://share.streamlit.io
3. Select your repo + app.py
4. Add GROQ_API_KEY in Secrets
5. Deploy!
```

## 🔧 Environment

```
GROQ_API_KEY=gsk_your_key
GROQ_MODEL=mixtral-8x7b-32768
```

## 📝 Files Overview

| File | Purpose |
|------|---------|
| state.py | Unified TypedDict state |
| agents.py | All 8 agents (def agent(state) -> state) |
| graph.py | LangGraph + conditional routing |
| app.py | Streamlit UI (3 modes) |
| prompts.py | LLM prompts |
| pdf_parser.py | PDF text extraction |
| requirements.txt | Dependencies |

## 💡 Agent Pattern

Following your friend's style:

```python
def agent_name(state: SkillGapState) -> SkillGapState:
    state["active_agent"] = "AGENT_NAME"
    # ... logic ...
    state["output"] = result
    return state
```

Every agent takes full state, modifies it, returns it.

## 🎓 Agents

1. **orchestrator_agent** - Routes between agents
2. **jd_agent** - Extract job requirements
3. **resume_agent** - Extract resume skills
4. **skill_rag_agent** - Infer parent skills
5. **gap_agent** - Semantic matching
6. **evaluation_agent** - LLM-based evaluation
7. **recommendation_agent** - Learning paths
8. **chat_agent** - Q&A about results

## 📊 Example Flow

```
Input: Resume + Job Description
  ↓
Orchestrator: Start with JD_AGENT
  ↓
JD_AGENT: state["jd_requirements"] = [...]
  ↓
Orchestrator: Next is RESUME_AGENT
  ↓
RESUME_AGENT: state["resume_evidence"] = [...]
  ↓
... (continues through all agents) ...
  ↓
Output: Final state with all analyses
```

## ✅ Verification

After setup, verify:
- [ ] Files created
- [ ] .env has API key
- [ ] Dependencies installed
- [ ] Streamlit runs
- [ ] UI loads
- [ ] Can upload PDF
- [ ] Can paste JD
- [ ] Can click Analyze
- [ ] Results display

## 📞 Troubleshooting

**ModuleNotFoundError**
```bash
pip install -r requirements.txt
```

**GROQ_API_KEY not found**
```bash
# Add to .env
GROQ_API_KEY=gsk_your_key_here
```

**PDF extraction fails**
- Ensure PDF is text-based (not image scanned)
- Try smaller PDF first

**LLM errors**
- Check API key validity
- Check quota limit

## 🎯 Next Steps

1. ✅ Setup locally - test everything
2. ✅ Test with real resume + JD
3. ✅ Deploy to Streamlit Cloud
4. ✅ Customize prompts if needed
5. ✅ Add more features

## 📖 Documentation

See **COMPLETE_SETUP_GUIDE.md** for:
- Detailed setup instructions
- Streamlit Cloud deployment
- File structure explanation
- Agent pattern details
- Troubleshooting guide

## 🎉 Ready!

```bash
streamlit run app.py
```

Enjoy your Skill Gap Analyzer! 🚀
