from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Boolean, ForeignKey
from uuid import UUID
from app.models.base import Base, UUIDMixin

class VFSLocation(Base, UUIDMixin):
    __tablename__ = "vfs_locations"

    route_id: Mapped[UUID] = mapped_column(ForeignKey("routes.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    city: Mapped[str] = mapped_column(String(255), nullable=True)
    address: Mapped[str] = mapped_column(String(1024), nullable=True)
    active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    route = relationship("Route", back_populates="vfs_locations")
