"""
All agents in one file
Each agent: def agent_name(state: SkillGapState) -> SkillGapState
"""

import json
import os
from typing import List, Dict, Any

from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from langchain_groq import ChatGroq
from langchain_core.output_parsers import JsonOutputParser

from state import SkillGapState
from prompts import (
    JD_PROMPT,
    RESUME_PROMPT,
    REQUIREMENT_EVAL_PROMPT,
    RECOMMENDATION_PROMPT,
    ORCHESTRATOR_PROMPT,
)

# =========================================================
# ENV LOADING
# =========================================================
def load_env_file():
    env_path = os.path.join(os.path.dirname(__file__), ".env")
    if not os.path.exists(env_path):
        return
    with open(env_path, "r", encoding="utf-8-sig") as f:
        for line in f:
            if "=" in line and not line.strip().startswith("#"):
                k, v = line.strip().split("=", 1)
                os.environ[k.strip()] = v.strip()


load_env_file()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY not found")

# =========================================================
# SHARED RESOURCES
# =========================================================
groq_client = ChatGroq(
    api_key=GROQ_API_KEY,
    model_name=GROQ_MODEL,
    temperature=0.0,
    max_tokens=1024,
)

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# =========================================================
# OUTPUT SCHEMAS
# =========================================================
class JDOutput(BaseModel):
    requirements: List[str]


class ResumeOutput(BaseModel):
    evidence: List[str]


class EvaluationOutput(BaseModel):
    met: List[Dict[str, str]]
    partially_met: List[Dict[str, str]]
    missing: List[Dict[str, str]]


class RecommendationOutput(BaseModel):
    recommendations: List[Dict[str, Any]]


class OrchestratorDecision(BaseModel):
    next_action: str
    reason: str


# =========================================================
# HELPERS
# =========================================================
def mark_completed(state: SkillGapState, agent: str):
    state.setdefault("completed_agents", [])
    if agent not in state["completed_agents"]:
        state["completed_agents"].append(agent)


# =========================================================
# JD AGENT
# =========================================================
def jd_agent(state: SkillGapState) -> SkillGapState:
    state["active_agent"] = "JD_AGENT"

    if not state.get("jd_text"):
        state["jd_requirements"] = []
    else:
        parser = JsonOutputParser(pydantic_object=JDOutput)
        prompt = JD_PROMPT + "\n\nJOB DESCRIPTION:\n" + state["jd_text"]
        result = (groq_client | parser).invoke(prompt)
        state["jd_requirements"] = result["requirements"]

    mark_completed(state, "JD_AGENT")
    return state


# =========================================================
# RESUME AGENT
# =========================================================
def resume_agent(state: SkillGapState) -> SkillGapState:
    state["active_agent"] = "RESUME_AGENT"

    if not state.get("resume_text"):
        state["resume_evidence"] = []
    else:
        parser = JsonOutputParser(pydantic_object=ResumeOutput)
        prompt = RESUME_PROMPT + "\n\nRESUME:\n" + state["resume_text"]
        result = (groq_client | parser).invoke(prompt)
        state["resume_evidence"] = result["evidence"]

    mark_completed(state, "RESUME_AGENT")
    return state


# =========================================================
# SKILL RAG AGENT
# =========================================================
def skill_rag_agent(state: SkillGapState) -> SkillGapState:
    state["active_agent"] = "SKILL_RAG"

    evidence = state.get("resume_evidence", [])
    state["inferred_skills"] = list(dict.fromkeys(evidence))[:10]

    mark_completed(state, "SKILL_RAG")
    return state


# =========================================================
# GAP AGENT
# =========================================================
def gap_agent(state: SkillGapState) -> SkillGapState:
    state["active_agent"] = "GAP_AGENT"

    jd = state.get("jd_requirements", [])
    skills = state.get("resume_evidence", []) + state.get("inferred_skills", [])

    if not jd:
        state["matched"], state["missing"], state["confidence"] = [], [], 0.0
    elif not skills:
        state["matched"], state["missing"], state["confidence"] = [], jd, 0.0
    else:
        jd_emb = embedding_model.encode(jd, convert_to_numpy=True)
        sk_emb = embedding_model.encode(skills, convert_to_numpy=True)

        matched, missing = [], []
        for i, req in enumerate(jd):
            sim = cosine_similarity(jd_emb[i].reshape(1, -1), sk_emb)[0].max()
            (matched if sim >= 0.65 else missing).append(req)

        state["matched"] = matched
        state["missing"] = missing
        state["confidence"] = round(len(matched) / len(jd), 2)

    mark_completed(state, "GAP_AGENT")
    return state


