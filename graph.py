from langgraph.graph import StateGraph, END
from state import SkillGapState
from agents import (
    orchestrator_agent,
    jd_agent,
    resume_agent,
    skill_rag_agent,
    gap_agent,
    evaluation_agent,
    recommendation_agent,
    chat_agent,
)


def build_skill_gap_graph():
    """
    LangGraph workflow with LLM-based orchestrator.
    Guaranteed termination via `is_done` + DONE edge.
    """

    graph = StateGraph(SkillGapState)

    # ==================== NODES ====================
    graph.add_node("ORCHESTRATOR", orchestrator_agent)
    graph.add_node("JD_AGENT", jd_agent)
    graph.add_node("RESUME_AGENT", resume_agent)
    graph.add_node("SKILL_RAG", skill_rag_agent)
    graph.add_node("GAP_AGENT", gap_agent)
    graph.add_node("EVALUATION_AGENT", evaluation_agent)
    graph.add_node("RECOMMENDATION_AGENT", recommendation_agent)
    graph.add_node("CHAT_AGENT", chat_agent)

    # ==================== ENTRY POINT ====================
    graph.set_entry_point("ORCHESTRATOR")

    # ==================== CONDITIONAL ROUTING ====================
    def route_from_orchestrator(state: SkillGapState) -> str:
        """
        Single authoritative routing function.
        `is_done` has highest priority.
        """
        if state.get("is_done"):
            return "DONE"
        return state.get("next_action", "DONE")

    graph.add_conditional_edges(
        "ORCHESTRATOR",
        route_from_orchestrator,
        {
            "JD_AGENT": "JD_AGENT",
            "RESUME_AGENT": "RESUME_AGENT",
            "SKILL_RAG": "SKILL_RAG",
            "GAP_AGENT": "GAP_AGENT",
            "EVALUATION_AGENT": "EVALUATION_AGENT",
            "RECOMMENDATION_AGENT": "RECOMMENDATION_AGENT",
            "CHAT_AGENT": "CHAT_AGENT",
            "DONE": END,
        },
    )

    # ==================== AGENT → ORCHESTRATOR ====================
    # Every agent returns control to the orchestrator
    for agent in (
        "JD_AGENT",
        "RESUME_AGENT",
        "SKILL_RAG",
        "GAP_AGENT",
        "EVALUATION_AGENT",
        "RECOMMENDATION_AGENT",
        "CHAT_AGENT",
    ):
        graph.add_edge(agent, "ORCHESTRATOR")

    # ==================== COMPILE ====================
    return graph.compile()


# Compiled graph (used by Streamlit)
app = build_skill_gap_graph()
