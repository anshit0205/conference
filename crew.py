# crew.py — ConferaX v3.0 Full Pipeline
# 10 Phases | 12 Agents | Tavily Pre-Fetch | Devil's Advocate | Self-Reflection | Decision Layer

from dotenv import load_dotenv
load_dotenv()

import time
from crewai import Crew, Process

from agents import (
    orchestrator_agent, sponsor_agent, speaker_agent,
    venue_agent, pricing_agent, gtm_agent, ops_agent, synthesizer_agent
)
from agents_advanced import (
    research_agent, devils_advocate_agent,
    self_reflection_agent, decision_layer_agent
)
from tasks import (
    task_orchestrator, task_sponsor, task_speaker, task_venue,
    task_pricing, task_gtm, task_ops, task_synthesize
)
from tasks_advanced import (
    task_research, task_devils_advocate,
    task_self_reflection, task_decision_layer
)
from tavily_research import run_phase0_research
from thinking_indicators import (
    ThinkingIndicator, print_phase_header, print_agent_start,
    print_agent_result, print_conferax_banner, print_completion_summary
)


def run_agent_with_indicator(crew_obj: Crew, agent_name: str,
                              phase: str, color: str = "cyan") -> str:
    """Runs a crew with a live thinking indicator."""
    indicator = ThinkingIndicator(agent_name, phase, color)
    indicator.start()
    try:
        result = crew_obj.kickoff()
        indicator.stop(success=True)
        return str(result)
    except Exception as e:
        indicator.stop(success=False)
        print(f"\n  ⚠️  {agent_name} error: {str(e)[:120]}")
        return f"[Agent output unavailable: {str(e)[:200]}]"


