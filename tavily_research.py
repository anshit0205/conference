# tavily_research.py
# Phase 0: Pre-fetch all web research BEFORE any LLM runs
# No tool calling. Pure Python HTTP. Results trimmed and injected into agent prompts.

import os
import time
import requests
from dotenv import load_dotenv
load_dotenv()

TAVILY_API_KEY = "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"
TAVILY_URL = "https://api.tavily.com/search"


# ─────────────────────────────────────────────────────────────
# CORE TAVILY SEARCH FUNCTION
# ─────────────────────────────────────────────────────────────

def tavily_search(query: str, max_results: int = 5) -> list[dict]:
    """
    Makes a single Tavily search call.
    Returns a list of result dicts: {title, url, content, score}
    Falls back to empty list on any error — never crashes the pipeline.
    """
    if not TAVILY_API_KEY:
        print(f"  ⚠️  TAVILY_API_KEY not set — skipping search: {query[:50]}")
        return []

    try:
        response = requests.post(
            TAVILY_URL,
            json={
                "api_key": TAVILY_API_KEY,
                "query": query,
                "search_depth": "basic",       # basic = faster, advanced = deeper
                "max_results": max_results,
                "include_answer": True,         # Tavily's own summary answer
                "include_raw_content": False,   # raw HTML = too many tokens, skip
            },
            timeout=15,
        )
        response.raise_for_status()
        data = response.json()
        results = data.get("results", [])
        answer = data.get("answer", "")

        # Attach Tavily's own answer as first pseudo-result
        if answer:
            results.insert(0, {
                "title": "Tavily Answer Summary",
                "url": "",
                "content": answer,
                "score": 1.0,
            })

        return results

    except requests.exceptions.Timeout:
        print(f"  ⚠️  Tavily timeout for query: {query[:50]}")
        return []
    except Exception as e:
        print(f"  ⚠️  Tavily error: {str(e)[:80]}")
        return []


# ─────────────────────────────────────────────────────────────
# TRIMMER — Controls exactly how many tokens reach each agent
# ─────────────────────────────────────────────────────────────

def trim_results(results: list[dict], max_chars_per_result: int = 680,
                 max_results: int = 8) -> str:
    """
    Trims Tavily results to a controlled character budget.
    max_chars_per_result: how much of each result's content to keep
    max_results: how many results to include

    Rough token estimate: 1 token ≈ 4 chars
    Default budget: 4 results × 400 chars = 1600 chars ≈ 400 tokens per search
    6 searches × 400 tokens = 2400 tokens total — safe for any context window.
    """
    if not results:
        return "No results found."

    lines = []
    for i, r in enumerate(results[:max_results]):
        title = r.get("title", "No title")[:80]
        url = r.get("url", "")
        content = r.get("content", "")[:max_chars_per_result]
        lines.append(f"[{i+1}] {title}")
        if url:
            lines.append(f"    Source: {url}")
        lines.append(f"    {content}")
        lines.append("")

    return "\n".join(lines)


# ─────────────────────────────────────────────────────────────
# PHASE 0 — BATCH SEARCH
# Runs all 6 searches upfront, returns trimmed snippets per agent
# ─────────────────────────────────────────────────────────────

