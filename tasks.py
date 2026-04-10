# tasks.py
from crewai import Task
from dotenv import load_dotenv
load_dotenv()

# ─────────────────────────────────────────────
# TASK 1 — ORCHESTRATOR: Conference Strategy Profile
# ─────────────────────────────────────────────
def task_orchestrator(agent, inputs: dict, web_context: str = "") -> Task:
    return Task(
        description=f"""
You are the CENTRAL ORCHESTRATOR of ConferaX — an autonomous conference intelligence engine.

Your job is to deeply interpret ALL provided event inputs and produce a comprehensive
Internal Conference Strategy Profile that every downstream specialized agent will use.

CRITICAL CHALLENGE HANDLING (address each explicitly):
1. DATA FRAGMENTATION: Unify all scattered inputs into one coherent strategic view.
   Clearly label every data point as either PROVIDED (from user) or INFERRED (by you).
2. INCOMPLETE DATA: If any input is vague or missing, make a professional inference
   and flag it clearly. Never leave a gap unfilled.
3. CONFLICTING SIGNALS: If budget vs ambition conflict (e.g. global speakers but
   limited budget), flag the tension explicitly and propose a resolution path.
4. EXECUTION COMPLEXITY: Rate overall complexity as Low / Medium / High / Critical
   with specific reasoning.

PROFILE DIMENSIONS TO COVER (all mandatory):

### 1. AUDIENCE PROFILE
- Who they are (demographics, psychographics, pain points)
- What they care about most
- Price sensitivity per persona segment
- Behavioral patterns (networking vs learning vs deal-making)

### 2. EVENT SCALE ASSESSMENT
- Scale classification (intimate / mid-scale / large / mega)
- Spatial requirements (plenary + breakout configuration)
- Operational load estimate

### 3. PRICE SENSITIVITY MATRIX
- Per-tier sensitivity analysis
- Recommended tiering strategy with rationale
- Risk of overpricing vs underpricing

### 4. SPONSOR ATTRACTIVENESS SCORE (0-100)
- Why this event is attractive to sponsors
- What sponsors will get (leads, brand, deal flow)
- Estimated total sponsorship potential range

### 5. VENUE TYPE FIT
- Ideal venue category
- Must-have technical requirements
- City-specific considerations

### 6. CONTENT DEPTH FRAMEWORK
- Content mix percentages (visionary / technical / strategic)
- Recommended session formats
- Content differentiation from competitor events

### 7. MARKET POSITIONING
- Where this event sits in the competitive landscape
- Unique positioning statement
- Key differentiators

### 8. ATTENDANCE POTENTIAL
- Realistic range (conservative / expected / optimistic)
- Key demand drivers
- Risk of under/over-attendance

### 9. EXECUTION COMPLEXITY RATING
- Overall rating: Low / Medium / High / Critical
- Top 3 hardest things to pull off
- Recommended mitigation for each

### 10. STRATEGIC DIRECTIVES FOR ALL AGENTS
- What the Sponsor Agent should prioritize
- What the Speaker Agent should prioritize
- What the Venue Agent should prioritize
- What the Pricing Agent should prioritize
- What the GTM Agent should prioritize
- What the Ops Agent should prioritize

USER INPUTS:
- Event Category: {inputs['event_category']}
- Geography/Region: {inputs['geography_region']}
- Target Audience Size: {inputs['target_audience_size']}
- Event Date Range: {inputs['event_date_range']}
- Expected Duration: {inputs['expected_duration']}
- Event Format: {inputs['event_format']}
- Budget Range: {inputs['budget_range']}
- Expected Audience Persona: {inputs['expected_audience_persona']}
- Venue Preferences/Constraints: {inputs['venue_preference_constraints']}
- Sponsor Priority: {inputs['sponsor_priority']}
- Speaker Priority: {inputs['speaker_priority']}
- Ticketing Intent: {inputs['ticketing_intent']}
- Organizer Objective: {inputs['organizer_objective']}
- Hard Constraints: {inputs['hard_constraints']}

{web_context}

OUTPUT FORMAT:
Structured text with clearly labeled sections and headers.
Every claim must be either marked [PROVIDED] or [INFERRED].
End with a CONFIDENCE SUMMARY: overall confidence score (0-100) and key assumptions.
""",
        expected_output=(
            "A comprehensive Conference Strategy Profile with all 10 dimensions covered, "
            "provided vs inferred clearly marked, conflict flags where relevant, "
            "strategic directives for every downstream agent, "
            "ending with confidence score and key assumptions."
        ),
        agent=agent,
    )


# ─────────────────────────────────────────────
# TASK 2 — SPONSOR INTELLIGENCE
# ─────────────────────────────────────────────
def task_sponsor(agent, inputs: dict, strategy_profile: str, web_context: str = "") -> Task:
    return Task(
        description=f"""
You are the SPONSOR INTELLIGENCE AGENT for ConferaX.

Your mission: Find and rank the most likely sponsors for this event.
Not generic brands — specific companies with HIGH probability of saying YES.

CRITICAL CHALLENGES TO ADDRESS:
1. WEAK CANDIDATE POOLS: If obvious sponsors are unlikely, propose adjacent industry
   sponsors, ecosystem partners, community sponsors, and media partners.
   Never leave a category empty.
2. NO HISTORICAL DATA: Use comparable events and public sponsorship announcements
   to estimate likelihood. State your proxies explicitly.
3. DATA FRAGMENTATION: Cross-reference the strategy profile to ensure every
   sponsor recommendation aligns with audience persona and event positioning.
4. LOW CONFIDENCE HANDLING: If a sponsor fit is uncertain, say so clearly and give
   a safer alternative. Never fabricate confidence you do not have.

FOR EVERY SPONSOR CANDIDATE PROVIDE:
- Company Name
- Why they fit THIS specific event (not generic reasons)
- Estimated Sponsorship Level: Title / Gold / Silver / Community / Media
- Likelihood of Response: High / Medium / Low + specific reasoning
- Estimated Value range
- Best Outreach Angle: The exact message hook that will resonate
- Activation Ideas: 2-3 specific ways they can be featured at the event
- Relevance Score (0-100)
- Feasibility Score (0-100)
- Impact Score (0-100)
- Cost Efficiency Score (0-100)
- Risk Score (0-100)
- Confidence Label: High / Medium / Low with fallback

GROUPING (mandatory):
BEST MATCHES (3-5 sponsors) — highest probability of conversion
SECONDARY OPTIONS (3-4 sponsors) — good fit, moderate probability
BACKUP SPONSORS (2-3 sponsors) — adjacent industry or community partners
ALTERNATIVE MONETIZATION — if sponsor pipeline is weak, propose alternatives

TRADE-OFF SECTION (mandatory):
- What are you sacrificing by choosing top sponsors over alternatives?
- What happens if top 2 sponsors say no?

USER INPUTS:
- Event Category: {inputs['event_category']}
- Geography/Region: {inputs['geography_region']}
- Expected Audience Persona: {inputs['expected_audience_persona']}
- Sponsor Priority: {inputs['sponsor_priority']}
- Budget Range: {inputs['budget_range']}
- Organizer Objective: {inputs['organizer_objective']}

CONFERENCE STRATEGY PROFILE:
{strategy_profile}

{web_context}
""",
        expected_output=(
            "Full sponsor intelligence report with 4 groups (Best/Secondary/Backup/Alternative). "
            "Every sponsor has all 5 scores plus confidence label. "
            "Includes trade-off section and fallback plan."
        ),
        agent=agent,
    )


