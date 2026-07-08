from sqlalchemy import Column, Integer, String, Text, Date, DateTime, Boolean, Enum
from sqlalchemy.sql import func
from database import Base
import enum


class SentimentEnum(str, enum.Enum):
    positive = "positive"
    negative = "negative"
    neutral = "neutral"


class InteractionTypeEnum(str, enum.Enum):
    in_person = "in_person"
    virtual = "virtual"
    phone_call = "phone_call"
    email = "email"


class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    hcp_name = Column(String(255), nullable=False)
    hcp_specialty = Column(String(255), nullable=True)
    interaction_date = Column(Date, nullable=False)
    interaction_type = Column(
        String(50), default="in_person", nullable=False
    )
    location = Column(String(500), nullable=True)
    products_discussed = Column(Text, nullable=True)
    sentiment = Column(String(50), default="neutral", nullable=False)
    notes = Column(Text, nullable=True)
    summary = Column(Text, nullable=True)
    brochures_shared = Column(Boolean, default=False)
    samples_provided = Column(Boolean, default=False)
    follow_up_required = Column(Boolean, default=False)
    follow_up_date = Column(Date, nullable=True)
    follow_up_notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )
