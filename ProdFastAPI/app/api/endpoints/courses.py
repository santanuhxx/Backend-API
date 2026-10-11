from fastapi import APIRouter, status
from repositories.coursesrepo import get_all
from services import courseservices
router = APIRouter(prefix="/students", tags=["Students"])


@router.get("/", status_code=status.HTTP_200_OK)
def get_courses():
    return courseservices.get_courses()
