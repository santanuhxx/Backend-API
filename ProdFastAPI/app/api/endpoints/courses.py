from fastapi import APIRouter, Depends, HTTPException, status   
from app.schemas import StudentCreate, StudentUpdate, StudentResponse
router = APIRouter(prefix="/students", tags=["Students"])


@router.get("/", status_code=status.HTTP_200_OK)
def get_courses():
    return {"message": "Get all courses"}

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_course(course: CourseCreate):
    return {"message": "Create a new course", "course": course}