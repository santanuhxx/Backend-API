from fastapi import APIRouter, status , Depends
from ProdFastAPI.app.dependencies.db import get_db
from repositories.coursesrepo import get_all
router = APIRouter(prefix="/courses", tags=["Courses"])


@router.get("/", status_code=status.HTTP_200_OK)
def get_courses(db = Depends(get_db)):
    return {"message": "Get all courses", "courses": get_all(db=db)}
