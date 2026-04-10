# config/settings.py

GROQ_MODEL = "llama-3.3-70b-versatile"  # Best Groq model for complex reasoning

AGENT_TEMPERATURE = 0.3  # Low = more structured, consistent outputs

# Scoring framework used by all agents
SCORING_DIMENSIONS = ["Relevance", "Feasibility", "Impact", "Cost Efficiency", "Risk"]
CONFIDENCE_LABELS = ["High", "Medium", "Low"]
