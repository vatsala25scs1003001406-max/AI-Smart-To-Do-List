
import streamlit as st
from supabase import create_client

def connect_db():
    url = st.secrets["SUPABASE_URL"]
    key = st.secrets["SUPABASE_PUBLISHABLE_KEY"]

    supabase = create_client(url, key)

    if "access_token" in st.session_state:
        supabase.auth.set_session(
            st.session_state["access_token"],
            st.session_state["refresh_token"]
        )

    return supabase


def create_table():
    # The tasks table has already been created in Supabase.
    pass


def add_task(task, category, priority, deadline, user_id):
    supabase = connect_db()

    supabase.table("tasks").insert({
        "task": task,
        "category": category,
        "priority": priority,
        "deadline": deadline,
        "user_id": user_id
    }).execute()


def get_tasks(user_id):
    supabase = connect_db()

    response = (
        supabase.table("tasks")
        .select("*")
        .eq("user_id", user_id)
        .order("id")
        .execute()
    )

    return [
        (
            row["id"],
            row["task"],
            int(row["completed"]),
            row["category"],
            row["priority"],
            row["deadline"]
        )
        for row in response.data
    ]


def update_task(task_id, status, user_id):
    supabase = connect_db()

    supabase.table("tasks").update({
        "completed": bool(status)
    }).eq("id", task_id).eq("user_id", user_id).execute()


def delete_task(task_id, user_id):
    supabase = connect_db()

    supabase.table("tasks").delete().eq(
        "id", task_id
    ).eq("user_id", user_id).execute()


def edit_task(task_id, new_task, user_id):
    supabase = connect_db()

    supabase.table("tasks").update({
        "task": new_task
    }).eq("id", task_id).eq("user_id", user_id).execute()
