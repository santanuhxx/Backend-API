from fastapi import FastAPI , Body
from fastapi.responses import JSONResponse
from api.router import api_router

app = FastAPI(title="My FastAPI Application")
app.include_router(api_router)

@app.get("/student")
def get_students():
    try:
        response = supabase_client.table("student").select("*").execute()
        print(response.data)
        return response.data
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))
