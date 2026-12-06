# To-Do List Application

A menu-driven Python application for adding, viewing, editing, completing, and
deleting tasks, with an optional local browser interface. The task list is saved
in `tasks.json` beside the program.

## Run the terminal application

From this folder, run:

```powershell
python todo_list.py
```

Choose a menu option from 1 to 6. Task numbers are shown when viewing the list;
enter `0` at a task-selection prompt to cancel. Tasks are loaded at startup and
saved after each successful change.

## Run the browser application

From this folder, start the local web server:

```powershell
python web_app.py
```

Then open [http://127.0.0.1:8766/](http://127.0.0.1:8766/) in a browser. The
browser interface supports adding, editing, completing, deleting, searching,
and filtering tasks. The server listens only on this computer, and both
interfaces use the same `tasks.json` file. Stop the server with `Ctrl+C`.

## Run with Streamlit

Install the requirements and start the Streamlit server from this folder:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Open the local URL printed by Streamlit, normally
<http://localhost:8501/>. The Streamlit app supports adding, editing,
completing, deleting, searching, and filtering tasks. Locally it uses the same
`tasks.json` file as the terminal and browser applications.

## Deploy with Streamlit Community Cloud

Push `streamlit_app.py`, `todo_list.py`, `requirements.txt`, and the other
needed app files to a GitHub repository. In Streamlit Community Cloud, create
an app from that repository and choose `streamlit_app.py` as the entry point.

The app writes to the server's `tasks.json`; everyone using a public deployment
shares that task list, and Streamlit Cloud's local filesystem is not durable
storage across restarts. Do not store private tasks there. For private,
multi-user, durable data, add authentication and a hosted database.

## Host the browser app on GitHub Pages

GitHub Pages hosts static files and does not run `web_app.py` or provide its
`/api/tasks` API. Upload the root `index.html` from this folder to the Pages
repository's site root. On a `github.io` URL, the page saves tasks in that
browser's local storage. Those hosted tasks are separate from `tasks.json` and
are not shared with the terminal app or other browsers/devices. Use
`python web_app.py` locally when you want the browser and terminal apps to
share `tasks.json`.

## Problem understanding

The application helps one user organize tasks. The user supplies menu choices,
task descriptions, task numbers, and delete confirmations. The program validates
these inputs, updates the task list, and displays the result.

| Input | Process | Output |
| --- | --- | --- |
| Menu choice, task description, task number, confirmation | Validate input; add, access, update, complete, or remove a task; save changes | Menu, task list, status messages, and updated `tasks.json` |

## Pseudocode

```text
LOAD tasks from tasks.json, or use an empty list
REPEAT
    DISPLAY menu and task counts
    READ menu choice
    IF choice is Add: read and validate title; append task
    ELSE IF choice is View: display every task
    ELSE IF choice is Edit: select task; validate and update its title
    ELSE IF choice is Complete: select task; update its completion status
    ELSE IF choice is Delete: select and confirm; remove task
    ELSE IF choice is Exit: save and stop
    ELSE: display an invalid-choice message
    SAVE after each successful change
UNTIL choice is Exit
```

## Function decomposition

- `display_menu` shows the repeated menu and active/completed counts.
- `add_task` validates a description and appends a new task.
- `view_tasks` displays tasks and their completion state.
- `select_task` centralizes task-number validation and cancellation.
- `edit_task` updates the selected task's title.
- `mark_task_complete` updates its completion state.
- `delete_task` confirms and removes a selected task.
- `load_tasks` and `save_tasks` handle persistent storage.
- `main` connects the menu choices to the functions.
- `TodoRequestHandler` serves the browser page and its task API.

## Data representation and list operations

The main data structure is a list of task dictionaries:

```python
[
    {"title": "Finish the report", "completed": False},
    {"title": "Review the code", "completed": True},
]
```

The program demonstrates the required list operations: `append` adds a task,
indexing accesses a selected task, dictionary-key assignment updates a title or
completion state, and `pop` removes a confirmed task. JSON is used only to save
and restore this list between runs.

## Quality practices

The program is divided into small functions with descriptive names and
docstrings. Task selection and validation are shared through `select_task`
rather than repeated in each action. Empty descriptions, invalid menu choices,
invalid task numbers, cancellation, and malformed saved data receive clear
handling. The menu loop and action dictionary keep control flow easy to follow.
The browser interface uses semantic HTML, responsive styling, keyboard focus
states, and visible error messages.

## Simple AI programming perspective

The application uses structured decisions to map user choices to actions, and
maintains state in the task list as tasks are added, edited, completed, or
removed. Its behavior is rule-based: each menu choice and task status follows
explicit conditions. It demonstrates basic decision-making and state management;
it does not use a trained machine-learning model.
