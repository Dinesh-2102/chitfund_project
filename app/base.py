from sqlalchemy import Column, DateTime
from datetime import datetime
from .database import Base

class TimestampMixin:
    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    deleted_at = Column(
        DateTime,
        nullable=True
    )