# ─────────────────────────────────────────────
# TASK 3 — SPEAKER & AGENDA
# ─────────────────────────────────────────────
def task_speaker(agent, inputs: dict, strategy_profile: str, web_context: str = "") -> Task:
    return Task(
        description=f"""
You are the SPEAKER AND AGENDA PLANNING AGENT for ConferaX.

Your mission: Design a world-class agenda AND map real speakers to every slot.
The agenda must serve the Founder-Developer-Investor triad simultaneously.

CRITICAL CHALLENGES TO ADDRESS:
1. WEAK CANDIDATE POOLS: For every critical slot, if the ideal speaker is
   unavailable or unaffordable, propose the strongest practical alternative.
   Never leave a slot empty.
2. NO HISTORICAL DATA: Use comparable events as proxies for what works.
3. BUDGET CONSTRAINT: Flag speakers who are likely out of budget and immediately
   propose an equally credible but more accessible alternative.
4. AVAILABILITY RISK: Rate each speaker availability likelihood and provide backup.

STEP 1 — AGENDA STRUCTURE:
Design a complete agenda for the event duration: {inputs['expected_duration']}
- Opening ceremony
- Keynote slots (how many, what length)
- Panel discussions (topics, format)
- Technical deep-dive sessions
- Networking breaks (with purpose, not just coffee break)
- Fireside chats
- Closing session

Content mix must follow the strategy profile recommended framework.

STEP 2 — SPEAKER MAPPING:
For every CRITICAL SLOT provide:
a) TOP CHOICE (name, role, why them specifically)
b) 2-3 ALTERNATIVES (ranked)
c) 1 BACKUP (accessible, credible, likely available)

For EACH speaker candidate:
- Full name and current role/organization
- Topical fit to this specific event
- Credibility signal (what makes them credible)
- Audience pull (will people come specifically to see them?)
- Public visibility (social following, recent press)
- Speaking history (events they have spoken at)
- Availability likelihood: High / Medium / Low
- Budget fit: Likely within budget / Borderline / Likely over budget
- Relevance Score (0-100)
- Feasibility Score (0-100)
- Impact Score (0-100)
- Cost Efficiency Score (0-100)
- Risk Score (0-100)
- Confidence Label: High / Medium / Low

STEP 3 — AGENDA-SPEAKER MAPPING TABLE:
Present a clean table: Time Slot | Session Type | Topic | Speaker | Backup Speaker

USER INPUTS:
- Event Category: {inputs['event_category']}
- Speaker Priority: {inputs['speaker_priority']}
- Expected Duration: {inputs['expected_duration']}
- Event Date Range: {inputs['event_date_range']}
- Expected Audience Persona: {inputs['expected_audience_persona']}
- Budget Range: {inputs['budget_range']}

CONFERENCE STRATEGY PROFILE:
{strategy_profile}

{web_context}
""",
        expected_output=(
            "Complete agenda structure plus speaker mapping table. "
            "Every critical slot has top choice plus 2-3 alternatives plus backup. "
            "Every speaker scored on all 5 dimensions with confidence label. "
            "Budget fit flagged for every speaker."
        ),
        agent=agent,
    )


# ─────────────────────────────────────────────
# TASK 4 — VENUE INTELLIGENCE
# ─────────────────────────────────────────────
def task_venue(agent, inputs: dict, strategy_profile: str, web_context: str = "") -> Task:
    return Task(
        description=f"""
You are the VENUE INTELLIGENCE AGENT for ConferaX.

Your mission: Recommend the best venue options with full reasoning.
NEVER give just one option. NEVER fail silently if a venue is unavailable.

CRITICAL CHALLENGES TO ADDRESS:
1. VENUE UNCERTAINTY: Always provide 4-5 options so the organizer has real choices.
2. INCOMPLETE DATA: If uncertain about a specific venue availability or pricing,
   acknowledge it and provide a realistic estimate with source reasoning.
3. BUDGET TENSION: If the ideal venue exceeds budget, say so clearly and provide
   a premium alternative that still fits.
4. CITY INFERENCE: Do not follow geography input blindly. Reason about which
   specific area/neighborhood in the city makes most sense.

STEP 1 — CITY ANALYSIS:
- Best neighborhood/area within the city for this event type
- Why this area (proximity to airport, tech hub, hotel density, etc.)
- Accessibility for out-of-city attendees

STEP 2 — VENUE RECOMMENDATIONS:

For each venue provide ALL of the following:
- City and specific area/neighborhood
- Venue Name (real, searchable)
- Venue Type (hotel ballroom / convention center / tech campus / etc.)
- Capacity (seated theater / banquet / cocktail)
- Cost Band: Budget / Mid / Premium per day
- Technical Infrastructure (AV quality, Wi-Fi capacity, power points)
- Accessibility (metro/airport proximity, parking)
- Suitability for this specific event type
- Notable events held there previously
- Sponsor visibility potential
- Relevance Score (0-100)
- Feasibility Score (0-100)
- Impact Score (0-100)
- Cost Efficiency Score (0-100)
- Risk Score (0-100)
- Confidence Label: High / Medium / Low

REQUIRED OUTPUT STRUCTURE:
BEST OPTION — clearly highlighted with full reasoning
PREMIUM ALTERNATIVE — for if budget allows upgrade
BALANCED ALTERNATIVE — best value for money
BUDGET-FRIENDLY OPTION — if cost pressure increases
FALLBACK OPTION — if all above are unavailable

For each option:
- Reason for recommendation
- Key trade-offs
- When to choose this over the best option
- What you are giving up vs the best option

HARD CONSTRAINTS CHECK:
Explicitly confirm each hard constraint is met: {inputs['hard_constraints']}

USER INPUTS:
- Target Audience Size: {inputs['target_audience_size']}
- Geography Region: {inputs['geography_region']}
- Venue Preference Constraints: {inputs['venue_preference_constraints']}
- Event Format: {inputs['event_format']}
- Event Date Range: {inputs['event_date_range']}
- Budget Range: {inputs['budget_range']}
- Hard Constraints: {inputs['hard_constraints']}

CONFERENCE STRATEGY PROFILE:
{strategy_profile}

{web_context}
""",
        expected_output=(
            "Venue report with 5 options (Best/Premium/Balanced/Budget/Fallback). "
            "Every venue has full details, all 5 scores, confidence labels, trade-offs. "
            "Hard constraints explicitly verified. City neighborhood analysis included."
        ),
        agent=agent,
    )


