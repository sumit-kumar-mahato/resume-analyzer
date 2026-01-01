# 🚀 SKILL GAP ANALYZER - REFACTORED (Your Friend's Style)

## 📦 What You Get (6 Files Only!)

```
skill-gap-analyzer/
├── state.py           # Unified state (like your friend's AgentState)
├── prompts.py         # All LLM prompts
├── pdf_parser.py      # PDF extraction utility
├── agents.py          # ALL AGENTS (state -> state pattern)
├── graph.py           # LangGraph orchestration
├── app.py             # Streamlit UI for deployment
├── requirements.txt   # Dependencies
└── .env               # API keys
```

## ✨ Key Changes from Previous Version

### **Before (Complex)**
- 13 files
- Separate agent functions + node wrappers
- Folder structure (config/, core/, nodes/, etc.)
- Complex imports

### **After (Your Friend's Style) ✅**
- **6 files only**
- **Every agent: `def agent_name(state) -> state`**
- **Flat file structure (no folders)**
- **Direct agent → node mapping**

---

## ⚡ 5-Minute Setup

### **Step 1: Create Project**
```bash
mkdir skill-gap-analyzer && cd skill-gap-analyzer
```

### **Step 2: Create Files**
Copy these files into the directory:
- `state.py`
- `prompts.py`
- `pdf_parser.py`
- `agents.py`
- `graph.py`
- `app.py`
- `requirements.txt`

### **Step 3: Setup Environment**
```bash
# Create .env file
cat > .env << EOF
GROQ_API_KEY=gsk_your_actual_key_here
GROQ_MODEL=mixtral-8x7b-32768
EOF
```

### **Step 4: Install Dependencies**
```bash
pip install -r requirements.txt
```

### **Step 5: Run Locally**
```bash
streamlit run app.py
```

Open `http://localhost:8501` ✅

---

## 🚀 Deploy to Streamlit Cloud

### **Step 1: Create GitHub Repo**
```bash
git init
git add .
git commit -m "Initial commit"
git push origin main
```

### **Step 2: Go to Streamlit Cloud**
1. Visit https://share.streamlit.io
2. Click "Create app"
3. Select your GitHub repo + branch + app file: `app.py`

### **Step 3: Add Secrets**
In Streamlit Cloud dashboard:
- Settings → Secrets
- Add: `GROQ_API_KEY = gsk_your_key_here`

### **Step 4: Deploy**
Click "Deploy" - Done! 🎉

---

## 📋 File Structure & Purpose

| File | Purpose | Lines |
|------|---------|-------|
| **state.py** | TypedDict state (like AgentState) | 40 |
| **prompts.py** | All LLM prompts | 80 |
| **pdf_parser.py** | Extract text from PDF | 15 |
| **agents.py** | 8 agents (state → state) | 350 |
| **graph.py** | LangGraph + orchestration | 50 |
| **app.py** | Streamlit web interface | 280 |
| **requirements.txt** | Dependencies | 11 |

**Total: ~826 lines** (down from 1,130+ in complex version)

---

## 🎯 Agent Pattern (Like Your Friend)

Each agent follows this exact pattern:

```python
def agent_name(state: SkillGapState) -> SkillGapState:
    """Do something with state"""
    state["active_agent"] = "AGENT_NAME"
    
    # ... logic ...
    
    state["some_output"] = result
    return state
```

### Agents Included:
1. **jd_agent** - Extract job requirements
2. **resume_agent** - Extract resume skills
3. **skill_rag_agent** - Infer parent skills
4. **gap_agent** - Semantic matching
5. **evaluation_agent** - LLM-based evaluation
6. **recommendation_agent** - Learning paths
7. **chat_agent** - Answer questions
8. **orchestrator_agent** - Route between agents

---

## 🔧 How to Use

### **Local Testing**
```bash
streamlit run app.py
```

### **Upload Resume + JD**
1. Upload PDF resume
2. Paste job description
3. Click "Analyze"
4. View results

