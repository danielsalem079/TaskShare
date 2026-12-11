# TaskShare
A system where multiple users can create, update, and manage shared tasks. The system should track task status and allow updates by different users.


## Tech stack(Whats needed)
- Python + Flask (backend)
- SQLite (database)
- HTML/CSS templates (frontend)

| Feature | CRUD | Status |
|---|---|---|
| Register, log in, log out (passwords hashed) | – | Done |
| Add a task (title, details, status, priority, due date, assignee) | Create | Done |
| Shared board with three status columns | Read | Done |
| Edit a task | Update | Done |
| Quick "Move" dropdown to change status | Update | Done |
| Delete a task (creator only) | Delete | Done |
| "Last changed by" tracking on every task | – | Done |
| Input validation with clear error messages | – | Done |
| CSS styling | – | Planned |
| Automated tests | – | Planned |

## 2. Tech stack

- **Backend:** Python 3 + Flask
- **Frontend:** Jinja2 templates (HTML)
- **Database:** SQLite (`taskshare.db`, created automatically on first run)
- **Version control:** Git + GitHub



## Deployment (PythonAnywhere)
https://daniel123213123.pythonanywhere.com/login

The app is deployed on PythonAnywhere (free tier) at https://daniel123213123.pythonanywhere.com

1. Downloaded the repository as a ZIP from GitHub and uploaded it to PythonAnywhere (Files tab).
2. Unzipped it in a Bash console (`unzip`).
3. Created a web app with **Manual configuration** and Python 3.13.
4. Set the source code path to the unzipped project folder.
5. Edited the WSGI file to add the project folder to the Python path, set a `SECRET_KEY` environment variable, and import `app` as `application`.
6. Clicked **Reload**. The SQLite database is created automatically on first run and persists between restarts.

To update the live site after a code change: upload a fresh ZIP, unzip it, and press **Reload** on the Web tab.

5. Target users
User profile: Priya, student group project lead
Age: 20, second-year computing student
Context: Leads a group of four on a coursework project; members work at different times.
Needs: One place everyone can see what needs doing, who is doing it and what is finished.
Frustrations: Tasks get lost in group chats; nobody knows who changed what; people say work is “nearly done” with no evidence.
Expectations: Quick to learn, works on her phone, no setup beyond making an account.

## 6. Requirements

### Functional requirements
| ID | Requirement |
|---|---|
| FR1 | Users can register and log in with a username and password |
| FR2 | Logged-in users can create a task with title, details, status, priority, due date and assignee |
| FR3 | All logged-in users see the same shared board |
| FR4 | Any user can edit a task or change its status |
| FR5 | Only the creator of a task can delete it |
| FR6 | The system records who last changed each task and when |

### Non-functional requirements
| ID | Requirement |
|---|---|
| NFR1 | Security: passwords are stored hashed, and pages require login |
| NFR2 | Reliability: invalid input is rejected with a clear message, never a crash |
| NFR3 | Usability: a new user can add their first task within a minute |
| NFR4 | Maintainability: modular, commented code with consistent naming |

8. Design
Wireframe (board page)
+--------------------------------------------------------------+
| TaskShare          Signed in as priya   [Add task]  Log out  |
+--------------------------------------------------------------+
| Team board                              Show only my tasks   |
| +----------------+ +----------------+ +----------------+     |
| | To do       3  | | In progress  2 | | Done        4  |     |
| | +------------+ | | +------------+ | | +------------+ |     |
| | | Title      | | | | Title      | | | | Title      | |     |
| | | Priority   | | | | Priority   | | | | ...        | |     |
| | | Assigned   | | | | Assigned   | | | +------------+ |     |
| | | [Move v] Edit Delete         | | |                |     |
| | +------------+ | | +------------+ | |                |     |
| +----------------+ +----------------+ +----------------+     |
+--------------------------------------------------------------+
User flow

Data model

Pseudocode – create task
FUNCTION create_task(form)
    IF user not logged in THEN redirect to login
    title ← trim(form.title)
    IF title is empty OR length(title) > 100 THEN show error, return form
    IF status NOT IN [To do, In progress, Done] THEN show error, return form
    IF assigned user does not exist THEN show error, return form
    INSERT task with created_by = current user, updated_by = current user, timestamps = now
    show "Task added"
    redirect to board
END FUNCTION
Pseudocode – delete task
FUNCTION delete_task(task_id)
    task ← find task by id
    IF task does not exist THEN show "no longer exists"
    ELSE IF task.created_by ≠ current user THEN show "Only <creator> can delete"
    ELSE delete task, show "Task deleted"
    redirect to board
END FUNCTION
How state and data are managed
All shared data lives in SQLite; the server is the single source of truth.
The board is rebuilt from the database on every page load, so each user sees other users’ changes as soon as they refresh.
The logged-in user is held in a signed Flask session cookie (user_id, username).
Every write records updated_by and updated_at, giving a simple audit trail.
If a user acts on a task another user has deleted, the app shows a message instead of crashing.