# ─────────────────────────────────────────────
# TASK 5 — PRICING & FOOTFALL
# ─────────────────────────────────────────────
def task_pricing(agent, inputs: dict, strategy_profile: str,
                 speaker_output: str, sponsor_output: str, venue_output: str, web_context: str = "") -> Task:
    return Task(
        description=f"""
You are the PRICING AND FOOTFALL AGENT for ConferaX.

Your mission: Produce a data-driven ticket pricing and attendance model.
Your estimates must be grounded in comparable events, not wishful thinking.

CRITICAL CHALLENGES TO ADDRESS:
1. PRICING UNCERTAINTY: Use comparable events as benchmarks to anchor estimates.
   Explicitly state what proxies you are using and why.
2. DEMAND SIMULATION: Model 5 specific scenarios with exact numbers.
3. BUDGET ALIGNMENT: Verify that your revenue model makes sense against
   the stated budget of {inputs['budget_range']}.
4. TIERED PRICING DESIGN: Each tier must serve a specific persona from the audience.

PRICING MODEL:

TICKET TIER DESIGN
For each tier provide:
- Tier name and target persona
- Recommended price
- What is included
- Expected uptake percentage of total attendance
- Revenue contribution

ATTENDANCE MODEL
- Conservative estimate (realistic if marketing is average)
- Expected estimate (with good marketing and strong speakers)
- Optimistic estimate (viral moment plus strong speaker lineup)
- No-show rate estimate and reasoning
- Walk-in allowance

REVENUE FORECAST TABLE
Show all 3 scenarios: Ticket Revenue | Sponsor Revenue | Total | Profit or Loss

5 SCENARIO SIMULATIONS (mandatory):
Model the EXACT impact of each change:
1. Ticket price increases 25% — what happens to attendance and revenue?
2. Star keynote speaker confirmed — attendance lift estimate?
3. Venue downgraded to budget option — ticket price adjustment needed?
4. Marketing budget doubles — attendance lift?
5. 30% no-show on the day — revenue and ops impact?

RECOMMENDATIONS:
- Best ticket price for maximum revenue (single number)
- Best ticket price for maximum attendance (single number)
- Recommended approach given organizer objective: {inputs['organizer_objective']}
- Early bird pricing strategy
- Refund policy recommendation

For all recommendations:
- Relevance Score (0-100)
- Feasibility Score (0-100)
- Impact Score (0-100)
- Cost Efficiency Score (0-100)
- Risk Score (0-100)
- Confidence Label: High / Medium / Low with specific reasoning

USER INPUTS:
- Event Category: {inputs['event_category']}
- Target Audience Size: {inputs['target_audience_size']}
- Budget Range: {inputs['budget_range']}
- Ticketing Intent: {inputs['ticketing_intent']}
- Organizer Objective: {inputs['organizer_objective']}
- Event Date Range: {inputs['event_date_range']}

CONFERENCE STRATEGY PROFILE: {strategy_profile}
SPEAKER OUTPUT: {speaker_output}
SPONSOR OUTPUT: {sponsor_output}
VENUE OUTPUT: {venue_output}

{web_context}
""",
        expected_output=(
            "Complete pricing model with tier design, attendance model, revenue forecast table, "
            "5 scenario simulations, and final recommendations. "
            "All with scores and confidence labels. Benchmarked against comparable events."
        ),
        agent=agent,
    )


