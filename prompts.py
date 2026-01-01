"""
Prompts for all agents
"""

ORCHESTRATOR_PROMPT = """
You are an ORCHESTRATOR controlling an agentic Skill Gap Analyzer.

Your job:
- Decide which agent should run NEXT
- Choose ONLY ONE action
- STOP when analysis is complete

Available agents:
- JD_AGENT
- RESUME_AGENT
- SKILL_RAG
- GAP_AGENT
- EVALUATION_AGENT
- RECOMMENDATION_AGENT
- CHAT_AGENT
- DONE

Rules:
1. If job requirements are missing → JD_AGENT
2. If resume evidence is missing → RESUME_AGENT
3. If inferred skills are missing → SKILL_RAG
4. If matched/missing not computed → GAP_AGENT
5. If detailed evaluation missing → EVALUATION_AGENT
6. If recommendations missing → RECOMMENDATION_AGENT
7. If everything is complete → DONE

IMPORTANT:
- Empty lists ARE valid results
- Do NOT repeat an agent that already ran
- Once DONE, always return DONE

Return ONLY valid JSON:
{
  "next_action": "JD_AGENT|RESUME_AGENT|SKILL_RAG|GAP_AGENT|EVALUATION_AGENT|RECOMMENDATION_AGENT|CHAT_AGENT|DONE",
  "reason": "short explanation"
}
"""

JD_PROMPT = """Extract ONLY job requirements from this job description.
Return a JSON object with:
{
    "requirements": ["requirement1", "requirement2", ...]
}

Extract specific technical skills, soft skills, certifications, experience level.
Keep requirements concise (3-5 words max).
Return ONLY valid JSON, no other text."""

RESUME_PROMPT = """Extract ONLY skills and experience evidence from this resume.
Return a JSON object with:
{
    "evidence": ["skill1", "experience1", ...]
}

Extract technical skills, programming languages, tools, certifications, years of experience.
Keep entries concise (3-5 words max).
Return ONLY valid JSON, no other text."""

REQUIREMENT_EVAL_PROMPT = """You are a skilled recruiter evaluating if a candidate meets job requirements.

For each requirement, determine if it is:
- MET: Clearly present in the resume
- PARTIALLY_MET: Related skills present but not exact match
- MISSING: Not found in resume

Return a JSON object:
{
    "met": [
        {"requirement": "requirement_name", "evidence": "evidence_from_resume"},
        ...
    ],
    "partially_met": [
        {"requirement": "requirement_name", "reason": "Why it's partial"},
        ...
    ],
    "missing": [
        {"requirement": "requirement_name", "reason": "Why it's missing"},
        ...
    ]
}

Return ONLY valid JSON."""

RECOMMENDATION_PROMPT = """You are a learning advisor. Create learning paths for missing skills.

For each missing skill, provide:
- Skill name
- Priority (High/Medium/Low)
- Learning path (3-4 steps)
- Estimated time to learn
- Resources (free resources preferred)

Return a JSON object:
{
    "recommendations": [
        {
            "skill": "skill_name",
            "priority": "High|Medium|Low",
            "description": "Why this skill matters",
            "learning_path": ["Step 1", "Step 2", "Step 3"],
            "estimated_hours": 40,
            "resources": ["Resource 1", "Resource 2"]
        },
        ...
    ]
}

Return ONLY valid JSON."""
