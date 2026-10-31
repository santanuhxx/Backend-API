from schemas.course import StudentCreate, StudentUpdate
from services import studentservices
from repositories.studentrepo import get_students
from dependencies import course_dependency
from fastapi import APIRouter, Depends, HTTPException, status
router = APIRouter(prefix="/students", tags=["Students"])

@router.get("/", status_code=status.HTTP_200_OK)
def get_students():
    return {"message": "Get all students"}  

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate):
    return {"message": "Create a new student", "student": student}