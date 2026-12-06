"""Streamlit interface for the To-Do List assignment."""

from datetime import datetime
from html import escape

import streamlit as st

from todo_list import load_tasks, save_tasks


st.set_page_config(
    page_title="My tasks",
    page_icon="✓",
    layout="wide",
)

st.markdown(
    """
    <style>
      :root {
        color-scheme: light;
        --ink: #20352f;
        --muted: #71817a;
        --line: #e4ebe6;
        --surface: #fff;
        --background: #f5f7f5;
        --green: #2e7158;
        --green-dark: #245b47;
        --green-pale: #e8f3ed;
        --gold: #a47d3e;
        font-family: "Segoe UI", "Helvetica Neue", sans-serif;
      }

      [data-testid="stAppViewContainer"] {
        color: var(--ink);
        background:
          radial-gradient(ellipse at 86% 0%, rgba(221, 237, 226, .54), transparent 34rem),
          var(--background);
        font-family: "Segoe UI", "Helvetica Neue", sans-serif;
      }
      [data-testid="stMain"] { background: transparent; }
      [data-testid="stHeader"],
      [data-testid="stToolbar"],
      [data-testid="stDeployButton"],
      #MainMenu,
      footer { display: none !important; }
      .block-container {
        max-width: 1040px !important;
        padding: 38px 0 40px !important;
      }
      [data-testid="stHorizontalBlock"] { gap: 14px; }
      [data-testid="stMarkdownContainer"] { color: var(--ink); }
      [data-testid="stMarkdownContainer"] p { margin: 0; }

      .st-key-page_header { margin-bottom: 30px; }
      .eyebrow {
        margin: 0 0 10px !important;
        color: var(--green);
        font-size: .72rem;
        font-weight: 750;
        letter-spacing: .14em;
        text-transform: uppercase;
      }
      .page-title {
        margin: 0 0 8px !important;
        padding: 0 !important;
        color: var(--ink);
        font-size: clamp(2.1rem, 5vw, 3rem);
        font-weight: 750;
        letter-spacing: -.055em;
        line-height: 1.08;
      }
      .page-subtitle {
        max-width: 520px;
        color: var(--muted);
        font-size: 1rem;
        line-height: 1.6;
      }
      .date-card {
        min-width: 142px;
        padding: 13px 17px;
        border: 1px solid rgba(46, 113, 88, .1);
        border-radius: 14px;
        background: rgba(255, 255, 255, .72);
        text-align: right;
      }
      .date-card span,
      .date-card strong { display: block; }
      .date-card span {
        margin-bottom: 4px;
        color: var(--muted);
        font-size: .74rem;
      }
      .date-card strong { font-size: .9rem; font-weight: 650; }

      .st-key-summary_grid { margin-bottom: 20px; }
      .summary-card {
        min-height: 113px;
        padding: 19px 21px;
        border: 1px solid var(--line);
        border-radius: 16px;
        background: var(--surface);
        box-shadow: 0 5px 16px rgba(32, 53, 47, .025);
      }
      .summary-label {
        display: block;
        margin-bottom: 8px;
        color: var(--muted);
        font-size: .81rem;
      }
      .summary-value {
        display: block;
        color: var(--ink);
        font-size: 1.8rem;
        font-weight: 700;
        letter-spacing: -.045em;
        line-height: 1;
      }
      .summary-card.active .summary-value { color: var(--green); }
      .summary-card.completed .summary-value { color: var(--gold); }

      .st-key-add_panel,
      .st-key-tasks_panel {
        border: 1px solid var(--line);
        border-radius: 18px;
        background: var(--surface);
        box-shadow: 0 16px 42px rgba(32, 53, 47, .06);
      }
      .st-key-add_panel {
        margin-bottom: 4px;
        padding: 23px 25px 14px;
      }
      .st-key-add_panel [data-testid="stVerticalBlock"] { gap: .55rem; }
      .panel-label {
        margin-bottom: 12px !important;
        color: var(--ink);
        font-size: .94rem;
        font-weight: 700;
      }
      [data-testid="stForm"] {
        padding: 0 !important;
        border: 0 !important;
        background: transparent !important;
      }
      [data-testid="stTextInput"] input {
        height: 46px;
        border: 1px solid #dfe7e1;
        border-radius: 10px;
        background: #fbfcfb;
        color: var(--ink);
        font-family: inherit;
      }
      [data-testid="stTextInput"] input:focus {
        border-color: #86ad99;
        box-shadow: 0 0 0 3px rgba(46, 113, 88, .08);
      }
      [data-testid="stTextInput"] input::placeholder { color: #9aa8a0; }
      [data-testid^="stBaseButton-primary"] {
        min-height: 44px;
        border: 0;
        border-radius: 10px;
        background: var(--green);
        color: #fff;
        font-size: .88rem;
        font-weight: 650;
      }
      [data-testid^="stBaseButton-primary"] [data-testid="stMarkdownContainer"],
      [data-testid^="stBaseButton-primary"] [data-testid="stMarkdownContainer"] p {
        color: #fff !important;
      }
      [data-testid^="stBaseButton-primary"]:hover {
        border-color: var(--green-dark);
        background: var(--green-dark);
        color: #fff;
      }
      [data-testid^="stBaseButton-secondary"] {
        min-height: 36px;
        border: 1px solid var(--line);
        border-radius: 8px;
        background: #fff;
        color: var(--ink);
        font-size: .8rem;
        font-weight: 600;
      }
      [data-testid^="stBaseButton-secondary"]:hover {
        border-color: var(--line);
        background: #f6f8f6;
        color: var(--ink);
      }
      .helper {
        margin-top: 9px !important;
        color: var(--muted);
        font-size: .78rem;
      }

      .st-key-tasks_panel {
        gap: 0;
        padding: 24px 25px 0;
      }
      .st-key-tasks_panel [data-testid="stTextInput"] input { height: 38px; }
      .tasks-heading h2 {
        margin: 0 0 5px;
        padding: 0 !important;
        color: var(--ink);
        font-size: 1.12rem;
        font-weight: 700;
        letter-spacing: -.02em;
      }
      .tasks-heading p {
        color: var(--muted);
        font-size: .82rem;
      }
      .search-label {
        display: block;
        margin-bottom: 6px;
        color: var(--muted);
        font-size: .74rem;
        font-weight: 600;
      }
      .st-key-task_filters {
        margin-top: 5px;
        padding-bottom: 15px;
        border-bottom: 1px solid var(--line);
      }
      .st-key-task_filters [data-testid="stHorizontalBlock"] { gap: 5px; }
      .st-key-filter_all,
      .st-key-filter_todo,
      .st-key-filter_completed { padding-top: 3px; }
      .st-key-filter_all [data-testid^="stBaseButton"],
      .st-key-filter_todo [data-testid^="stBaseButton"],
      .st-key-filter_completed [data-testid^="stBaseButton"] {
        min-height: 34px;
        padding: 0 7px;
        border: 1px solid transparent;
        border-radius: 8px;
        background: transparent;
        color: var(--muted);
        font-size: .8rem;
        font-weight: 600;
        white-space: nowrap;
      }
      .st-key-filter_all [data-testid^="stBaseButton"]:hover,
      .st-key-filter_todo [data-testid^="stBaseButton"]:hover,
      .st-key-filter_completed [data-testid^="stBaseButton"]:hover {
        background: #f5f8f5;
        color: var(--ink);
      }
      .st-key-filter_all [data-testid^="stBaseButton-primary"],
      .st-key-filter_todo [data-testid^="stBaseButton-primary"],
      .st-key-filter_completed [data-testid^="stBaseButton-primary"] {
        border-color: #dcebe1;
        background: var(--green-pale);
        color: var(--green-dark);
      }
      .st-key-filter_all [data-testid^="stBaseButton"],
      .st-key-filter_todo [data-testid^="stBaseButton"],
      .st-key-filter_completed [data-testid^="stBaseButton"] {
        width: auto !important;
        min-width: 0;
      }
      .st-key-filter_all [data-testid^="stBaseButton"] [data-testid="stMarkdownContainer"],
      .st-key-filter_all [data-testid^="stBaseButton"] [data-testid="stMarkdownContainer"] p,
      .st-key-filter_todo [data-testid^="stBaseButton"] [data-testid="stMarkdownContainer"],
      .st-key-filter_todo [data-testid^="stBaseButton"] [data-testid="stMarkdownContainer"] p,
      .st-key-filter_completed [data-testid^="stBaseButton"] [data-testid="stMarkdownContainer"],
      .st-key-filter_completed [data-testid^="stBaseButton"] [data-testid="stMarkdownContainer"] p {
        color: var(--muted) !important;
      }
      .st-key-filter_all [data-testid^="stBaseButton-primary"] [data-testid="stMarkdownContainer"],
      .st-key-filter_all [data-testid^="stBaseButton-primary"] [data-testid="stMarkdownContainer"] p,
      .st-key-filter_todo [data-testid^="stBaseButton-primary"] [data-testid="stMarkdownContainer"],
      .st-key-filter_todo [data-testid^="stBaseButton-primary"] [data-testid="stMarkdownContainer"] p,
      .st-key-filter_completed [data-testid^="stBaseButton-primary"] [data-testid="stMarkdownContainer"],
      .st-key-filter_completed [data-testid^="stBaseButton-primary"] [data-testid="stMarkdownContainer"] p {
        color: var(--green-dark) !important;
      }
      [class*="st-key-task_row_"] {
        min-height: 72px;
        padding: 10px 0;
        border-bottom: 1px solid #edf1ee;
      }
      .task-title {
        overflow-wrap: anywhere;
        margin: 0 0 4px !important;
        color: var(--ink);
        font-size: .91rem;
        line-height: 1.4;
      }
      .task-title.is-completed {
        color: #94a099;
        text-decoration: line-through;
        text-decoration-color: #aab5ae;
      }
      .task-status {
        color: var(--muted);
        font-size: .72rem;
      }
      .task-status.is-completed { color: #9a7a48; }
      [class*="st-key-task_check_"] [data-testid^="stBaseButton"] {
        width: 20px;
        min-width: 20px;
        height: 20px;
        min-height: 20px;
        padding: 0;
        border: 1px solid #cad7cf;
        border-radius: 50%;
        background: #fff;
        color: var(--green);
        font-size: .75rem;
      }
      [class*="st-key-task_check_"] [data-testid^="stBaseButton-primary"] {
        border-color: var(--green);
        background: var(--green);
        color: #fff;
      }
      [class*="st-key-task_row_"] [data-testid^="stBaseButton-secondary"] {
        min-height: 34px;
        padding: 0 6px;
        border: 0;
        background: transparent;
        color: #77877e;
        font-size: .79rem;
      }
      [class*="st-key-task_row_"] [data-testid^="stBaseButton-secondary"]:hover {
        background: #f2f6f3;
        color: var(--green-dark);
      }
      .st-key-page_footer {
        padding-top: 18px;
        color: #8a9890;
        font-size: .74rem;
        text-align: center;
      }

      @media (max-width: 650px) {
        .block-container { padding: 32px 14px 30px !important; }
        .st-key-page_header { margin-bottom: 22px; }
        .st-key-add_panel { padding: 19px 17px 14px; }
        .st-key-tasks_panel { padding: 20px 17px 0; }
        .summary-card { min-height: 96px; padding: 15px 13px; }
        .summary-label { font-size: .72rem; }
        .summary-value { font-size: 1.55rem; }
      }
    </style>
    """,
    unsafe_allow_html=True,
)


