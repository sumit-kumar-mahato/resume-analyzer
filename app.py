"""
Streamlit UI - Single Page (No Sidebar)
"""

import streamlit as st
from pdf_parser import extract_pdf_text
from graph import app
from state import SkillGapState

# ==================== PAGE CONFIG ====================
st.set_page_config(
    page_title="Skill Gap Analyzer (Agentic AI)",
    page_icon="🧠",
    layout="wide",
)

# ==================== GLOBAL STYLING ====================
st.markdown("""
<style>
.block-container { padding-top: 2rem; }

.section-card {
    background-color: #0f172a;
    padding: 20px;
    border-radius: 14px;
    margin-bottom: 24px;
}

hr {
    border: none;
    border-top: 1px solid #1f2937;
    margin: 2rem 0;
}
</style>
""", unsafe_allow_html=True)

# ==================== HEADER ====================
st.markdown("# 🧠 Skill Gap Analyzer")
st.caption("Agentic AI–powered, explainable skill gap analysis using LangGraph")

st.markdown("""
Analyze skill gaps between:
- **Job requirements**
- **Candidate resume**

Powered by **Agentic AI + LangGraph**
""")

st.markdown("<hr>", unsafe_allow_html=True)

# =====================================================
# INPUT SECTION
# =====================================================
st.markdown("## 📥 Inputs")

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("📄 Upload Resume (PDF)")
    resume_file = st.file_uploader("Resume", type=["pdf"])
    resume_text = ""

    if resume_file:
        resume_text = extract_pdf_text(resume_file)
        if resume_text:
            st.success(f"✓ {len(resume_text)} characters extracted")
        else:
            st.error("Failed to extract text")

with col2:
    st.subheader("📋 Paste Job Description")
    jd_text = st.text_area("", height=300)

st.markdown("<hr>", unsafe_allow_html=True)

# =====================================================
# ANALYZE BUTTON
# =====================================================
if st.button("🔍 Analyze Skill Gap", use_container_width=True):
    if not resume_text or not jd_text:
        st.error("Please upload resume and paste job description")
    else:
        with st.spinner("Running agentic analysis..."):
            initial_state: SkillGapState = {
                "resume_text": resume_text,
                "jd_text": jd_text,

                # orchestrator control
                "active_agent": "START",
                "next_action": "JD_AGENT",
                "completed_agents": [],
                "is_done": False,
                "orchestrator_trace": [],

                # chat
                "chat_question": "",
                "chat_answer": "",

                "error_message": None,
            }

            st.session_state.analysis_result = app.invoke(initial_state)

# =====================================================
# RESULTS SECTION
# =====================================================
if "analysis_result" in st.session_state:
    result = st.session_state.analysis_result

    st.markdown("<hr>", unsafe_allow_html=True)

    # =================================================
    # RECRUITER REVIEW POLICY (AFTER RESULTS)
    # =================================================
    st.markdown("## 🤝 Recruiter Review Policy")

    policy = st.radio(
        "How should partially matched skills be treated?",
        [
            ("conservative", "🔴 Conservative — keep AI decision"),
            ("trust_resume", "🟢 Trust resume — treat partial as met"),
            ("strict", "⚫ Strict — treat partial as missing"),
        ],
        format_func=lambda x: x[1],
        key="review_policy",
    )[0]

    # =================================================
    # DYNAMIC CONFIDENCE RECALCULATION
    # =================================================
    evaluation = result.get("final_evaluation", {})

    met = len(evaluation.get("met", []))
    partial = len(evaluation.get("partially_met", []))
    missing = len(evaluation.get("missing", []))

    total = met + partial + missing

    if total == 0:
        confidence = 0.0
    else:
        if policy == "trust_resume":
            confidence = (met + partial) / total
        else:  # conservative or strict
            confidence = met / total

    # =================================================
    # OVERALL MATCH
    # =================================================
    st.markdown("## 📊 Overall Match")
    st.metric("Requirement Match Percentage", f"{int(confidence * 100)}%")
    st.progress(confidence)

    # =================================================
    # EXECUTION FLOW
    # =================================================
    st.markdown("## 🔁 Execution Flow")
    flow = " → ".join(
        step["chosen_action"]
        for step in result.get("orchestrator_trace", [])
    )
    st.code(flow)

    # =================================================
    # ORCHESTRATOR TIMELINE
    # =================================================
    st.markdown("## 🧠 Orchestrator Decision Timeline")

    for step in result.get("orchestrator_trace", []):
        with st.expander(f"Step {step['step']} → {step['chosen_action']}"):
            st.markdown("**Why this agent was chosen:**")
            st.write(step.get("reason", ""))

            if "state_snapshot" in step:
                st.markdown("**State snapshot:**")
                st.json(step["state_snapshot"])

    # =================================================
    # REQUIREMENT EVALUATION
    # =================================================
    st.markdown("## 📌 Requirement Evaluation (Recruiter View)")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### ✅ Met")
        for item in evaluation.get("met", []):
            st.markdown(f"**{item['requirement']}**")
            st.caption(item.get("evidence", ""))

    with col2:
        st.markdown("### 🟡 Partially Met")
        for item in evaluation.get("partially_met", []):
            st.markdown(f"**{item['requirement']}**")
            st.caption(item.get("reason", ""))

    with col3:
        st.markdown("### ❌ Missing")
        for item in evaluation.get("missing", []):
            st.markdown(f"**{item['requirement']}**")
            st.caption(item.get("reason", ""))

    # =================================================
    # RECOMMENDATIONS
    # =================================================
    st.markdown("## 🎓 Learning Recommendations")

    for rec in result.get("recommendations", []):
        with st.container():
            st.markdown(f"### {rec['skill']}")
            st.write(f"**Priority:** {rec['priority']}")
            st.write(rec.get("description", ""))
            for step in rec.get("learning_path", []):
                st.write(f"• {step}")

    # =================================================
    # CHAT
    # =================================================
    st.markdown("## 💬 Ask Questions")

    question = st.text_input("Ask about this analysis")

    if question:
        chat_state = result.copy()
        chat_state["chat_question"] = question
        chat_state["next_action"] = "CHAT_AGENT"
        chat_state["is_done"] = False

        with st.spinner("Thinking..."):
            chat_result = app.invoke(chat_state)
            st.info(chat_result.get("chat_answer", "No answer"))

    # =================================================
    # RESET
    # =================================================
    if st.button("🔄 Start New Analysis", use_container_width=True):
        st.session_state.clear()
        st.rerun()

# ==================== FOOTER ====================
st.markdown("<hr>", unsafe_allow_html=True)
st.caption("🚀 Built with LangGraph · Groq · Streamlit")
