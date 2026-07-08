from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date, datetime


class InteractionFormData(BaseModel):
    hcp_name: Optional[str] = None
    hcp_specialty: Optional[str] = None
    interaction_date: Optional[str] = None
    interaction_type: Optional[str] = None
    location: Optional[str] = None
    products_discussed: Optional[str] = None
    sentiment: Optional[str] = None
    notes: Optional[str] = None
    summary: Optional[str] = None
    brochures_shared: Optional[bool] = False
    samples_provided: Optional[bool] = False
    follow_up_required: Optional[bool] = False
    follow_up_date: Optional[str] = None
    follow_up_notes: Optional[str] = None


class InteractionCreate(InteractionFormData):
    hcp_name: str
    interaction_date: str


class InteractionUpdate(InteractionFormData):
    pass


class InteractionResponse(BaseModel):
    id: int
    hcp_name: str
    hcp_specialty: Optional[str] = None
    interaction_date: Optional[date] = None
    interaction_type: Optional[str] = None
    location: Optional[str] = None
    products_discussed: Optional[str] = None
    sentiment: Optional[str] = None
    notes: Optional[str] = None
    summary: Optional[str] = None
    brochures_shared: bool = False
    samples_provided: bool = False
    follow_up_required: bool = False
    follow_up_date: Optional[date] = None
    follow_up_notes: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ChatMessage(BaseModel):
    role: str  # "user" | "assistant"
    content: str


class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = "default"
    current_form_data: Optional[InteractionFormData] = None


class ChatResponse(BaseModel):
    message: str
    form_data: Optional[InteractionFormData] = None
    tool_used: Optional[str] = None
    action: Optional[str] = None  # "fill_form" | "edit_form" | "save" | "info"
