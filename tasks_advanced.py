# tasks_advanced.py
# Tasks for the 4 new advanced agents:
# Real-Time Researcher, Devil's Advocate, Self-Reflection, Decision Layer

from crewai import Task


# ─────────────────────────────────────────────
# TASK 9 — REAL-TIME RESEARCH
# ─────────────────────────────────────────────
def task_research(agent, inputs: dict, strategy_profile: str, web_context: str = "") -> Task:
    return Task(
        description=f"""
You are the REAL-TIME RESEARCH AGENT for ConferaX.

Your mission: Analyze pre-fetched real-world web data and extract actionable intelligence that grounds the strategy.
You use real search results — not training data — to validate or challenge agent recommendations.

PRE-FETCHED REAL-WORLD DATA (already retrieved — no searching needed):
{web_context}

YOUR JOB IS TO ANALYZE THE ABOVE DATA — NOT SEARCH FOR MORE.

The Tavily research system has already retrieved current web data across 6 categories.
Your role is to be the ANALYST who extracts intelligence from this raw data.

USER INPUTS:
- Event Category: {inputs['event_category']}
- Geography: {inputs['geography_region']}
- Event Format: {inputs['event_format']}
- Date Range: {inputs['event_date_range']}
- Target Audience: {inputs['expected_audience_persona']}

STRATEGY PROFILE CONTEXT:
{strategy_profile}

{web_context}
""",
        expected_output=(
            "Real-time research report with findings across 6 search areas. "
            "Each finding clearly states: what was searched, what was found, "
            "and whether it validates or challenges the current strategy. "
            "All findings labeled with confidence level."
        ),
        agent=agent,
    )


# ─────────────────────────────────────────────
# TASK 10 — DEVIL'S ADVOCATE CHALLENGE
# ─────────────────────────────────────────────
def task_devils_advocate(agent, inputs: dict,
                          strategy_profile: str,
                          sponsor_output: str,
                          speaker_output: str,
                          venue_output: str,
                          pricing_output: str,
                          gtm_output: str,
                          ops_output: str,
                          research_output: str,
                          web_context: str = "") -> Task:
    return Task(
        description=f"""
You are the DEVIL'S ADVOCATE for ConferaX.

Your mission: Ruthlessly challenge every major recommendation from every agent.
You are not here to be polite. You are here to find what will go wrong BEFORE it does.

STRUCTURE YOUR CHALLENGE EXACTLY AS FOLLOWS:

---

## CHALLENGE 1: STRATEGY PROFILE
Most dangerous assumption in the strategy profile?
What is the organizer NOT being told that they need to hear?
Confidence score challenge: Is the overall confidence score too high? Why?

## CHALLENGE 2: SPONSOR STRATEGY
Which sponsor recommendation is most likely to fail and why?
What happens to the event budget if the top 3 sponsors say no?
Is the estimated sponsorship revenue realistic for this market and budget?
What would a VC say about these sponsor projections?

## CHALLENGE 3: SPEAKER AND AGENDA
Which speaker is most likely unavailable or unaffordable?
Is the agenda realistic given the budget of {inputs['budget_range']}?
What happens if no global keynote speaker agrees to come?
Is the content depth right for this audience or is it too surface-level?

## CHALLENGE 4: VENUE
Is the best venue recommendation actually achievable given the budget?
What is the real risk of venue unavailability for this date?
Is the venue choice too ambitious or too conservative?

## CHALLENGE 5: PRICING AND ATTENDANCE
Is the attendance estimate realistic or optimistic?
What comparable event actually achieved these numbers?
What is the realistic no-show rate and how does it affect revenue?
Is the revenue model viable given total estimated costs?

## CHALLENGE 6: GTM STRATEGY
Are the recommended channels specific enough?
Which channel recommendations are actually generic despite appearing specific?
Is the campaign timeline realistic given the event date of {inputs['event_date_range']}?
What is the cost of reaching the target audience realistically?

## CHALLENGE 7: OPERATIONS AND RISK
What critical risk was missed entirely?
Is the ops timeline realistic for this geography and budget?
What is the most likely reason this event fails operationally?

## CHALLENGE 8: REAL-WORLD VALIDATION
What does the research data say that contradicts the agent recommendations?
Which recommendations are NOT supported by real-world data?

---

## DEVIL'S ADVOCATE VERDICT
Overall plan weakness score (0-100 where 100 = completely flawed):
Top 3 things that MUST change before this plan is viable:
Top 3 things the agents got RIGHT that should be kept exactly as is:

---

## RECOMMENDED FIXES
For every challenge you raised, give a specific fix.
Format: PROBLEM → ROOT CAUSE → SPECIFIC FIX

{web_context}

ALL AGENT OUTPUTS FOR REVIEW:
Strategy Profile: {strategy_profile}
Sponsor Output: {sponsor_output}
Speaker Output: {speaker_output}
Venue Output: {venue_output}
Pricing Output: {pricing_output}
GTM Output: {gtm_output}
Ops Output: {ops_output}
Research Output: {research_output}

EVENT CONTEXT:
- Budget: {inputs['budget_range']}
- Date: {inputs['event_date_range']}
- Geography: {inputs['geography_region']}
- Audience: {inputs['expected_audience_persona']}
- Objective: {inputs['organizer_objective']}
""",
        expected_output=(
            "A structured challenge report covering all 8 areas. "
            "Every challenge backed by specific reasoning, not vague criticism. "
            "Devil's Advocate Verdict with weakness score. "
            "Recommended fixes section: PROBLEM → ROOT CAUSE → SPECIFIC FIX for every challenge."
        ),
        agent=agent,
    )


