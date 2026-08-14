from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Boolean, ForeignKey
from uuid import UUID
from app.models.base import Base, UUIDMixin

class VisaCategory(Base, UUIDMixin):
    __tablename__ = "visa_categories"

    route_id: Mapped[UUID] = mapped_column(ForeignKey("routes.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(String(1024), nullable=True)
    active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    route = relationship("Route", back_populates="visa_categories")