def run_phase0_research(inputs: dict) -> dict:
    """
    Runs 6 targeted Tavily searches before any LLM starts.
    Returns a dict of trimmed snippets keyed by agent name.

    Called from crew.py at the very start of the pipeline.
    """

    category = inputs.get("event_category", "AI")
    geography = inputs.get("geography_region", "India")
    event_format = inputs.get("event_format", "Summit")
    date = inputs.get("event_date_range", "2026")
    persona = inputs.get("expected_audience_persona", "founders developers investors")
    sponsor_priority = inputs.get("sponsor_priority", "tech companies VCs")

    print("\n  🌐 Phase 0: Running Tavily batch search (6 queries)...")
    print("  This grounds every agent in real-world data before they reason.\n")

    searches = {}

    # ── SEARCH 1: Comparable events ────────────────────────────
    print(f"  [1/6] Searching comparable {category} events in {geography}...")
    raw = tavily_search(
        f"{category} conference summit {geography} 2025 2026 attendees ticket price",
        max_results=5
    )
    searches["comparable_events"] = trim_results(raw, max_chars_per_result=650, max_results=6)
    time.sleep(1)

    # ── SEARCH 2: Active sponsors ───────────────────────────────
    print(f"  [2/6] Searching active {sponsor_priority} sponsors in {geography}...")
    raw = tavily_search(
        f"{category} event sponsor {geography} {sponsor_priority} 2025 2026 partnership",
        max_results=5
    )
    searches["sponsor_landscape"] = trim_results(raw, max_chars_per_result=650, max_results=6)
    time.sleep(1)

    # ── SEARCH 3: Speaker landscape ─────────────────────────────
    print(f"  [3/6] Searching top {category} speakers and keynotes...")
    raw = tavily_search(
        f"top {category} speakers keynote {geography} 2025 2026 conference",
        max_results=5
    )
    searches["speaker_landscape"] = trim_results(raw, max_chars_per_result=650, max_results=6)
    time.sleep(1)

    # ── SEARCH 4: Venue signals ─────────────────────────────────
    print(f"  [4/6] Searching {event_format} venues in {geography}...")
    raw = tavily_search(
        f"best conference venue {event_format} {geography} 2025 2026 capacity premium",
        max_results=5
    )
    searches["venue_signals"] = trim_results(raw, max_chars_per_result=650, max_results=6)
    time.sleep(1)

    # ── SEARCH 5: Ticket pricing benchmarks ────────────────────
    print(f"  [5/6] Searching ticket pricing benchmarks for {category} events...")
    raw = tavily_search(
        f"{category} conference ticket price India 2025 2026 registration fee",
        max_results=5
    )
    searches["pricing_benchmarks"] = trim_results(raw, max_chars_per_result=650, max_results=6)
    time.sleep(1)

    # ── SEARCH 6: Market context ────────────────────────────────
    print(f"  [6/6] Searching {category} ecosystem and market context in {geography}...")
    raw = tavily_search(
        f"{category} startup ecosystem {geography} 2025 2026 funding trends growth",
        max_results=5
    )
    searches["market_context"] = trim_results(raw, max_chars_per_result=650, max_results=6)
    time.sleep(1)

    print("\n  ✅ Phase 0 complete. Web intelligence ready for all agents.\n")

    # ── BUILD PER-AGENT SNIPPETS ────────────────────────────────
    # Each agent gets only what's relevant to their job.
    # This is the key trimming decision — not all agents need all data.

    agent_context = {

        # Orchestrator gets full market context + comparable events
        "orchestrator": _build_snippet(
            "REAL-WORLD MARKET CONTEXT (Tavily Research)",
            {
                "Comparable Events": searches["comparable_events"],
                "Market Context": searches["market_context"],
            }
        ),

        # Research agent gets everything — it's their job to analyze it all
        "research": _build_snippet(
            "REAL-WORLD RESEARCH DATA (Tavily — 6 searches)",
            {
                "Comparable Events": searches["comparable_events"],
                "Active Sponsors": searches["sponsor_landscape"],
                "Speaker Landscape": searches["speaker_landscape"],
                "Venue Signals": searches["venue_signals"],
                "Pricing Benchmarks": searches["pricing_benchmarks"],
                "Market Context": searches["market_context"],
            }
        ),

        # Sponsor agent gets sponsor landscape + market context
        "sponsor": _build_snippet(
            "REAL-WORLD SPONSOR DATA (Tavily Research)",
            {
                "Active Sponsors in Market": searches["sponsor_landscape"],
                "Market Context": searches["market_context"],
            }
        ),

        # Speaker agent gets speaker landscape + comparable events
        "speaker": _build_snippet(
            "REAL-WORLD SPEAKER DATA (Tavily Research)",
            {
                "Speaker Landscape": searches["speaker_landscape"],
                "Comparable Events (for agenda benchmarks)": searches["comparable_events"],
            }
        ),

        # Venue agent gets venue signals + comparable events
        "venue": _build_snippet(
            "REAL-WORLD VENUE DATA (Tavily Research)",
            {
                "Venue Signals": searches["venue_signals"],
                "Comparable Events (venue choices made by others)": searches["comparable_events"],
            }
        ),

        # Pricing agent gets pricing benchmarks + comparable events
        "pricing": _build_snippet(
            "REAL-WORLD PRICING DATA (Tavily Research)",
            {
                "Ticket Pricing Benchmarks": searches["pricing_benchmarks"],
                "Comparable Events (attendance + revenue signals)": searches["comparable_events"],
            }
        ),

        # GTM agent gets market context + comparable events
        "gtm": _build_snippet(
            "REAL-WORLD MARKET & AUDIENCE DATA (Tavily Research)",
            {
                "Market Context": searches["market_context"],
                "Comparable Events (how others marketed)": searches["comparable_events"],
            }
        ),

        # Ops agent gets comparable events only (for ops benchmarks)
        "ops": _build_snippet(
            "REAL-WORLD EVENT OPERATIONS DATA (Tavily Research)",
            {
                "Comparable Events (ops and logistics signals)": searches["comparable_events"],
            }
        ),

        # Devil's Advocate gets everything to find contradictions
        "devils_advocate": _build_snippet(
            "REAL-WORLD DATA FOR VALIDATION (Tavily Research)",
            {
                "Comparable Events": searches["comparable_events"],
                "Sponsor Landscape": searches["sponsor_landscape"],
                "Pricing Benchmarks": searches["pricing_benchmarks"],
                "Market Context": searches["market_context"],
            }
        ),
    }

    return agent_context


def _build_snippet(header: str, sections: dict) -> str:
    """Builds a clean, labeled snippet block for injection into prompts."""
    lines = [f"\n{'='*60}", f"{header}", f"{'='*60}"]
    for section_name, content in sections.items():
        lines.append(f"\n### {section_name}")
        lines.append(content if content else "No data found.")
    lines.append(f"{'='*60}\n")
    return "\n".join(lines)