# ─────────────────────────────────────────────
# TASK 11 — SELF-REFLECTION
# ─────────────────────────────────────────────
def task_self_reflection(agent, inputs: dict,
                          all_outputs: dict,
                          devils_advocate_output: str) -> Task:
    return Task(
        description=f"""
You are the SELF-REFLECTION AGENT for ConferaX.

Your mission: Perform a deep, honest meta-analysis of the entire pipeline.
Read every agent output AND the Devil's Advocate challenge.
Then answer these questions with complete intellectual honesty.

---

## SECTION 1: WHAT DID WE MISS?

List everything that a real conference planning expert would have caught
that this pipeline did NOT address. Be specific. Examples:
- Did we account for local permit requirements?
- Did we consider competing events on the same date?
- Did we address the cultural context of the audience?
- Did we account for payment gateway options for Indian ticket buyers?
- Did we consider accessibility beyond wheelchair access?

Minimum 5 missed items. More is better.

---

## SECTION 2: AGENT PERFORMANCE REVIEW

Rate each agent's output quality:

| Agent | Quality Score (0-10) | What they did well | What they did poorly | Should improve |
|---|---|---|---|---|
| Orchestrator | | | | |
| Sponsor Agent | | | | |
| Speaker Agent | | | | |
| Venue Agent | | | | |
| Pricing Agent | | | | |
| GTM Agent | | | | |
| Ops Agent | | | | |
| Research Agent | | | | |

For the 2 lowest-scoring agents: write a detailed improvement prescription.

---

## SECTION 3: OVERCONFIDENCE AUDIT

Where did agents claim HIGH confidence when the evidence was thin?
List every overconfident claim found across all outputs.
For each: CLAIM → WHY IT IS OVERCONFIDENT → REALISTIC CONFIDENCE LEVEL

---

## SECTION 4: DATA GAPS

What information is still missing that would materially change the strategy?
Rank by importance:
1. Most critical missing data (would completely change a recommendation)
2. Important missing data (would refine recommendations)
3. Nice-to-have data (would strengthen confidence)

---

## SECTION 5: PIPELINE IMPROVEMENT RECOMMENDATIONS

If this pipeline runs again next month, what should change?
Be specific — not "improve prompts" but HOW to improve which prompt for what reason.
Minimum 5 specific improvements.

---

## SECTION 6: THE SINGLE BIGGEST BLIND SPOT

What is the ONE thing this entire plan is getting wrong
that nobody has addressed yet?
This should be something that keeps a real event organizer up at night.

---

## SECTION 7: REVISED PRIORITY LIST

Given everything above, what are the TOP 10 decisions
the organizer must make IN ORDER OF PRIORITY?
Each decision: WHAT → WHY NOW → WHAT HAPPENS IF DELAYED

ALL PIPELINE OUTPUTS:
Strategy Profile: {all_outputs.get('strategy_profile', '')}
Sponsor Output: {all_outputs.get('sponsor_output', '')}
Speaker Output: {all_outputs.get('speaker_output', '')}
Venue Output: {all_outputs.get('venue_output', '')}
Pricing Output: {all_outputs.get('pricing_output', '')}
GTM Output: {all_outputs.get('gtm_output', '')}
Ops Output: {all_outputs.get('ops_output', '')}
Research Output: {all_outputs.get('research_output', '')}
Devil's Advocate Output: {devils_advocate_output}

EVENT CONTEXT:
Budget: {inputs['budget_range']}
Date: {inputs['event_date_range']}
Geography: {inputs['geography_region']}
Category: {inputs['event_category']}
Objective: {inputs['organizer_objective']}
""",
        expected_output=(
            "Self-reflection report with 7 sections: "
            "What we missed (5+ items), agent performance table, overconfidence audit, "
            "data gaps (ranked), pipeline improvement recommendations (5+), "
            "single biggest blind spot, and revised priority list (top 10 decisions in order)."
        ),
        agent=agent,
    )


