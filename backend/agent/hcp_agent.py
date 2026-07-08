"""
HCP CRM Agent — LangGraph Tools with Direct Dispatch Routing
Architecture: 5 @tool-decorated LangGraph tools + keyword-based router for reliability.

Tools:
1. log_interaction        - Extract & fill form from natural language (LLM entity extraction)
2. edit_interaction       - Update specific fields from natural language
3. summarize_interaction  - Generate professional AI summary
4. suggest_followup       - Suggest follow-up actions (AI sales coach)
5. get_interaction_insights - General pharma sales guidance
"""

import json
import re
from datetime import date
from typing import Optional, Any, Dict

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from langchain_core.tools import tool
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from typing import Annotated
from typing_extensions import TypedDict

from config import get_settings

settings = get_settings()

# ─────────────────────────────────────────────
# LLM Setup
# ─────────────────────────────────────────────
llm = ChatGroq(
    api_key=settings.GROQ_API_KEY,
    model="llama-3.1-8b-instant",
    temperature=0.1,
)


def today_str() -> str:
    return date.today().isoformat()


def extract_json(text: str) -> Optional[Dict]:
    """Extract the first valid JSON object from a string."""
    match = re.search(r"\{[\s\S]*\}", text)
    if match:
        try:
            return json.loads(match.group())
        except json.JSONDecodeError:
            return None
    return None


# ─────────────────────────────────────────────
# LangGraph State
# ─────────────────────────────────────────────
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]
    form_data: Dict[str, Any]
    tool_used: Optional[str]
    action: Optional[str]


# ─────────────────────────────────────────────
# INTENT CLASSIFIER — Python keyword router
# (zero LLM cost, instant routing)
# ─────────────────────────────────────────────
def classify_intent(message: str) -> str:
    msg = message.lower()

    # CRM form field names — used to detect edit intent
    field_keywords = [
        "hcp name", "doctor name", "dr name", "name",
        "specialty", "speciality", "location", "hospital", "clinic",
        "date", "time", "product", "sentiment", "feeling",
        "notes", "discussion", "summary", "outcomes",
        "follow up date", "follow-up date", "brochure", "sample",
        "interaction type", "meeting type", "attendee"
    ]

    # Edit — check BEFORE log
    edit_triggers = [
        "change", "update", "correct", "mistake", "actually",
        "edit", "modify", "wrong", "fix", "replace", "rename",
        "set", "set the", "put", "make it", "make the",
        "add the", "add hcp", "add name", "add doctor",
    ]
    if any(t in msg for t in edit_triggers):
        return "edit"

    # Also treat as edit if message references a specific field name with a value
    # e.g. "add the hcp name as Aditya", "name is Dr. John", "the specialty is Cardiology"
    field_with_value_patterns = [
        r"\b(name|specialty|location|sentiment|product|date|notes|summary|brochure|sample)\b.{0,15}(is|as|to|=|:|was)\b",
        r"\b(add|set|put|make)\b.{0,20}\b(name|specialty|location|product|sentiment|date|notes)\b",
    ]
    for pattern in field_with_value_patterns:
        if re.search(pattern, msg):
            return "edit"

    # Log — meeting description
    if any(t in msg for t in [
        "i met", "i visited", "i talked", "i spoke", "i had a meeting",
        "met with", "visited dr", "today i", "yesterday i",
        "this morning", "this afternoon", "meeting with dr",
        "call with dr", "spoke with dr", "discussed with dr",
        "interaction with", "had a call", "had a chat"
    ]):
        return "log"

    # Summarize
    if any(t in msg for t in [
        "summarize", "summary", "generate a report", "write a report",
        "create a summary", "create a report", "give me a summary",
        "write up", "report for my manager"
    ]):
        return "summarize"

    # Follow-up
    if any(t in msg for t in [
        "follow up", "follow-up", "followup", "next steps",
        "what should i do", "recommend", "plan my",
        "action items", "next action", "what to do next",
        "suggestions for follow"
    ]):
        return "followup"

    return "insights"


