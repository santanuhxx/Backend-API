from fastapi import APIRouter, status
from repositories.coursesrepo import get_all
router = APIRouter(prefix="/students", tags=["Students"])


@router.get("/", status_code=status.HTTP_200_OK)
def get_courses():
    return {"message": "Get all courses", "courses": get_all()}
