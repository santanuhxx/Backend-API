import logging

from ProdFastAPI.app.dependencies.db import get_db
from core.database import supabase
from dependencies.db import get_db

logging.basicConfig(level=logging.INFO)
logging.getLogger().addHandler(logging.FileHandler("app.log"))
logging.getLogger().addHandler(logging.StreamHandler())

def get_all(db =get_db()):
    logging.info("Fetching all courses")
    return db.table("courses").select("*").execute().data 

def get_by_id(course_id: int, db = get_db()):
    logging.info(f"Fetching course with ID: {course_id}")
    return db.table("courses").select("*").eq("id", course_id).execute().data   

def create_course(course: dict, db = get_db()):
    logging.info(f"Creating course: {course}")
    return db.table("courses").insert(course).execute().data
