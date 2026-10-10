import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from supabase import create_client
from dotenv import load_dotenv
from pydantic import BaseModel , Field

load_dotenv()

app = FastAPI()
supabase_client = create_client(
    os.environ.get("SUPABASE_URL"),
    os.environ.get("SUPABASE_KEY"),
)

class StudentCreate(BaseModel):
    student_id: int =Field(..., description="The unique ID of the student")
    name: str =Field(..., description="The name of the student")
    age: int =Field(..., description="The age of the student")
    major: str =Field(..., description="The major of the student")

@app.get("/student")
def get_students():
    try:
        response = supabase_client.table("student").select("*").execute()
        print(response.data)
        return response.data
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@app.post("/students", status_code=201)
def create_student(student: StudentCreate):
    try:
        student_data = {
            "student_id": student.student_id,
            "name": student.name,
            "age": student.age,
            "major": student.major,
        }

        response = (
            supabase_client
            .table("student")
            .insert(student_data)
            .execute()
        )

        print("INSERT RESPONSE:", response.data)

        if not response.data:
            raise HTTPException(
                status_code=500,
                detail="Insert returned no data"
            )

        return {
            "status": "success",
            "data": response.data
        }

    except HTTPException:
        raise

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=str(exc)
        )

@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentCreate):
    try:
        student_data = {
            "name": student.name,
            "age": student.age,
            "major": student.major,
        }

        response = supabase_client.table("student").update(student_data).eq("student_id", student_id).execute()
        
        print("\n=== SUPABASE UPDATE LOGS ===")
        print(f"Response Object: {response}")
        print(f"Returned Data List: {response.data}")
        print("===========================\n")
        
        return {"status": "success", "data": response.data}
    except Exception as exc:
        return {"status": "error", "message": str(exc)} 

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    try:
        response = (
            supabase_client
            .table("student")
            .delete()
            .eq("student_id", student_id)
            .select("student_id")
            .execute()
        )

        print("DELETE RESPONSE:", response.data)

        return {
            "status": "success" if response.data else "no_row_deleted",
            "deleted": response.data
        }

    except Exception as exc:
        print("DELETE ERROR:", repr(exc))
        raise HTTPException(status_code=500, detail=str(exc))