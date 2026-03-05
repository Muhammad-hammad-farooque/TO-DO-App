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
    cols = ['id', 'title', 'is_completed', 'created_at']
    st.dataframe(df[cols], use_container_width=True)

    # Individual Task Management
    st.subheader("Manage Tasks")
    for task in tasks:
        col1, col2, col3 = st.columns([3, 1, 1])
        with col1:
            st.write(f"**{task['title']}**")
        with col2:
            if st.button("Complete" if not task['is_completed'] else "Incomplete", key=f"comp_{task['id']}"):
                requests.patch(f"{API_URL}/tasks/{task['id']}", json={"is_completed": not task['is_completed']})
                st.rerun()
        with col3:
            if st.button("Delete", key=f"del_{task['id']}"):
                requests.delete(f"{API_URL}/tasks/{task['id']}")
                st.rerun()
else:
    st.info("No tasks yet. Add one above!")
