from fastapi import APIRouter, status
from schemas.student import StudentCreate
router = APIRouter(prefix="/students", tags=["Students"])


@router.get("/", status_code=status.HTTP_200_OK)
def get_students():
    return {"message": "Get all students"}

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate):
    return {"message": "Create a new student", "student": student}