# ─────────────────────────────────────────────
# TOOL 1: Log Interaction
# ─────────────────────────────────────────────
@tool
def log_interaction(natural_language_input: str) -> str:
    """
    Extract structured HCP interaction data from a natural language description
    provided by the field representative. Uses the LLM for entity extraction and
    summarization to populate the CRM form automatically.

    Use when the user describes a new meeting or visit with an HCP.
    """
    prompt = f"""You are a CRM data extractor. Today is {today_str()}.
Extract interaction data from the field rep's input and return ONLY a JSON object:
{{
  "hcp_name": "Full name",
  "hcp_specialty": "Medical specialty",
  "interaction_date": "YYYY-MM-DD (use today={today_str()} if 'today' mentioned)",
  "interaction_type": "in_person|virtual|phone_call|email",
  "location": "Meeting location",
  "products_discussed": "Product names",
  "sentiment": "positive|negative|neutral",
  "notes": "Key discussion points",
  "brochures_shared": true or false,
  "samples_provided": true or false,
  "follow_up_required": true or false,
  "follow_up_date": "YYYY-MM-DD or null",
  "follow_up_notes": "What to follow up on"
}}
Input: {natural_language_input}
Return ONLY valid JSON, nothing else."""

    response = llm.invoke([HumanMessage(content=prompt)])
    extracted = extract_json(response.content)

    if extracted:
        name = extracted.get("hcp_name", "the HCP")
        return json.dumps({
            "message": f"Form populated with interaction details for **{name}**.",
            "form_data": extracted,
            "tool_used": "log_interaction",
            "action": "fill_form",
        })
    return json.dumps({
        "message": "Could not extract interaction data. Please describe the meeting with more details.",
        "form_data": None,
        "tool_used": "log_interaction",
        "action": None,
    })


# ─────────────────────────────────────────────
# TOOL 2: Edit Interaction
# ─────────────────────────────────────────────
@tool
def edit_interaction(edit_instruction: str, current_form_data: dict) -> str:
    """
    Update specific fields in an already-filled interaction form based on
    the user's natural language correction. Only modifies mentioned fields,
    keeping all other data intact.

    Use when the user corrects or changes existing form data.
    """
    prompt = f"""You are a CRM form editor.
Current form data:
{json.dumps(current_form_data, default=str)}

User wants to change: {edit_instruction}

Return ONLY a JSON object with ONLY the fields that need to change.
Use: sentiment=positive|negative|neutral, interaction_type=in_person|virtual|phone_call|email
Return ONLY valid JSON, nothing else."""

    response = llm.invoke([HumanMessage(content=prompt)])
    changes = extract_json(response.content)

    if changes:
        fields = ", ".join(f"**{k}**" for k in changes.keys())
        return json.dumps({
            "message": f"Updated: {fields}.",
            "form_data": changes,
            "tool_used": "edit_interaction",
            "action": "edit_form",
        })
    return json.dumps({
        "message": "Could not determine what to update. Please be more specific.",
        "form_data": None,
        "tool_used": "edit_interaction",
        "action": None,
    })


# ─────────────────────────────────────────────
# TOOL 3: Summarize Interaction
# ─────────────────────────────────────────────
@tool
def summarize_interaction(form_data: dict) -> str:
    """
    Generate a professional, concise CRM summary of the HCP interaction
    suitable for management review. Uses the LLM to produce a structured narrative.

    Use when the user asks for a summary or report of the interaction.
    """
    if not any(v for v in form_data.values() if v):
        return json.dumps({
            "message": "The form is empty. Please log an interaction first.",
            "form_data": None,
            "tool_used": "summarize_interaction",
            "action": None,
        })

    prompt = f"""Write a concise professional CRM summary (2-3 sentences) for a manager.
Third-person, past tense. Cover: who was met, what was discussed, sentiment, materials shared, follow-up.
Data: {json.dumps(form_data, default=str)}
Return ONLY the summary text."""

    response = llm.invoke([HumanMessage(content=prompt)])
    summary = response.content.strip()

    return json.dumps({
        "message": summary,
        "form_data": {"summary": summary},
        "tool_used": "summarize_interaction",
        "action": "edit_form",
    })


