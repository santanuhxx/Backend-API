from fastapi import APIRouter, Depends, HTTPException, status

from api.endpoints import students, courses

api_router = APIRouter(prefix="/api", tags=["API"])
api_router.include_router(students.router)
api_router.include_router(courses.router)