# =========================================================
# EVALUATION AGENT (WITH RECRUITER POLICY)
# =========================================================
def evaluation_agent(state: SkillGapState) -> SkillGapState:
    state["active_agent"] = "EVALUATION_AGENT"

    parser = JsonOutputParser(pydantic_object=EvaluationOutput)
    prompt = (
        REQUIREMENT_EVAL_PROMPT
        + "\n\nJOB REQUIREMENTS:\n"
        + "\n".join(state.get("jd_requirements", []))
        + "\n\nRESUME:\n"
        + state.get("resume_text", "")
    )

    result = (groq_client | parser).invoke(prompt)

    met = result["met"]
    partially_met = result["partially_met"]
    missing = result["missing"]

    # ================= RECRUITER REVIEW POLICY =================
    policy = state.get("review_policy", "conservative")

    if policy == "trust_resume":
        met.extend(partially_met)
        partially_met = []

    elif policy == "strict":
        missing.extend(partially_met)
        partially_met = []

    state["final_evaluation"] = {
        "met": met,
        "partially_met": partially_met,
        "missing": missing,
    }

    mark_completed(state, "EVALUATION_AGENT")
    return state


# =========================================================
# RECOMMENDATION AGENT
# =========================================================
def recommendation_agent(state: SkillGapState) -> SkillGapState:
    state["active_agent"] = "RECOMMENDATION_AGENT"

    missing = state.get("final_evaluation", {}).get("missing", [])
    if not missing:
        state["recommendations"] = []
    else:
        parser = JsonOutputParser(pydantic_object=RecommendationOutput)
        prompt = RECOMMENDATION_PROMPT + "\n\nMISSING SKILLS:\n" + json.dumps(missing)
        result = (groq_client | parser).invoke(prompt)
        state["recommendations"] = result["recommendations"]

    mark_completed(state, "RECOMMENDATION_AGENT")
    return state


# =========================================================
# CHAT AGENT
# =========================================================
def chat_agent(state: SkillGapState) -> SkillGapState:
    state["active_agent"] = "CHAT_AGENT"

    if not state.get("chat_question"):
        state["chat_answer"] = ""
    else:
        response = groq_client.invoke(state["chat_question"])
        state["chat_answer"] = response.content.strip()

    mark_completed(state, "CHAT_AGENT")
    return state


# =========================================================
# 🧠 ORCHESTRATOR AGENT
# =========================================================
def orchestrator_agent(state: SkillGapState) -> SkillGapState:
    state["active_agent"] = "ORCHESTRATOR"

    if state.get("is_done"):
        state["next_action"] = "DONE"
        return state

    state.setdefault("completed_agents", [])

    state_summary = {
        "completed_agents": state["completed_agents"],
        "has_jd_requirements": bool(state.get("jd_requirements")),
        "has_resume_evidence": bool(state.get("resume_evidence")),
        "has_skill_rag": bool(state.get("inferred_skills")),
        "has_gap_analysis": bool(state.get("matched")),
        "has_evaluation": bool(state.get("final_evaluation")),
        "has_recommendations": bool(state.get("recommendations")),
        "chat_requested": bool(state.get("chat_question")),
    }

    prompt = (
        ORCHESTRATOR_PROMPT
        + "\n\nCURRENT STATE:\n"
        + json.dumps(state_summary, indent=2)
    )

    parser = JsonOutputParser(pydantic_object=OrchestratorDecision)
    decision = (groq_client | parser).invoke(prompt)

    next_action = decision["next_action"]
    reason = decision["reason"]

    if next_action == "DONE" or next_action in state["completed_agents"]:
        state["next_action"] = "DONE"
        state["is_done"] = True
    else:
        state["next_action"] = next_action

    trace = state.get("orchestrator_trace", [])
    trace.append({
        "step": len(trace) + 1,
        "chosen_action": state["next_action"],
        "reason": reason,
        "state_snapshot": {
            "has_jd_requirements": bool(state.get("jd_requirements")),
            "has_resume_evidence": bool(state.get("resume_evidence")),
            "has_skill_rag": bool(state.get("inferred_skills")),
            "has_gap_analysis": bool(state.get("matched")),
            "has_evaluation": bool(state.get("final_evaluation")),
            "confidence": state.get("confidence", 0.0),
        },
    })
    state["orchestrator_trace"] = trace

    return state
