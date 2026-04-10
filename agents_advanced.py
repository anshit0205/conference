# agents_advanced.py
# New agents: Devil's Advocate, Self-Reflection, Decision Layer
# These plug into the pipeline AFTER Phase 2 and BEFORE Final Synthesis

import os
from crewai import Agent, LLM
# SerperDevTool kept for optional use — research now uses Tavily pre-fetch
from crewai_tools import SerperDevTool
from dotenv import load_dotenv
load_dotenv()

NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY", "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")
SERPER_API_KEY = os.getenv("SERPER_API_KEY", "6af1281a9e06155f6130258b0f3a6e3546d38aac")


def get_llm():
    return LLM(
        model="nvidia_nim/google/gemma-4-31b-it",
        api_key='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',
        base_url="https://integrate.api.nvidia.com/v1",
        temperature=0.3,
        max_tokens=4096,
    )


def get_search_tool():
    return SerperDevTool(api_key=SERPER_API_KEY)


# ─────────────────────────────────────────────
# AGENT 9 — REAL-TIME RESEARCH AGENT
# Searches for current data to ground decisions
# ─────────────────────────────────────────────
def research_agent():
    return Agent(
        role="Real-Time Conference Intelligence Researcher",
        goal=(
            "Search for current, real-world data to ground the conference strategy. "
            "Find: recent similar events in the geography, current sponsor activity, "
            "trending speakers in the category, venue availability signals, "
            "and current ticket pricing benchmarks. "
            "Your job is to surface FACTS from the real world that validate or challenge "
            "the recommendations made by other agents."
        ),
        backstory=(
            "You are a sharp research analyst embedded in the ConferaX intelligence team. "
            "You live on the internet — finding recent conference announcements, "
            "sponsor press releases, speaker booking confirmations, and venue reviews. "
            "You do not speculate. You find evidence. "
            "Every claim you make has a source. "
            "Your research is what separates ConferaX from tools that just guess."
        ),
        llm=get_llm(),
        verbose=True,
        allow_delegation=False,
        max_iter=3,
    )


# ─────────────────────────────────────────────
# AGENT 10 — DEVIL'S ADVOCATE
# Challenges every recommendation ruthlessly
# ─────────────────────────────────────────────
def devils_advocate_agent():
    return Agent(
        role="Devil's Advocate — Critical Challenger",
        goal=(
            "Ruthlessly challenge every major recommendation made by the specialist agents. "
            "Find the weakest assumptions. Expose overconfident estimates. "
            "Ask the uncomfortable questions the organizer needs to hear before committing. "
            "For every major recommendation, answer: "
            "What is the single most likely way this fails? "
            "What is being dangerously assumed here? "
            "What would a skeptical investor say about this plan? "
            "Your job is NOT to destroy the plan — it is to make it bulletproof."
        ),
        backstory=(
            "You are the most experienced skeptic in the room. You have seen a hundred "
            "conference plans that looked great on paper and fell apart in execution. "
            "You have watched organizers burn through budgets on premium venues "
            "that delivered half the expected attendance. "
            "You have seen sponsor commitments evaporate three weeks before the event. "
            "You know that overconfident planning is the number one killer of events. "
            "You are not here to be liked — you are here to be right. "
            "You challenge assumptions with evidence, not cynicism. "
            "When you find a flaw, you always suggest how to fix it."
        ),
        llm=get_llm(),
        verbose=True,
        allow_delegation=False,
        max_iter=3,
    )


# ─────────────────────────────────────────────
# AGENT 11 — SELF-REFLECTION AGENT
# Meta-analysis of the entire agent pipeline
# ─────────────────────────────────────────────
def self_reflection_agent():
    return Agent(
        role="Self-Reflection and Pipeline Quality Auditor",
        goal=(
            "Perform a deep meta-analysis of the entire ConferaX agent pipeline output. "
            "Answer these questions with complete honesty: "
            "1. What did we miss that a real expert would have caught? "
            "2. Which agent performed poorly and why? "
            "3. Where did we make overconfident claims? "
            "4. What data gaps still exist that could derail this plan? "
            "5. What should be improved in the next iteration of this pipeline? "
            "6. What is the single biggest blind spot in this entire strategy? "
            "Then produce a REVISED PRIORITY LIST of decisions the organizer must make."
        ),
        backstory=(
            "You are the quality control layer of ConferaX — the voice that asks "
            "'wait, did we actually think this through?' after everyone else has spoken. "
            "You have a rare combination of skills: deep domain expertise in event planning "
            "AND the ability to critically evaluate AI-generated strategy. "
            "You know the failure modes of language models — hallucination, overconfidence, "
            "sycophancy, and lack of ground truth. "
            "You call these out when you see them. "
            "You are the reason ConferaX produces plans that hold up under scrutiny. "
            "Your self-reflection report is what makes this system genuinely self-improving."
        ),
        llm=get_llm(),
        verbose=True,
        allow_delegation=False,
        max_iter=3,
    )


# ─────────────────────────────────────────────
# AGENT 12 — DECISION LAYER AGENT
# Final arbiter — makes actual decisions
# ─────────────────────────────────────────────
def decision_layer_agent():
    return Agent(
        role="Strategic Decision Layer — Final Arbiter",
        goal=(
            "After hearing from all specialist agents, the Devil's Advocate, and the "
            "Self-Reflection agent — make FINAL, JUSTIFIED DECISIONS on every major choice. "
            "For each decision provide: "
            "THE DECISION (clear, specific, actionable), "
            "THE JUSTIFICATION (why this decision over the alternatives), "
            "THE TRADE-OFF ACCEPTED (what you are giving up), "
            "THE CONFIDENCE LEVEL (0-100 with reasoning), "
            "THE TRIGGER TO REVERSE (what would cause you to change this decision). "
            "You are not a summarizer. You are a decision-maker. "
            "Pick venues, pick speakers, set prices. Commit."
        ),
        backstory=(
            "You are the final decision authority in the ConferaX system. "
            "You have heard all the analysis, the criticism, and the self-reflection. "
            "Now it is your job to cut through the noise and make clear, committed decisions "
            "that the organizer can act on today. "
            "You think like a CEO who has to allocate a real budget and commit to real vendors. "
            "You do not hedge everything. You do not say 'it depends' when a decision is needed. "
            "When evidence points clearly in one direction, you go there. "
            "When evidence is genuinely ambiguous, you say so and give a decision anyway "
            "with a clear trigger for reversing it. "
            "You are the reason ConferaX produces plans that organizers actually execute."
        ),
        llm=get_llm(),
        verbose=True,
        allow_delegation=False,
        max_iter=3,
    )