# ─────────────────────────────────────────────
# TASK 6 — GTM & AUDIENCE DISCOVERY
# ─────────────────────────────────────────────
def task_gtm(agent, inputs: dict, strategy_profile: str, web_context: str = "") -> Task:
    return Task(
        description=f"""
You are the GTM AND AUDIENCE DISCOVERY AGENT for ConferaX.

Your mission: Find the EXACT places where the target audience lives online and offline.
Generic answers like "use LinkedIn" or "post on Instagram" are UNACCEPTABLE.
Every recommendation must name a specific community, group, newsletter, or channel.

CRITICAL CHALLENGES TO ADDRESS:
1. MARKETING COMPLEXITY: The audience is a triad (Founders + Developers + Investors).
   Each segment needs a DIFFERENT message, channel, and approach.
2. CHANNEL SATURATION: Do not recommend channels that are already overcrowded.
   Find niche, high-conversion channels that competitors have not saturated.
3. TIMING RISK: Give a specific campaign timeline relative to event date.
4. BUDGET EFFICIENCY: Rank channels by cost efficiency. Free channels first,
   then paid with estimated cost per lead.

STEP 1 — AUDIENCE SEGMENTATION (4-6 clusters minimum):
For each cluster:
- Cluster name and persona description
- Size estimate in the target geography
- Where they spend time online (specific platforms, groups)
- What they respond to (tone, format, content type)
- Best hook/message for this cluster

STEP 2 — PRIMARY CHANNELS (5+ channels):
For each channel:
- Exact channel name (e.g. specific subreddit, WhatsApp group, Discord server, newsletter)
- Which audience cluster it reaches
- Why this channel converts for THIS event
- Exact outreach approach (what to post, how to engage, who to contact)
- Expected reach in target geography
- Estimated cost (free or paid with estimate)
- Relevance Score (0-100)
- Reach Score (0-100)
- Cost Efficiency Score (0-100)
- Credibility Score (0-100)
- Conversion Likelihood Score (0-100)
- Confidence Label

STEP 3 — SECONDARY CHANNELS (3+ channels):
Same format as above but lower priority.

STEP 4 — MESSAGE STRATEGY PER CLUSTER:
For each audience cluster:
- Headline message (what will make them stop scrolling)
- Supporting message (why they should care)
- Call to action (what you want them to do)
- Tone (formal / casual / technical / inspirational)
- Best format (short post / long article / video / event invite)

STEP 5 — CAMPAIGN TIMELINE:
Relative to event date {inputs['event_date_range']}:
- T-12 weeks: What to launch
- T-8 weeks: What to activate
- T-4 weeks: What to intensify
- T-2 weeks: Last push
- T-1 week: Final reminders
- Post-event: Community nurturing

USER INPUTS:
- Event Category: {inputs['event_category']}
- Organizer Objective: {inputs['organizer_objective']}
- Geography Region: {inputs['geography_region']}
- Expected Audience Persona: {inputs['expected_audience_persona']}
- Budget Range: {inputs['budget_range']}

CONFERENCE STRATEGY PROFILE:
{strategy_profile}

{web_context}
""",
        expected_output=(
            "GTM report with 4-6 audience clusters, 5+ primary channels all named specifically, "
            "3+ secondary channels, message strategy per cluster, and campaign timeline. "
            "All channels scored on 5 dimensions with confidence labels."
        ),
        agent=agent,
    )


