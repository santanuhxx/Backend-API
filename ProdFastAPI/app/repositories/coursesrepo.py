from ProdFastAPI.app.dependencies.db import get_db
from core.database import supabase
from dependencies.db import get_db

def get_all(db =get_db()):
    return db.table("courses").select("*").execute().data 

def get_by_id(course_id: int, db = get_db()):
    return db.table("courses").select("*").eq("id", course_id).execute().data   

def create_course(course: dict, db = get_db()):
    return db.table("courses").insert(course).execute().data
