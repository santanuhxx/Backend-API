from pydantic import BaseModel, Field   

class StudentCreate(BaseModel):
    student_id: int = Field(..., description="The unique ID of the student")
    name: str = Field(..., description="The name of the student")
    age: int = Field(..., description="The age of the student")
    major: str = Field(..., description="The major of the student") 

class StudentUpdate(BaseModel):
    name: str = Field(..., description="The name of the student")
    age: int = Field(..., description="The age of the student")
    major: str = Field(..., description="The major of the student")