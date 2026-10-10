from fastapi import APIRouter, Depends, HTTPException, status   

router = APIRouter(prefix="/courses", tags=["Courses"])


@router.get("/", status_code=status.HTTP_200_OK)
def get_courses():
    return {"message": "Get all courses"}