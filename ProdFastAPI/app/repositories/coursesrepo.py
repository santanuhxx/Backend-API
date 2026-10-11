from core.database import supabase

def get_all():
    return supabase.table("courses").select("*").execute().data 