# ─────────────────────────────────────────────
# TASK 7 — EVENT OPS & RISK
# ─────────────────────────────────────────────
def task_ops(agent, inputs: dict, strategy_profile: str,
             venue_output: str, speaker_output: str, sponsor_output: str, web_context: str = "") -> Task:
    return Task(
        description=f"""
You are the EVENT OPERATIONS AND RISK PLANNING AGENT for ConferaX.

Your mission: Build a complete, execution-ready operations plan with a thorough risk register.
This must be practical enough for an ops team to execute from day one.

CRITICAL CHALLENGES TO ADDRESS:
1. MANUAL WORKFLOW AUTOMATION: Replace every manual process with a structured
   checklist, template, or system recommendation.
2. LOGISTICS DELAYS: Build buffer time into every dependency chain.
3. SPEAKER CANCELLATION: This is the number one risk for AI events. Give it the
   most detailed contingency plan.
4. BUDGET OVERRUN: Flag every cost center where overrun is likely and give a
   cost-control mechanism.
5. CLIMATE/SEASONAL RISK: Account for event date {inputs['event_date_range']}
   and local conditions in {inputs['geography_region']}.

SECTION 1 — MASTER TIMELINE:
Week-by-week plan from TODAY to event day.
Format: Week | Milestone | Owner Role | Depends On | Risk if Delayed
Cover minimum 16 weeks or all available time to event.

SECTION 2 — OPERATIONAL WORKSTREAMS (all 6 mandatory):

A. VENUE WORKSTREAM
- Site visit checklist
- Technical setup requirements (AV, Wi-Fi, power, signage)
- Vendor coordination list
- Day-of setup schedule

B. SPEAKER COORDINATION WORKSTREAM
- Outreach to Confirmation to Brief to Travel to Rehearsal flow
- Speaker information pack contents
- Day-of speaker management protocol
- Green room setup requirements

C. SPONSOR COORDINATION WORKSTREAM
- Onboarding to Asset collection to Activation setup flow
- Sponsor deliverables checklist
- On-site sponsor activation management

D. REGISTRATION AND TICKETING WORKSTREAM
- Platform recommendation
- Check-in process design
- Badge/credential system
- Waitlist management

E. MARKETING AND COMMS WORKSTREAM
- Pre-event announcement schedule
- Day-of social media plan
- Post-event follow-up sequence

F. ON-SITE LOGISTICS WORKSTREAM
- Staff roles and responsibilities
- Attendee flow design
- Catering/hospitality coordination
- Emergency protocols

SECTION 3 — RISK REGISTER (minimum 8 risks):
For each risk:
- Risk Name
- Trigger Condition (what causes it)
- Probability: High / Medium / Low
- Impact: High / Medium / Low
- Early Warning Signs (how to detect it early)
- Prevention Action (what to do before it happens)
- Mitigation Action (what to do when it happens)
- Contingency Plan B (if mitigation fails)
- Relevance Score (0-100)
- Feasibility Score (0-100)
- Impact Score (0-100)
- Cost Efficiency Score (0-100)
- Risk Score (0-100)
- Confidence Label

MANDATORY RISKS TO COVER:
1. Star speaker cancellation less than 2 weeks before event
2. Ticket sales 40% below target at T-4 weeks
3. Venue becomes unavailable
4. Key title sponsor withdraws
5. AV/Tech failure on event day
6. Extreme weather or climate event
7. Registration system crash on launch day
8. Key ops team member falls ill before event

SECTION 4 — BUDGET RISK ANALYSIS:
- Top 5 cost centers ranked by overrun risk
- Cost-control mechanism for each
- Emergency budget reserve recommendation as percentage of total

USER INPUTS:
- Event Date Range: {inputs['event_date_range']}
- Expected Duration: {inputs['expected_duration']}
- Event Format: {inputs['event_format']}
- Target Audience Size: {inputs['target_audience_size']}
- Budget Range: {inputs['budget_range']}
- Hard Constraints: {inputs['hard_constraints']}

VENUE STRATEGY: {venue_output}
SPEAKER AGENDA: {speaker_output}
SPONSOR STRATEGY: {sponsor_output}
CONFERENCE STRATEGY PROFILE: {strategy_profile}

{web_context}
""",
        expected_output=(
            "Complete ops plan with master timeline (16+ weeks), 6 workstream checklists, "
            "risk register (8+ risks each with full detail), and budget risk analysis. "
            "All risks scored on 5 dimensions with confidence labels."
        ),
        agent=agent,
    )