def initialize_tasks():
    """Load saved tasks once per Streamlit browser session."""
    if "tasks" in st.session_state:
        return

    try:
        st.session_state.tasks = load_tasks()
    except SystemExit as error:
        st.error(str(error))
        st.stop()


def save_updated_tasks(updated_tasks):
    """Persist a proposed task list before replacing the current state."""
    try:
        save_tasks(updated_tasks)
    except OSError as error:
        st.error(f"Could not save your tasks: {error}")
        return False

    st.session_state.tasks = updated_tasks
    return True


def update_task(task_index, **changes):
    """Save a task title or completion update."""
    updated_tasks = [task.copy() for task in st.session_state.tasks]
    updated_tasks[task_index].update(changes)
    return save_updated_tasks(updated_tasks)


def add_task(title):
    """Append and save a validated task title."""
    updated_tasks = [
        *st.session_state.tasks,
        {"title": title, "completed": False},
    ]
    return save_updated_tasks(updated_tasks)


def delete_task(task_index):
    """Remove and save one task."""
    updated_tasks = [
        task
        for index, task in enumerate(st.session_state.tasks)
        if index != task_index
    ]
    return save_updated_tasks(updated_tasks)


def render_task(task_index, task):
    """Display one task and its available actions."""
    with st.container(key=f"task_row_{task_index}"):
        check_column, title_column, edit_column, delete_column = st.columns(
            [0.06, 1, 0.12, 0.12],
            vertical_alignment="center",
        )
        with check_column:
            with st.container(key=f"task_check_{task_index}"):
                check_label = "✓" if task["completed"] else ""
                if st.button(
                    check_label,
                    key=f"toggle_{task_index}",
                    type="primary" if task["completed"] else "secondary",
                    help="Mark as incomplete" if task["completed"] else "Mark as complete",
                ):
                    if update_task(task_index, completed=not task["completed"]):
                        st.rerun()
        with title_column:
            title_class = "task-title is-completed" if task["completed"] else "task-title"
            status_class = "task-status is-completed" if task["completed"] else "task-status"
            status = "Completed" if task["completed"] else "In progress"
            st.markdown(
                f'<p class="{title_class}">{escape(task["title"])}</p>'
                f'<span class="{status_class}">{status}</span>',
                unsafe_allow_html=True,
            )
        with edit_column:
            if st.button("Edit", key=f"edit_{task_index}"):
                st.session_state.editing_task_index = task_index
                st.session_state.pop(f"edit_title_{task_index}", None)
                st.rerun()
        with delete_column:
            if st.button("Delete", key=f"delete_{task_index}"):
                st.session_state.delete_task_index = task_index
                st.rerun()

        if st.session_state.get("editing_task_index") == task_index:
            with st.form(f"edit_form_{task_index}"):
                updated_title = st.text_input(
                    "Task name",
                    value=task["title"],
                    max_chars=200,
                    key=f"edit_title_{task_index}",
                )
                save_column, cancel_column = st.columns(2)
                save_clicked = save_column.form_submit_button(
                    "Save changes",
                    type="primary",
                    use_container_width=True,
                )
                cancel_clicked = cancel_column.form_submit_button(
                    "Cancel",
                    use_container_width=True,
                )

                if save_clicked:
                    updated_title = updated_title.strip()
                    if not updated_title:
                        st.warning("A task name cannot be empty.")
                    elif update_task(task_index, title=updated_title):
                        del st.session_state.editing_task_index
                        st.rerun()
                if cancel_clicked:
                    del st.session_state.editing_task_index
                    st.rerun()

        if st.session_state.get("delete_task_index") == task_index:
            st.warning(f'Delete "{task["title"]}"?')
            confirm_column, cancel_column = st.columns(2)
            if confirm_column.button(
                "Yes, delete",
                key=f"confirm_delete_{task_index}",
                type="primary",
                use_container_width=True,
            ):
                if delete_task(task_index):
                    del st.session_state.delete_task_index
                    st.session_state.pop("editing_task_index", None)
                    st.rerun()
            if cancel_column.button(
                "Keep task",
                key=f"cancel_delete_{task_index}",
                use_container_width=True,
            ):
                del st.session_state.delete_task_index
                st.rerun()


