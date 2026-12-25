
import streamlit as st
import database
import pandas as pd
import matplotlib.pyplot as plt

from datetime import date
from task_model import predict_category
from priority_model import predict_priority


# PAGE CONFIGURATION
st.set_page_config(
    page_title="AI Smart To-Do List",
    page_icon="📝",
    layout="wide"
)


# CUSTOM DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #F5F7FB;
}

h1 {
    color: #243B64;
    font-weight: 800;
}

h2, h3 {
    color: #344B70;
}

div.stButton > button {
    border-radius: 10px;
    background-color: #4169E1;
    color: white;
    font-weight: 600;
}

div[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
}

section[data-testid="stSidebar"] {
    background-color: #EAF0FA;
}
</style>
""", unsafe_allow_html=True)

# USER AUTHENTICATION

supabase = database.connect_db()

if "user_id" not in st.session_state:
    st.session_state["user_id"] = None

if "access_token" in st.session_state:
    try:
        user_response = supabase.auth.get_user()
        st.session_state["user_id"] = user_response.user.id
    except Exception:
        st.session_state.clear()
        st.rerun()

if st.session_state["user_id"] is None:

    st.title("📝 AI Smart To-Do List")
    st.subheader("Welcome! Please log in or create an account.")

    auth_choice = st.radio(
        "Choose an option",
        ["Login", "Sign Up"],
        horizontal=True
    )

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if auth_choice == "Sign Up":

        if st.button("Create Account"):
            try:
                response = supabase.auth.sign_up({
                    "email": email,
                    "password": password,
                    "options": {
                    "email_redirect_to": "http://localhost:8501"
                 }
            })

                if response.session:
                    st.session_state["access_token"] = response.session.access_token
                    st.session_state["refresh_token"] = response.session.refresh_token
                    st.session_state["user_id"] = response.user.id
                    st.success("Account created successfully!")
                    st.rerun()
                else:
                    st.success("Account created! Please verify your email, then log in.")

            except Exception as e:
                st.error(f"Sign-up failed: {e}")

    else:

        if st.button("Login"):
            try:
                response = supabase.auth.sign_in_with_password({
                    "email": email,
                    "password": password
                })

                st.session_state["access_token"] = response.session.access_token
                st.session_state["refresh_token"] = response.session.refresh_token
                st.session_state["user_id"] = response.user.id

                st.success("Login successful!")
                st.rerun()

            except Exception as e:
                st.error(f"Login failed: {e}")

    st.stop()

# LOGOUT

if st.sidebar.button("🚪 Logout"):
    try:
        supabase.auth.sign_out()
    except Exception:
        pass

    st.session_state.pop("access_token", None)
    st.session_state.pop("refresh_token", None)
    st.session_state.pop("user_id", None)

    st.rerun()

# DATABASE
database.create_table()
tasks = database.get_tasks(st.session_state["user_id"])

df = pd.DataFrame(
    tasks,
    columns=[
        "ID",
        "Task",
        "Completed",
        "Category",
        "Priority",
        "Deadline"
    ]
)


# SIDEBAR NAVIGATION
st.sidebar.title("📝 Task Manager")
st.sidebar.write("Your personal AI productivity assistant")

page = st.sidebar.radio(
    "Navigation",
    ["🏠 Home", "📋 My Tasks", "📊 Analytics"]
)

st.sidebar.divider()
st.sidebar.caption("Powered by Python and Machine Learning")


# COMMON STATISTICS
total = len(df)

completed_count = (
    int(df["Completed"].fillna(0).sum())
    if total > 0 else 0
)

pending = total - completed_count

completion_rate = (
    completed_count / total * 100
    if total > 0 else 0
)


# HOME PAGE
if page == "🏠 Home":

    st.title("Welcome to AI Smart To-Do List! 👋")
    st.write("Organize your day and work smarter with AI.")

    st.divider()

    # ADD TASK
    st.subheader("➕ Add a New Task")

    with st.form("add_task_form"):

        new_task = st.text_input("Enter your task")

        deadline = st.date_input(
            "Select deadline",
            value=date.today()
        )

        submitted = st.form_submit_button("Add Task")

        if submitted:

            if new_task.strip():

                category = predict_category(new_task.strip())
                priority = predict_priority(new_task.strip())

                database.add_task(
                    new_task.strip(),
                    category,
                    priority,
                    str(deadline),
                     st.session_state["user_id"]
                )

                st.success("Task added successfully!")
                st.rerun()

            else:
                st.warning("Please enter a task.")

    st.divider()

    # QUICK STATISTICS
    st.subheader("📈 Your Productivity")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tasks", total)
    col2.metric("Completed", completed_count)
    col3.metric("Pending", pending)

    st.progress(completion_rate / 100)

    st.caption(
        f"You have completed {completion_rate:.1f}% of your tasks."
    )

    st.divider()

    # SMART SUGGESTIONS
    st.subheader("💡 Smart Task Suggestions")

    if not df.empty:

        pending_tasks = [
            task for task in tasks if task[2] == 0
        ]

        priority_order = {
            "High": 1,
            "Medium": 2,
            "Low": 3
        }

        pending_tasks.sort(
            key=lambda task: (
                priority_order.get(task[4], 4),
                task[5] or "9999-12-31"
            )
        )

        if pending_tasks:

            st.write("Your top tasks to focus on:")

            for task in pending_tasks[:3]:

                st.info(
                    f"📌 {task[1]} | "
                    f"Priority: {task[4]} | "
                    f"Deadline: {task[5] or 'Not set'}"
                )

        else:
            st.success("🎉 All your tasks are completed!")

    else:
        st.info("Add your first task to get started!")


# MY TASKS PAGE
elif page == "📋 My Tasks":

    st.title("📋 My Tasks")
    st.write("Manage all your tasks here.")

    # SEARCH TASKS
    search_query = st.text_input(
        "🔍 Search Tasks",
        placeholder="Search by task name..."
    )

    # FILTER OPTIONS
    filter_col1, filter_col2, filter_col3 = st.columns(3)

    with filter_col1:
        status_filter = st.selectbox(
            "Filter by Status",
            ["All", "Pending", "Completed"]
        )

    with filter_col2:
        priority_filter = st.selectbox(
            "Filter by Priority",
            ["All", "High", "Medium", "Low"]
        )

    with filter_col3:
        category_options = ["All"] + sorted(
            df["Category"].dropna().unique().tolist()
        )

        category_filter = st.selectbox(
            "Filter by Category",
            category_options
        )

    # CREATE FILTERED DATAFRAME
    filtered_df = df[
        df["Task"].str.contains(
            search_query,
            case=False,
            na=False
        )
    ]

    # STATUS FILTER
    if status_filter == "Pending":
        filtered_df = filtered_df[
            filtered_df["Completed"] == 0
        ]

    elif status_filter == "Completed":
        filtered_df = filtered_df[
            filtered_df["Completed"] == 1
        ]

    # PRIORITY FILTER
    if priority_filter != "All":
        filtered_df = filtered_df[
            filtered_df["Priority"] == priority_filter
        ]

    # CATEGORY FILTER
    if category_filter != "All":
        filtered_df = filtered_df[
            filtered_df["Category"] == category_filter
        ]

     # SORT TASKS
    sort_option = st.selectbox(
        "📊 Sort Tasks By",
        [
            "Default Order",
            "Highest Priority First",
            "Lowest Priority First",
            "Earliest Deadline First",
            "Latest Deadline First"
        ]
    )

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    if sort_option == "Highest Priority First":

        filtered_df = filtered_df.assign(
            sort_order=filtered_df["Priority"].map(priority_order)
        ).sort_values("sort_order").drop(columns="sort_order")

    elif sort_option == "Lowest Priority First":

        filtered_df = filtered_df.assign(
            sort_order=filtered_df["Priority"].map(priority_order)
        ).sort_values("sort_order", ascending=False).drop(columns="sort_order")

    elif sort_option == "Earliest Deadline First":

        filtered_df = filtered_df.sort_values(
            by="Deadline",
            ascending=True,
            na_position="last"
        )

    elif sort_option == "Latest Deadline First":

        filtered_df = filtered_df.sort_values(
            by="Deadline",
            ascending=False,
            na_position="last"
        )   

    # DISPLAY TASKS
    if filtered_df.empty:

        st.info("No matching tasks found.")

    else:

        st.caption(f"Showing {len(filtered_df)} task(s).")

        for _, item in filtered_df.iterrows():

            task_id = int(item["ID"])
            task_name = str(item["Task"])
            completed = int(item["Completed"] or 0)
            category = item["Category"]
            priority = item["Priority"]
            task_deadline = item["Deadline"]

            col1, col2, col3 = st.columns([4, 1, 1])

            with col1:

                if completed:
                    st.write(f"✅ ~~{task_name}~~")
                else:
                    st.write(f"⬜ {task_name}")

                st.caption(f"Category: {category}")

                if priority == "High":
                    st.error("🔴 High Priority")

                elif priority == "Medium":
                    st.warning("🟡 Medium Priority")

                else:
                    st.success("🟢 Low Priority")

                st.caption(
                    f"Deadline: {task_deadline or 'Not set'}"
                )

                if (
                    not completed
                    and isinstance(task_deadline, str)
                    and task_deadline.strip()
                ):

                    due_date = date.fromisoformat(task_deadline)

                    if due_date < date.today():
                        st.error("Overdue!")

                    elif due_date == date.today():
                        st.warning("Due today!")

            with col2:

                if completed == 0:

                    if st.button(
                        "Complete",
                        key=f"done_{task_id}"
                    ):

                        database.update_task(task_id, 1, st.session_state["user_id"])
                        st.rerun()

                else:

                    if st.button(
                        "Undo",
                        key=f"undo_{task_id}"
                    ):

                        database.update_task(task_id, 0, st.session_state["user_id"])
                        st.rerun()

            with col3:

                if st.button(
                    "Delete",
                    key=f"delete_{task_id}"
                ):

                    database.delete_task(task_id, st.session_state["user_id"])
                    st.rerun()

            with st.expander(f"✏️ Edit: {task_name}"):

                updated_name = st.text_input(
                    "Update task name",
                    value=task_name,
                    key=f"edit_{task_id}"
                )

                if st.button(
                    "Save Changes",
                    key=f"save_{task_id}"
                ):

                    if updated_name.strip():

                        database.edit_task(
                            task_id,
                            updated_name.strip(),
                            st.session_state["user_id"]
                        )

                        st.success("Task updated!")
                        st.rerun()

                    else:
                        st.warning("Task name cannot be empty.")

            st.divider()


# ANALYTICS PAGE
elif page == "📊 Analytics":

    st.title("📊 Productivity Analytics")
    st.write("Understand your productivity through data.")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tasks", total)
    col2.metric("Completed", completed_count)
    col3.metric("Pending", pending)

    st.subheader("Overall Completion")

    st.progress(completion_rate / 100)

    st.write(f"Completion Rate: {completion_rate:.1f}%")

    if not df.empty:

        st.divider()

        # CATEGORY CHART
        st.subheader("Tasks by Category")

        category_counts = df["Category"].value_counts()

        fig1, ax1 = plt.subplots()

        category_counts.plot(
            kind="bar",
            ax=ax1,
            title="Category-wise Tasks"
        )

        ax1.set_xlabel("Category")
        ax1.set_ylabel("Number of Tasks")

        st.pyplot(fig1)
        plt.close(fig1)

        # PRIORITY CHART
        st.subheader("Tasks by Priority")

        priority_counts = df["Priority"].value_counts()

        fig2, ax2 = plt.subplots()

        priority_counts.plot(
            kind="pie",
            autopct="%1.1f%%",
            ax=ax2,
            title="Priority Distribution"
        )

        ax2.set_ylabel("")

        st.pyplot(fig2)
        plt.close(fig2)

        # COMPLETION CHART
        st.subheader("Completed vs Pending")

        status_counts = pd.Series({
            "Completed": completed_count,
            "Pending": pending
        })

        fig3, ax3 = plt.subplots()

        status_counts.plot(
            kind="bar",
            ax=ax3,
            title="Task Completion Status"
        )

        ax3.set_ylabel("Number of Tasks")

        st.pyplot(fig3)
        plt.close(fig3)

    else:

        st.info("Add some tasks to see your analytics.")
