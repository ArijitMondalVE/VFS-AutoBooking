from fastapi import APIRouter

api_router = APIRouter()

from app.api.routes import auth, users, countries, routes, visa_categories, locations, applicants, booking_groups, booking_jobs, interventions
from app.api import websockets

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(countries.router, prefix="/countries", tags=["countries"])
api_router.include_router(routes.router, prefix="/routes", tags=["routes"])
api_router.include_router(visa_categories.router, prefix="/visa-categories", tags=["visa_categories"])
api_router.include_router(locations.router, prefix="/vfs-locations", tags=["vfs_locations"])
api_router.include_router(applicants.router, prefix="/applicants", tags=["applicants"])
api_router.include_router(booking_groups.router, prefix="/booking-groups", tags=["booking_groups"])
api_router.include_router(booking_jobs.router, prefix="/booking-jobs", tags=["booking_jobs"])
api_router.include_router(interventions.router, prefix="/interventions", tags=["interventions"])
api_router.include_router(websockets.router, prefix="/ws", tags=["websockets"])
