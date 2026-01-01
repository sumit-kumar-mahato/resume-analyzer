"""
State definition - Single source of truth for all agent communication
Designed for LLM-based orchestration with LangGraph
"""

from typing import TypedDict, List, Dict, Any, Optional


class SkillGapState(TypedDict, total=False):
    # =========================================================
    # INPUT DATA
    # =========================================================
    resume_text: str
    jd_text: str

    # =========================================================
    # JD AGENT OUTPUT
    # =========================================================
    jd_requirements: List[str]

    # =========================================================
    # RESUME AGENT OUTPUT
    # =========================================================
    resume_evidence: List[str]

    # =========================================================
    # SKILL RAG OUTPUT
    # =========================================================
    inferred_skills: List[str]

    # =========================================================
    # GAP AGENT OUTPUT
    # =========================================================
    matched: List[str]
    missing: List[str]
    confidence: float

    # =========================================================
    # EVALUATION AGENT OUTPUT
    # =========================================================
    final_evaluation: Dict[str, Any]

    # =========================================================
    # RECOMMENDATION AGENT OUTPUT
    # =========================================================
    recommendations: List[Dict[str, Any]]

    # =========================================================
    # CHAT AGENT
    # =========================================================
    chat_question: str
    chat_answer: str

    # =========================================================
    # 🤝 RECRUITER REVIEW POLICY (NEW)
    # =========================================================
    # conservative | trust_resume | strict
    review_policy: str

    # =========================================================
    # 🧠 ORCHESTRATOR CONTROL STATE
    # =========================================================

    # Which agent is currently running
    active_agent: str

    # Next agent chosen by orchestrator
    next_action: str

    # Explicit termination flag (authoritative)
    is_done: bool

    # Track agents that already executed (prevents repeats)
    completed_agents: List[str]

    # Optional clarification flag (future HITL)
    need_clarification: bool

    # Execution trace for UI / debugging
    orchestrator_trace: List[Dict[str, Any]]

    # Error propagation (non-fatal)
    error_message: Optional[str]
