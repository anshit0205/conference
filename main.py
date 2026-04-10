# main.py — ConferaX v2.0
import os
from dotenv import load_dotenv
load_dotenv()

from crew import run_conferax
from report.html_generator import generate_html_report


def collect_inputs() -> dict:
    print("\n" + "="*62)
    print("  ✨ ConferaX v2.0 — Autonomous Conference Intelligence")
    print("  12 Agents | Devil's Advocate | Self-Reflection | Decision Layer")
    print("="*62)
    print("\nAnswer 14 questions to launch your conference intelligence engine.")
    print("Press Enter to use the [default] value.\n")

    def ask(question: str, default: str = "") -> str:
        prompt = f"  ➤ {question}"
        if default:
            prompt += f"\n    [{default}]"
        prompt += "\n    > "
        answer = input(prompt).strip()
        return answer if answer else default

    inputs = {
        "event_category": ask("Event Category (e.g. AI, Web3, ClimateTech, Healthcare)", "AI & Technology"),
        "geography_region": ask("Geography / Target Region (e.g. India, Delhi, Singapore)", "Delhi, India"),
        "target_audience_size": ask("Target Audience Size (e.g. 500, 1000, 5000)", "1000"),
        "event_date_range": ask("Event Date or Date Range (e.g. May 2026, Q3 2026)", "May 4, 2026"),
        "expected_duration": ask("Expected Duration (Half-day / 1 day / 2 days / 3 days)", "1 day"),
        "event_format": ask("Event Format (Summit / Conference / Expo / Workshop / Hybrid)", "Summit"),
        "budget_range": ask("Budget Range (e.g. ₹50L, ₹1Cr, $100K)", "₹1 Crore INR"),
        "expected_audience_persona": ask("Expected Audience Persona (e.g. founders, developers, investors)", "Founders, developers, investors"),
        "venue_preference_constraints": ask("Venue Preferences (e.g. indoor, premium, city-center)", "Indoor, premium, city-center"),
        "sponsor_priority": ask("Sponsor Priority (e.g. tech companies, VCs, startups)", "Tech companies and VCs"),
        "speaker_priority": ask("Speaker Priority (e.g. global keynotes, practitioners, celebrities)", "Global AI thought leaders and practitioners"),
        "ticketing_intent": ask("Ticketing Intent (Free / Paid / Tiered / Invite-only)", "Tiered pricing"),
        "organizer_objective": ask("Organizer Objective (revenue / brand building / community / leads)", "Brand building and community growth"),
        "hard_constraints": ask("Hard Constraints (language, capacity, tech, accessibility)", "English primary, wheelchair accessible, max 2000 capacity"),
    }

    print("\n" + "─"*62)
    print("  ✅ Inputs collected. Launching ConferaX engine...")
    print("─"*62 + "\n")
    return inputs


def save_outputs(results: dict, inputs: dict):
    os.makedirs("output", exist_ok=True)

    file_map = {
        "strategy_profile": "01_strategy_profile.txt",
        "research_output": "02_research_output.txt",
        "sponsor_output": "03_sponsor_output.txt",
        "speaker_output": "04_speaker_output.txt",
        "venue_output": "05_venue_output.txt",
        "pricing_output": "06_pricing_output.txt",
        "gtm_output": "07_gtm_output.txt",
        "ops_output": "08_ops_output.txt",
        "devils_advocate_output": "09_devils_advocate.txt",
        "self_reflection_output": "10_self_reflection.txt",
        "decision_output": "11_decisions.txt",
        "final_report": "12_final_report.txt",
    }

    for key, filename in file_map.items():
        content = results.get(key, "")
        with open(f"output/{filename}", "w", encoding="utf-8") as f:
            f.write(content)

    html = generate_html_report(results["final_report"], inputs)
    with open("output/conferax_report.html", "w", encoding="utf-8") as f:
        f.write(html)

    print("\n📁 All outputs saved to /output/")
    print("   ├── 01_strategy_profile.txt")
    print("   ├── 02_research_output.txt")
    print("   ├── 03_sponsor_output.txt → 08_ops_output.txt")
    print("   ├── 09_devils_advocate.txt")
    print("   ├── 10_self_reflection.txt")
    print("   ├── 11_decisions.txt")
    print("   ├── 12_final_report.txt")
    print("   └── conferax_report.html  ← Open this in browser!")


def main():
    if not os.getenv("NVIDIA_API_KEY") and "nvapi" not in open("agents.py").read():
        print("❌ ERROR: NVIDIA_API_KEY not set")
        return
    if not os.getenv("SERPER_API_KEY") and "6af1281" not in open("agents_advanced.py").read():
        print("⚠️  WARNING: SERPER_API_KEY not set — real-time research will be limited")

    inputs = collect_inputs()
    results = run_conferax(inputs)
    save_outputs(results, inputs)
    print("\n🏆 ConferaX v2.0 complete! Open output/conferax_report.html in your browser.\n")


if __name__ == "__main__":
    main()