def render_filter_button(key, label, count, selected_filter):
    """Render a task filter in the compact style of the original website."""
    active = st.session_state.task_filter == selected_filter
    with st.container(key=f"filter_{key}"):
        if st.button(
            f"{label}  {count}",
            key=f"filter_button_{key}",
            type="primary" if active else "secondary",
            use_container_width=True,
        ):
            st.session_state.task_filter = selected_filter
            st.rerun()


def main():
    """Render the task dashboard and handle user actions."""
    initialize_tasks()
    tasks = st.session_state.tasks
    completed_count = sum(task["completed"] for task in tasks)
    active_count = len(tasks) - completed_count

    if "task_filter" not in st.session_state:
        st.session_state.task_filter = "All"

    with st.container(key="page_header"):
        intro_column, date_column = st.columns([4, 1], vertical_alignment="bottom")
        with intro_column:
            st.markdown(
                """
                <p class="eyebrow">A calmer way to get things done</p>
                <h1 class="page-title">My tasks</h1>
                <p class="page-subtitle">Keep your priorities in one place. Add a task, take it one step at a time, and celebrate the progress.</p>
                """,
                unsafe_allow_html=True,
            )
        with date_column:
            today = datetime.now().strftime("%a, %d %b").replace(" 0", " ")
            st.markdown(
                f'<div class="date-card"><span>Today</span><strong>{today}</strong></div>',
                unsafe_allow_html=True,
            )

    with st.container(key="summary_grid"):
        summary_columns = st.columns(3)
        summary_values = (
            ("All tasks", len(tasks), ""),
            ("Still to do", active_count, "active"),
            ("Completed", completed_count, "completed"),
        )
        for column, (label, value, kind) in zip(summary_columns, summary_values):
            card_class = f"summary-card {kind}".strip()
            column.markdown(
                f'<div class="{card_class}"><span class="summary-label">{label}</span>'
                f'<strong class="summary-value">{value}</strong></div>',
                unsafe_allow_html=True,
            )

    with st.container(key="add_panel"):
        st.markdown('<p class="panel-label">Add a task</p>', unsafe_allow_html=True)
        with st.form("add_task_form", clear_on_submit=True):
            input_column, button_column = st.columns([1, 0.15], vertical_alignment="center")
            with input_column:
                new_title = st.text_input(
                    "Task description",
                    max_chars=200,
                    label_visibility="collapsed",
                    placeholder="What would you like to get done?",
                )
            with button_column:
                add_clicked = st.form_submit_button(
                    "+  Add task",
                    type="primary",
                    use_container_width=True,
                )
            st.markdown(
                '<p class="helper">A small, clear next step is a great place to start.</p>',
                unsafe_allow_html=True,
            )
            if add_clicked:
                new_title = new_title.strip()
                if not new_title:
                    st.warning("Enter a task name before adding it.")
                elif add_task(new_title):
                    st.rerun()

    with st.container(key="tasks_panel"):
        heading_column, search_column = st.columns([1, 0.38], vertical_alignment="bottom")
        with heading_column:
            st.markdown(
                f'<div class="tasks-heading"><h2>Your list</h2>'
                f'<p>{len(tasks)} task{"s" if len(tasks) != 1 else ""} saved here.</p></div>',
                unsafe_allow_html=True,
            )
        with search_column:
            st.markdown('<span class="search-label">Search tasks</span>', unsafe_allow_html=True)
            search_query = st.text_input(
                "Search tasks",
                placeholder="Find a task...",
                label_visibility="collapsed",
                key="search_tasks",
            ).strip().casefold()

        with st.container(key="task_filters"):
            filter_columns = st.columns([0.4, 0.43, 0.58, 4])
            with filter_columns[0]:
                render_filter_button("all", "All", len(tasks), "All")
            with filter_columns[1]:
                render_filter_button("todo", "To do", active_count, "To do")
            with filter_columns[2]:
                render_filter_button("completed", "Completed", completed_count, "Completed")

        visible_tasks = [
            (index, task)
            for index, task in enumerate(tasks)
            if (
                st.session_state.task_filter == "All"
                or (st.session_state.task_filter == "To do" and not task["completed"])
                or (
                    st.session_state.task_filter == "Completed"
                    and task["completed"]
                )
            )
            and search_query in task["title"].casefold()
        ]

        if not tasks:
            st.info("Your list is clear. Add a task above whenever you are ready.")
        elif not visible_tasks:
            st.info("No tasks match this filter or search.")
        else:
            for task_index, task in visible_tasks:
                render_task(task_index, task)

    with st.container(key="page_footer"):
        st.caption("Your tasks are saved to this server's tasks.json.")


if __name__ == "__main__":
    main()
