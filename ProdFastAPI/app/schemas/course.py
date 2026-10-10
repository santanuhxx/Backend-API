from pydantic import BaseModel, Field   

class CourseCreate(BaseModel):
    course_id: int = Field(..., description="The unique ID of the course")
    name: str = Field(..., description="The name of the course")
    credits: int = Field(..., description="The number of credits for the course")

class CourseUpdate(BaseModel):
    name: str = Field(..., description="The name of the course")
    credits: int = Field(..., description="The number of credits for the course")