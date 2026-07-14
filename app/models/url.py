from app.db.base_class import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, DateTime, func, ForeignKey
from datetime import datetime


class URL(Base):
    __tablename__ = "urls"
    

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    owner_id: Mapped[int] = mapped_column(
    ForeignKey("users.id"),
    nullable=False,
    )

    original_url: Mapped[str] = mapped_column(
        String(2048)
    )

    short_code: Mapped[str] = mapped_column(
        String(20),
        unique=True
    )

    clicks: Mapped[int] = mapped_column(
        default=0
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now()
    )
