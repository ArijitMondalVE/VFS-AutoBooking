from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Boolean, ForeignKey
from uuid import UUID
from app.models.base import Base, UUIDMixin, TimestampMixin
from typing import List

class Route(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "routes"

    origin_country_id: Mapped[UUID] = mapped_column(ForeignKey("countries.id"), nullable=False)
    destination_country_id: Mapped[UUID] = mapped_column(ForeignKey("countries.id"), nullable=False)
    route_code: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    origin_country = relationship("Country", foreign_keys=[origin_country_id])
    destination_country = relationship("Country", foreign_keys=[destination_country_id])
    
    visa_categories: Mapped[List["VisaCategory"]] = relationship("VisaCategory", back_populates="route", cascade="all, delete-orphan")
    vfs_locations: Mapped[List["VFSLocation"]] = relationship("VFSLocation", back_populates="route", cascade="all, delete-orphan")
