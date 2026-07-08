from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models.interaction import Interaction
from schemas import InteractionCreate, InteractionUpdate, InteractionResponse
from datetime import date

router = APIRouter(prefix="/api/interactions", tags=["interactions"])


def parse_date(date_str: str | None) -> date | None:
    if not date_str:
        return None
    try:
        return date.fromisoformat(date_str)
    except (ValueError, TypeError):
        return None


@router.get("/", response_model=List[InteractionResponse])
def list_interactions(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    return db.query(Interaction).offset(skip).limit(limit).all()


@router.get("/{interaction_id}", response_model=InteractionResponse)
def get_interaction(interaction_id: int, db: Session = Depends(get_db)):
    interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    return interaction


@router.post("/", response_model=InteractionResponse, status_code=201)
def create_interaction(data: InteractionCreate, db: Session = Depends(get_db)):
    interaction = Interaction(
        hcp_name=data.hcp_name,
        hcp_specialty=data.hcp_specialty,
        interaction_date=parse_date(data.interaction_date) or date.today(),
        interaction_type=data.interaction_type or "in_person",
        location=data.location,
        products_discussed=data.products_discussed,
        sentiment=data.sentiment or "neutral",
        notes=data.notes,
        summary=data.summary,
        brochures_shared=data.brochures_shared or False,
        samples_provided=data.samples_provided or False,
        follow_up_required=data.follow_up_required or False,
        follow_up_date=parse_date(data.follow_up_date),
        follow_up_notes=data.follow_up_notes,
    )
    db.add(interaction)
    db.commit()
    db.refresh(interaction)
    return interaction


@router.put("/{interaction_id}", response_model=InteractionResponse)
def update_interaction(
    interaction_id: int, data: InteractionUpdate, db: Session = Depends(get_db)
):
    interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        if field in ("interaction_date", "follow_up_date"):
            value = parse_date(value)
        setattr(interaction, field, value)

    db.commit()
    db.refresh(interaction)
    return interaction


@router.delete("/{interaction_id}", status_code=204)
def delete_interaction(interaction_id: int, db: Session = Depends(get_db)):
    interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    db.delete(interaction)
    db.commit()
