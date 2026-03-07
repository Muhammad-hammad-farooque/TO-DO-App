import streamlit as st
import requests
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(page_title="TODO-CLASS", page_icon="📝", layout="wide")

st.title("📝 TODO-CLASS: Task Management")

# --- Add Task Section ---
st.header("Add a New Task")
with st.form("add_task_form"):
    title = st.text_input("Title")
    description = st.text_area("Description")
    submitted = st.form_submit_button("Add Task")
    
    if submitted:
        if title:
            response = requests.post(f"{API_URL}/tasks/", json={"title": title, "description": description})
            if response.status_code == 200:
                st.success(f"Task '{title}' added!")
            else:
                st.error("Error adding task.")
        else:
            st.warning("Title is required.")

# --- Task List Section ---
st.header("Your Tasks")

def fetch_tasks():
    response = requests.get(f"{API_URL}/tasks/")
    if response.status_code == 200:
        return response.json()
    return []

tasks = fetch_tasks()

if tasks:
    df = pd.DataFrame(tasks)
    # Reorder columns for better display
    cols = ['id', 'title', 'category', 'estimated_minutes', 'is_completed', 'created_at']
    # Filter to only existing columns in the dataframe
    display_cols = [c for c in cols if c in df.columns]
    st.dataframe(df[display_cols], use_container_width=True)

    # Individual Task Management
    st.subheader("Manage Tasks")
    for task in tasks:
        col1, col2, col3, col4 = st.columns([3, 1, 1, 1])
        with col1:
            cat_tag = f"[{task.get('category', 'N/A')}]"
            time_tag = f"({task.get('estimated_minutes', 0)} min)"
            st.write(f"**{task['title']}** {cat_tag} {time_tag}")
        with col2:
            st.write("Completed" if task['is_completed'] else "Pending")
        with col3:
            if st.button("Toggle Status", key=f"comp_{task['id']}"):
                requests.patch(f"{API_URL}/tasks/{task['id']}", json={"is_completed": not task['is_completed']})
                st.rerun()
        with col4:
            if st.button("Delete", key=f"del_{task['id']}"):
                requests.delete(f"{API_URL}/tasks/{task['id']}")
                st.rerun()
else:
    st.info("No tasks yet. Add one above!")
