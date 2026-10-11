from core.database import supabase

def get_students():
    try:
        response = supabase.table("student").select("*").execute()
        return response.data
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))