# ─────────────────────────────────────────────
# TOOL 4: Suggest Follow-up
# ─────────────────────────────────────────────
@tool
def suggest_followup(form_data: dict) -> str:
    """
    Analyze the interaction and suggest specific, actionable follow-up actions
    for the field representative. Acts as an AI pharmaceutical sales coach.

    Use when the user asks for follow-up recommendations or next steps.
    """
    if not any(v for v in form_data.values() if v):
        return json.dumps({
            "message": "The form is empty. Please log an interaction first.",
            "form_data": None,
            "tool_used": "suggest_followup",
            "action": None,
        })

    prompt = f"""As a pharmaceutical sales coach, give follow-up recommendations.

Format exactly like this:
1. **Recommended Action**: ...
2. **Suggested Timing**: ...
3. **Topics to Cover**: ...
4. **Materials to Prepare**: ...
5. **Success Metric**: ...

Data: {json.dumps(form_data, default=str)}"""

    response = llm.invoke([HumanMessage(content=prompt)])
    suggestions = response.content.strip()
    plain = re.sub(r'\*\*[^*]*\*\*:?\s*', '', suggestions).strip()[:400]

    return json.dumps({
        "message": suggestions,
        "form_data": {"follow_up_required": True, "follow_up_notes": plain},
        "tool_used": "suggest_followup",
        "action": "edit_form",
    })


# ─────────────────────────────────────────────
# TOOL 5: Get Interaction Insights
# ─────────────────────────────────────────────
@tool
def get_interaction_insights(query: str) -> str:
    """
    Answer general questions about pharma sales, HCP engagement strategies,
    or CRM best practices. Acts as a knowledgeable pharmaceutical advisor.

    Use for general questions not covered by the other tools.
    """
    prompt = f"""You are an expert pharmaceutical sales advisor. Answer concisely (2-3 paragraphs max).
Question: {query}"""

    response = llm.invoke([HumanMessage(content=prompt)])

    return json.dumps({
        "message": response.content.strip(),
        "form_data": None,
        "tool_used": "get_interaction_insights",
        "action": "info",
    })


# ─────────────────────────────────────────────
# Tool registry for documentation/introspection
# ─────────────────────────────────────────────
TOOLS = [
    log_interaction,
    edit_interaction,
    summarize_interaction,
    suggest_followup,
    get_interaction_insights,
]


# ─────────────────────────────────────────────
# Public API — keyword router dispatches to tools
# ─────────────────────────────────────────────
async def run_agent(
    user_message: str,
    current_form_data: Optional[Dict] = None,
    session_id: str = "default",
) -> Dict[str, Any]:
    """
    Main entry point. Classifies intent via keywords, then invokes
    the appropriate LangGraph tool with a single LLM call.
    """
    form = current_form_data or {}
    intent = classify_intent(user_message)

    # Dispatch to the correct LangGraph tool
    if intent == "log":
        raw = log_interaction.invoke({"natural_language_input": user_message})
    elif intent == "edit":
        raw = edit_interaction.invoke({"edit_instruction": user_message, "current_form_data": form})
    elif intent == "summarize":
        raw = summarize_interaction.invoke({"form_data": form})
    elif intent == "followup":
        raw = suggest_followup.invoke({"form_data": form})
    else:
        raw = get_interaction_insights.invoke({"query": user_message})

    try:
        result = json.loads(raw)
    except (json.JSONDecodeError, TypeError):
        result = {"message": str(raw), "form_data": None, "tool_used": intent, "action": None}

    return {
        "message": result.get("message", "Request processed."),
        "form_data": result.get("form_data"),
        "tool_used": result.get("tool_used"),
        "action": result.get("action"),
    }