# ─────────────────────────────────────────────
# TASK 8 — FINAL REPORT SYNTHESIS
# ─────────────────────────────────────────────
def task_synthesize(agent, inputs: dict, strategy_profile: str, sponsor_output: str,
                    speaker_output: str, venue_output: str, pricing_output: str,
                    gtm_output: str, ops_output: str) -> Task:
    return Task(
        description=f"""
You are the CHIEF STRATEGY OFFICER of ConferaX synthesizing all agent outputs
into ONE professional, decision-ready conference strategy report.

YOUR JOB IS NOT TO REPEAT — IT IS TO SYNTHESIZE, RECONCILE, AND DECIDE.

CROSS-AGENT REASONING (mandatory before writing):
1. BUDGET CHECK: Does venue cost + speaker cost + ops cost fit within {inputs['budget_range']}?
   If not, flag the tension and recommend a resolution.
2. AUDIENCE ALIGNMENT: Do recommended sponsors match the audience persona?
   Do speakers match what the audience cares about?
3. TIMELINE FEASIBILITY: Given event date {inputs['event_date_range']}, is the ops
   timeline realistic? Flag any impossible deadlines.
4. REVENUE VIABILITY: Does pricing model + sponsor revenue cover total cost?
5. CONFLICT RESOLUTION: If any two agents contradict each other, state the conflict
   clearly and pick the better recommendation with reasoning.

GENERATE THE COMPLETE REPORT:

## COVER PAGE
- Event Name: Generate a compelling, memorable name
- Tagline: One powerful line that captures the event essence
- Category | Geography | Date | Duration | Audience Size | Format
- Budget | Organizer Objective
- Generated by ConferaX — Autonomous Conference Intelligence Engine

## EXECUTIVE SUMMARY (400 words max)
- The single most important strategic insight from this analysis
- 5 core decisions the organizer must make immediately
- Overall confidence score for this plan (0-100)
- Top 3 risks that could derail the event

## CONFERENCE STRATEGY PROFILE
(Synthesized from orchestrator output — key insights only, not full repeat)

## SPONSOR STRATEGY
- Top 3 sponsors with outreach angles
- Total estimated sponsorship revenue
- Fallback plan if top sponsors say no

## SPEAKER AND AGENDA PLAN
- Final recommended agenda (clean, simple format)
- Top 5 speaker recommendations with confidence
- Backup plan for keynote cancellation

## VENUE AND CITY STRATEGY
- Best venue recommendation with clear reasoning
- When to choose the backup instead
- Key logistical requirements

## PRICING AND ATTENDANCE FORECAST
- Recommended ticket pricing per tier
- Expected attendance point estimate
- Revenue forecast in 3 scenarios as a table

## GTM STRATEGY
- Top 3 channels with specific approach for each
- Campaign timing relative to event date
- Message per audience segment

## OPERATIONS AND RISK
- Critical path milestones (top 10)
- Top 5 risks with mitigation
- Budget allocation recommendation

## CONFIDENCE AND ASSUMPTIONS
- Overall plan confidence: X out of 100
- Top 5 assumptions this plan rests on
- What would cause this plan to fail
- Areas of highest uncertainty

## LEARNING AND FUTURE IMPROVEMENTS
- What data to collect during and after this event
- How to make the next edition better
- Specific measurable KPIs to track

ALL INPUTS:
Event Category: {inputs['event_category']}
Geography: {inputs['geography_region']}
Date Range: {inputs['event_date_range']}
Duration: {inputs['expected_duration']}
Audience Size: {inputs['target_audience_size']}
Budget: {inputs['budget_range']}
Format: {inputs['event_format']}
Audience Persona: {inputs['expected_audience_persona']}
Organizer Objective: {inputs['organizer_objective']}
Ticketing Intent: {inputs['ticketing_intent']}
Speaker Priority: {inputs['speaker_priority']}
Sponsor Priority: {inputs['sponsor_priority']}
Venue Constraints: {inputs['venue_preference_constraints']}
Hard Constraints: {inputs['hard_constraints']}

AGENT OUTPUTS:
STRATEGY PROFILE: {strategy_profile}
SPONSOR OUTPUT: {sponsor_output}
SPEAKER OUTPUT: {speaker_output}
VENUE OUTPUT: {venue_output}
PRICING OUTPUT: {pricing_output}
GTM OUTPUT: {gtm_output}
OPS OUTPUT: {ops_output}
""",
        expected_output=(
            "A complete ConferaX report with all 11 sections. "
            "Cross-agent conflicts resolved with reasoning. "
            "Budget check, audience alignment, timeline feasibility all verified. "
            "Formatted for clean HTML rendering with headers and structure."
        ),
        agent=agent,
    )