def run_conferax(inputs: dict) -> dict:
    """
    ConferaX v3.0 — Full 10-Phase Pipeline

    Phase 0: Tavily Batch Search    → 6 web searches, trimmed snippets per agent
    Phase 1: Orchestrator           → Conference Strategy Profile (+ web context)
    Phase 2: Research Agent         → Analyzes pre-fetched data (no tool calling)
    Phase 3: Specialist Agents      → Sponsor, Speaker, Venue, GTM (+ web context each)
    Phase 4: Pricing & Footfall     → Data-driven pricing (+ web context)
    Phase 5: Operations & Risk      → Execution plan (+ web context)
    Phase 6: Devil's Advocate       → Challenges everything (+ web context)
    Phase 7: Self-Reflection        → Pipeline meta-analysis
    Phase 8: Decision Layer         → Final committed decisions
    Phase 9: Final Synthesis        → The report
    """

    print_conferax_banner()
    pipeline_start = time.time()
    phases_done = 0

    # ═══════════════════════════════════════════════════════
    # PHASE 0 — TAVILY BATCH SEARCH
    # Pure Python HTTP — no LLM involved
    # ═══════════════════════════════════════════════════════
    print_phase_header(1, "Phase 0: Tavily Batch Web Search",
                       "6 targeted searches → trimmed snippets injected into every agent")

    web_context = run_phase0_research(inputs)

    # web_context is a dict keyed by agent name:
    # web_context["orchestrator"], web_context["sponsor"], etc.
    # Each value is a trimmed string ready for prompt injection.

    phases_done += 1

    # ═══════════════════════════════════════════════════════
    # PHASE 1 — ORCHESTRATOR
    # ═══════════════════════════════════════════════════════
    print_phase_header(1, "Central Orchestrator",
                       "Building foundational strategy profile (web-grounded)")
    print_agent_start("Central Orchestrator Agent",
                      "Interpret inputs + real-world market data → strategy profile")

    orch = orchestrator_agent()
    orch_task = task_orchestrator(
        orch, inputs,
        web_context=web_context.get("orchestrator", "")
    )
    p1 = Crew(agents=[orch], tasks=[orch_task], process=Process.sequential, verbose=False)
    strategy_profile = run_agent_with_indicator(p1, "Central Orchestrator", "PHASE 1", "blue")
    print_agent_result("Central Orchestrator", strategy_profile)
    phases_done += 1
    time.sleep(8)

    # ═══════════════════════════════════════════════════════
    # PHASE 2 — RESEARCH AGENT
    # Analyzes pre-fetched Tavily data — no tool calling
    # ═══════════════════════════════════════════════════════
    print_phase_header(2, "Research Intelligence Analysis",
                       "Analyzing 6 pre-fetched Tavily searches → intelligence report")
    print_agent_start("Research Intelligence Agent",
                      "Extract key facts from web data, validate vs strategy profile")

    res = research_agent()
    res_task = task_research(
        res, inputs, strategy_profile,
        web_context=web_context.get("research", "")
    )
    p2 = Crew(agents=[res], tasks=[res_task], process=Process.sequential, verbose=False)
    research_output = run_agent_with_indicator(p2, "Research Intelligence Agent", "PHASE 2", "cyan")
    print_agent_result("Research Intelligence Agent", research_output)
    phases_done += 1
    time.sleep(10)

    # ═══════════════════════════════════════════════════════
    # PHASE 3 — SPECIALIST AGENTS
    # Each gets their own targeted web snippet
    # ═══════════════════════════════════════════════════════
    print_phase_header(3, "Specialist Intelligence Agents",
                       "Sponsor → Speaker → Venue → GTM (each web-grounded)")

    # Sponsor
    print_agent_start("Sponsor Intelligence Agent",
                      "Find + rank sponsors using real sponsor landscape data")
    sp = sponsor_agent()
    sp_task = task_sponsor(
        sp, inputs, strategy_profile,
        web_context=web_context.get("sponsor", "")
    )
    p3a = Crew(agents=[sp], tasks=[sp_task], process=Process.sequential, verbose=False)
    sponsor_output = run_agent_with_indicator(p3a, "Sponsor Intelligence Agent", "PHASE 3a", "yellow")
    print_agent_result("Sponsor Intelligence Agent", sponsor_output)
    time.sleep(10)

    # Speaker
    print_agent_start("Speaker & Agenda Agent",
                      "Design agenda + map speakers using real speaker landscape data")
    spk = speaker_agent()
    spk_task = task_speaker(
        spk, inputs, strategy_profile,
        web_context=web_context.get("speaker", "")
    )
    p3b = Crew(agents=[spk], tasks=[spk_task], process=Process.sequential, verbose=False)
    speaker_output = run_agent_with_indicator(p3b, "Speaker & Agenda Agent", "PHASE 3b", "magenta")
    print_agent_result("Speaker & Agenda Agent", speaker_output)
    time.sleep(10)

    # Venue
    print_agent_start("Venue Intelligence Agent",
                      "Recommend 5 venues using real venue signals from the web")
    v = venue_agent()
    v_task = task_venue(
        v, inputs, strategy_profile,
        web_context=web_context.get("venue", "")
    )
    p3c = Crew(agents=[v], tasks=[v_task], process=Process.sequential, verbose=False)
    venue_output = run_agent_with_indicator(p3c, "Venue Intelligence Agent", "PHASE 3c", "blue")
    print_agent_result("Venue Intelligence Agent", venue_output)
    time.sleep(10)

    # GTM
    print_agent_start("GTM & Audience Discovery Agent",
                      "Find specific communities using real market context data")
    g = gtm_agent()
    g_task = task_gtm(
        g, inputs, strategy_profile,
        web_context=web_context.get("gtm", "")
    )
    p3d = Crew(agents=[g], tasks=[g_task], process=Process.sequential, verbose=False)
    gtm_output = run_agent_with_indicator(p3d, "GTM & Audience Discovery Agent", "PHASE 3d", "cyan")
    print_agent_result("GTM & Audience Discovery Agent", gtm_output)
    phases_done += 1
    time.sleep(10)

    # ═══════════════════════════════════════════════════════
    # PHASE 4 — PRICING & FOOTFALL
    # ═══════════════════════════════════════════════════════
    print_phase_header(4, "Pricing & Footfall Analysis",
                       "Data-driven pricing model (benchmarked against real event data)")
    print_agent_start("Pricing & Footfall Agent",
                      "Model tiers, attendance, revenue using real pricing benchmarks")

    p = pricing_agent()
    p_task = task_pricing(
        p, inputs, strategy_profile,
        speaker_output, sponsor_output, venue_output,
        web_context=web_context.get("pricing", "")
    )
    p4 = Crew(agents=[p], tasks=[p_task], process=Process.sequential, verbose=False)
    pricing_output = run_agent_with_indicator(p4, "Pricing & Footfall Agent", "PHASE 4", "yellow")
    print_agent_result("Pricing & Footfall Agent", pricing_output)
    phases_done += 1
    time.sleep(10)

    # ═══════════════════════════════════════════════════════
    # PHASE 5 — OPERATIONS & RISK
    # ═══════════════════════════════════════════════════════
    print_phase_header(5, "Operations & Risk Planning",
                       "16-week timeline, 6 workstreams, 8+ risk register")
    print_agent_start("Event Ops & Risk Agent",
                      "Build execution plan with ops benchmarks from comparable events")

    o = ops_agent()
    o_task = task_ops(
        o, inputs, strategy_profile,
        venue_output, speaker_output, sponsor_output,
        web_context=web_context.get("ops", "")
    )
    p5 = Crew(agents=[o], tasks=[o_task], process=Process.sequential, verbose=False)
    ops_output = run_agent_with_indicator(p5, "Event Ops & Risk Agent", "PHASE 5", "magenta")
    print_agent_result("Event Ops & Risk Agent", ops_output)
    phases_done += 1
    time.sleep(10)

    # ═══════════════════════════════════════════════════════
    # PHASE 6 — DEVIL'S ADVOCATE
    # ═══════════════════════════════════════════════════════
    print_phase_header(6, "Devil's Advocate — Critical Challenge",
                       "Challenging every recommendation against real-world data")
    print_agent_start("Devil's Advocate Agent",
                      "Find failure modes, expose overconfidence, demand specific fixes")

    da = devils_advocate_agent()
    da_task = task_devils_advocate(
        da, inputs,
        strategy_profile=strategy_profile,
        sponsor_output=sponsor_output,
        speaker_output=speaker_output,
        venue_output=venue_output,
        pricing_output=pricing_output,
        gtm_output=gtm_output,
        ops_output=ops_output,
        research_output=research_output,
        web_context=web_context.get("devils_advocate", ""),
    )
    p6 = Crew(agents=[da], tasks=[da_task], process=Process.sequential, verbose=False)
    devils_advocate_output = run_agent_with_indicator(p6, "Devil's Advocate", "PHASE 6", "red")
    print_agent_result("Devil's Advocate", devils_advocate_output)
    phases_done += 1
    time.sleep(10)

    # ═══════════════════════════════════════════════════════
    # PHASE 7 — SELF-REFLECTION
    # ═══════════════════════════════════════════════════════
    print_phase_header(7, "Self-Reflection — Pipeline Meta-Analysis",
                       "What did we miss? Who performed poorly? What to improve?")
    print_agent_start("Self-Reflection Agent",
                      "Audit all 9 agent outputs, rate performance, find blind spots")

    all_outputs = {
        "strategy_profile": strategy_profile,
        "research_output": research_output,
        "sponsor_output": sponsor_output,
        "speaker_output": speaker_output,
        "venue_output": venue_output,
        "pricing_output": pricing_output,
        "gtm_output": gtm_output,
        "ops_output": ops_output,
    }

    sr = self_reflection_agent()
    sr_task = task_self_reflection(sr, inputs, all_outputs, devils_advocate_output)
    p7 = Crew(agents=[sr], tasks=[sr_task], process=Process.sequential, verbose=False)
    self_reflection_output = run_agent_with_indicator(p7, "Self-Reflection Agent", "PHASE 7", "cyan")
    print_agent_result("Self-Reflection Agent", self_reflection_output)
    phases_done += 1
    time.sleep(10)

    # ═══════════════════════════════════════════════════════
    # PHASE 8 — DECISION LAYER
    # ═══════════════════════════════════════════════════════
    print_phase_header(8, "Decision Layer — Final Committed Decisions",
                       "10 decisions with justification, confidence, reversal triggers")
    print_agent_start("Decision Layer Agent",
                      "Process all intelligence → make final committed decisions")

    all_outputs["devils_advocate_output"] = devils_advocate_output
    all_outputs["self_reflection_output"] = self_reflection_output

    dl = decision_layer_agent()
    dl_task = task_decision_layer(
        dl, inputs, all_outputs,
        devils_advocate_output, self_reflection_output
    )
    p8 = Crew(agents=[dl], tasks=[dl_task], process=Process.sequential, verbose=False)
    decision_output = run_agent_with_indicator(p8, "Decision Layer Agent", "PHASE 8", "green")
    print_agent_result("Decision Layer Agent", decision_output)
    phases_done += 1
    time.sleep(10)

    # ═══════════════════════════════════════════════════════
    # PHASE 9 — FINAL SYNTHESIS
    # ═══════════════════════════════════════════════════════
    print_phase_header(8, "Final Report Synthesis",
                       "Weaving all 12 agent outputs into one decision-ready report")
    print_agent_start("Chief Strategy Officer (Synthesizer)",
                      "Reconcile all outputs + decisions → produce the final ConferaX report")

    enhanced_ops = (
        f"{ops_output}\n\n"
        f"=== DEVIL'S ADVOCATE CHALLENGES ===\n{devils_advocate_output}\n\n"
        f"=== SELF-REFLECTION AUDIT ===\n{self_reflection_output}\n\n"
        f"=== FINAL DECISIONS ===\n{decision_output}"
    )

    synth = synthesizer_agent()
    synth_task = task_synthesize(
        synth, inputs,
        strategy_profile=strategy_profile,
        sponsor_output=sponsor_output,
        speaker_output=speaker_output,
        venue_output=venue_output,
        pricing_output=pricing_output,
        gtm_output=gtm_output,
        ops_output=enhanced_ops,
    )
    p9 = Crew(agents=[synth], tasks=[synth_task], process=Process.sequential, verbose=False)
    final_report = run_agent_with_indicator(p9, "Chief Strategy Officer", "FINAL", "green")
    print_agent_result("Chief Strategy Officer", final_report)

    total_time = time.time() - pipeline_start
    print_completion_summary(phases_done, total_time, "output/conferax_report.html")

    return {
        "strategy_profile": strategy_profile,
        "research_output": research_output,
        "sponsor_output": sponsor_output,
        "speaker_output": speaker_output,
        "venue_output": venue_output,
        "pricing_output": pricing_output,
        "gtm_output": gtm_output,
        "ops_output": ops_output,
        "devils_advocate_output": devils_advocate_output,
        "self_reflection_output": self_reflection_output,
        "decision_output": decision_output,
        "final_report": final_report,
    }