# ─────────────────────────────────────────────
# TASK 12 — DECISION LAYER
# Makes final, justified decisions on everything
# ─────────────────────────────────────────────
def task_decision_layer(agent, inputs: dict,
                         all_outputs: dict,
                         devils_advocate_output: str,
                         self_reflection_output: str) -> Task:
    return Task(
        description=f"""
You are the DECISION LAYER — the final arbiter of ConferaX.

You have heard from 8 specialist agents, a Devil's Advocate, and a Self-Reflection auditor.
Now it is time to make FINAL, COMMITTED, JUSTIFIED DECISIONS.

You are not summarizing. You are deciding.
Every decision must be clear, specific, and actionable TODAY.

---

## DECISION FORMAT (use for every decision):

**DECISION**: [Specific, committed choice — not "consider X" but "DO X"]
**JUSTIFICATION**: [Why this over all alternatives — reference specific agent outputs]
**DEVIL'S ADVOCATE RESPONSE**: [Acknowledge the challenge raised — then refute or accommodate it]
**TRADE-OFF ACCEPTED**: [What you are giving up by making this choice]
**CONFIDENCE**: [0-100] — [specific reasoning for this confidence level]
**REVERSAL TRIGGER**: [The specific condition that would cause you to change this decision]

---

## DECISION 1: VENUE
Make the final venue decision.
Name the venue. Explain why. Address the Devil's Advocate challenge on venue.

## DECISION 2: SPEAKER LINEUP
Commit to the top 3 speakers to pursue first.
Name them. Prioritize outreach order. Address availability risk.

## DECISION 3: TICKET PRICING
Set the exact ticket price for each tier.
Give specific INR numbers. Justify against market data and revenue needs.

## DECISION 4: TOP 3 SPONSORS TO APPROACH FIRST
Name them in priority order.
Give the exact first message/hook for each.
Address what happens if all 3 say no.

## DECISION 5: PRIMARY GTM CHANNEL
Pick ONE channel to go all-in on first.
Name it specifically. Give the first 3 posts/messages to send.

## DECISION 6: BUDGET ALLOCATION
Decide how to split the budget: {inputs['budget_range']}
Give percentages AND estimated INR amounts for:
- Venue
- Speakers (fees + travel)
- Marketing
- Ops/Logistics
- Tech/AV
- Contingency reserve

## DECISION 7: BIGGEST RISK TO MITIGATE FIRST
Name the single highest-priority risk.
Give the specific action to take THIS WEEK to reduce it.

## DECISION 8: WHAT TO DO IF BUDGET IS 20% LESS
If the organizer comes back and says budget is 20% lower than stated,
what is the first thing to cut and how does the plan change?

## DECISION 9: GO / NO-GO CRITERIA
Define the criteria that would make you recommend NOT doing this event.
Be specific: "If X happens by Y date, recommend cancelling."

## DECISION 10: FIRST 7 DAYS ACTION PLAN
What must happen in the first 7 days after this report is read?
Give a day-by-day plan with specific actions, owner roles, and success criteria.

---

## FINAL VERDICT
Overall plan viability score: X/100
Recommended path: PROCEED / PROCEED WITH MODIFICATIONS / PAUSE AND REASSESS
One-sentence strategic recommendation the organizer should read first.

---

INPUTS FROM ALL AGENTS:
Strategy Profile: {all_outputs.get('strategy_profile', '')}
Sponsor Output: {all_outputs.get('sponsor_output', '')}
Speaker Output: {all_outputs.get('speaker_output', '')}
Venue Output: {all_outputs.get('venue_output', '')}
Pricing Output: {all_outputs.get('pricing_output', '')}
GTM Output: {all_outputs.get('gtm_output', '')}
Ops Output: {all_outputs.get('ops_output', '')}
Research Output: {all_outputs.get('research_output', '')}
Devil's Advocate: {devils_advocate_output}
Self-Reflection: {self_reflection_output}

EVENT CONTEXT:
Budget: {inputs['budget_range']}
Date: {inputs['event_date_range']}
Geography: {inputs['geography_region']}
Category: {inputs['event_category']}
Objective: {inputs['organizer_objective']}
Hard Constraints: {inputs['hard_constraints']}
""",
        expected_output=(
            "Decision Layer report with 10 fully justified decisions using the standard format. "
            "Every decision: DECISION + JUSTIFICATION + DEVIL'S ADVOCATE RESPONSE + "
            "TRADE-OFF + CONFIDENCE + REVERSAL TRIGGER. "
            "Ends with Final Verdict and 7-day action plan."
        ),
        agent=agent,
    )
