from app.models.base import Base
from app.models.enums import *
from app.models.user import User
from app.models.country import Country
from app.models.route import Route
from app.models.visa_category import VisaCategory
from app.models.vfs_location import VFSLocation
from app.models.applicant import Applicant
from app.models.booking_group import BookingGroup
from app.models.appointment_slot import AppointmentSlot
from app.models.booking_job import BookingJob
from app.models.intervention import Intervention

# Ensure all models are imported so SQLAlchemy can resolve relationships
__all__ = [
    "Base",
    "User",
    "Country",
    "Route",
    "VisaCategory",
    "VFSLocation",
    "Applicant",
    "BookingGroup",
    "AppointmentSlot",
    "BookingJob",
    "Intervention"
]
