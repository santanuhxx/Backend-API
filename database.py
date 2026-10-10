import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()
supabase_client = create_client(
    os.environ.get("SUPABASE_URL"),
    os.environ.get("SUPABASE_KEY"),
)

class StudentCreate(BaseModel):
    student_id: int
    name: str
    age: int
    major: str

@app.get("/student")
def get_students():
    try:
        response = supabase_client.table("student").select("*").execute()
        print(response.data)
        return response.data
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@app.post("/students")
def create_student(student: StudentCreate):
    try:
        student_data = {
            "student_id": student.student_id,
            "name": student.name,
            "age": student.age,
            "major": student.major,
        }

        response = supabase_client.table("student").insert(student_data).execute()
        
        print("\n=== SUPABASE WRITE LOGS ===")
        print(f"Response Object: {response}")
        print(f"Returned Data List: {response.data}")
        print("===========================\n")
        
        return {"status": "success", "data": response.data}
    except Exception as exc:
        return {"status": "error", "message": str(exc)}