### **Manual Input**
1. Type resume text
2. Type job description
3. Click "Analyze"
4. View results

### **Ask Questions**
After analysis, ask questions about the results in the chat box.

---

## 📊 Features

✅ **Resume PDF extraction**
✅ **Job requirement parsing**
✅ **Semantic skill matching**
✅ **Gap identification**
✅ **LLM-based evaluation**
✅ **Learning recommendations**
✅ **Interactive Q&A**
✅ **Execution tracing**
✅ **Error handling**
✅ **Streamlit deployment ready**

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `GROQ_API_KEY not found` | Add key to `.env` file |
| `PDF extraction fails` | Ensure file is valid PDF |
| `LLM errors` | Check API key & quota |
| Port 8501 in use | Run `streamlit run app.py --server.port 8502` |

---

## 🎓 Understanding the Flow

```
1. USER UPLOADS: Resume (PDF) + Job Description (text)
   ↓
2. ORCHESTRATOR decides: "Start with JD_AGENT"
   ↓
3. JD_AGENT: Extracts job requirements → state["jd_requirements"]
   ↓
4. ORCHESTRATOR: "Next is RESUME_AGENT"
   ↓
5. RESUME_AGENT: Extracts resume skills → state["resume_evidence"]
   ↓
6. SKILL_RAG_AGENT: Infers parent skills → state["inferred_skills"]
   ↓
7. GAP_AGENT: Matches skills → state["matched"], state["missing"]
   ↓
8. EVALUATION_AGENT: LLM evaluation → state["final_evaluation"]
   ↓
9. RECOMMENDATION_AGENT: Learning paths → state["recommendations"]
   ↓
10. DONE: Display results to user
    ↓
11. USER ASKS QUESTION: Uses CHAT_AGENT for Q&A
```

---

## 💡 Key Differences from Your Friend's Code

Your friend's code:
- Twitter API agent
- News API agent
- Sentiment analysis with TextBlob
- Matplotlib visualization
- 5 agents

Your refactored code:
- Resume PDF extraction
- Job description parsing
- Skill matching with embeddings
- LLM evaluation
- Learning recommendations
- 8 agents
- Streamlit UI included

**Pattern is 100% same: `def agent(state) -> state`**

---

## 📝 Environment Variables

**.env file:**
```toml
GROQ_API_KEY=gsk_your_key
GROQ_MODEL=mixtral-8x7b-32768
```

**Models available:**
- `mixtral-8x7b-32768` (default, fast)
- `llama2-70b-4096` (accurate)
- `gemma-7b-it` (small, fast)

---

## ✅ Verification Checklist

After setup:
- [ ] All 6 files created
- [ ] `.env` file has API key
- [ ] `pip install -r requirements.txt` succeeded
- [ ] `streamlit run app.py` starts server
- [ ] UI loads at `localhost:8501`
- [ ] Can upload PDF resume
- [ ] Can paste job description
- [ ] Can click "Analyze" button
- [ ] Results display correctly
- [ ] Can ask questions in chat

---

## 🎉 You're Ready!

```bash
streamlit run app.py
```

Open browser → `http://localhost:8501`

That's it! 🚀

---

## 📞 Need Help?

**Issue: Agents not running**
→ Check `state.py` - ensure all fields are defined

**Issue: LLM errors**
→ Check `.env` - GROQ_API_KEY must be valid

**Issue: PDF extraction fails**
→ Ensure PDF is text-based (not scanned image)

**Issue: Streamlit errors**
→ Delete `.streamlit/cache` folder and restart

---

## 🎯 Next Steps

1. **Run locally first** - Test everything works
2. **Test with real data** - Upload your resume, paste real JDs
3. **Deploy to Streamlit Cloud** - Share with others
4. **Customize prompts** - Edit `prompts.py` to match your needs
5. **Add features** - Modify agents in `agents.py`

You're all set! Happy analyzing! 🧠
