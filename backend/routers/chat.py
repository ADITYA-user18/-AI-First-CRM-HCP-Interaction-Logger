from fastapi import APIRouter
from schemas import ChatRequest, ChatResponse
from agent.hcp_agent import run_agent

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Main chat endpoint. Receives user message, runs LangGraph agent,
    returns AI response + optional form data updates.
    """
    current_form = None
    if request.current_form_data:
        current_form = request.current_form_data.model_dump(exclude_none=True)

    result = await run_agent(
        user_message=request.message,
        current_form_data=current_form,
        session_id=request.session_id or "default",
    )

    return ChatResponse(
        message=result["message"],
        form_data=result.get("form_data"),
        tool_used=result.get("tool_used"),
        action=result.get("action"),
    )
