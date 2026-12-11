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

11. Team contribution
Member	Main responsibilities	Board tasks completed	Commits
Name	Daniel Salem		    All                     All
Name	Kevin Roman		        0                       0
I hate group work, The person who im working with somehow gets an extension but i dont so im stuck doing it all by myself while the other person doesn't worry anymore cause they have it due in the next 2 weeks, but i had to do this all by myself and i dont expect alot of marks cause this was abit last minute and i didnt have any help with the css part or to maximise marks in this assignment but the challenges were hard.

11. Team contribution
Member	Main responsibilities	Board tasks completed	Commits
Name			
Name			
8. Design


+------------------------------------------------------------------+
| TaskShare              Signed in as priya   [Add task]   Log out |
+------------------------------------------------------------------+
| Team board                                   Show only my tasks  |
|                                                                  |
| +------------------+  +------------------+  +------------------+ |
| | To do        (3) |  | In progress  (2) |  | Done         (4) | |
| | +--------------+ |  | +--------------+ |  | +--------------+ | |
| | | Title        | |  | | Title        | |  | | Title        | | |
| | | Priority     | |  | | Priority     | |  | | Priority     | | |
| | | Assigned     | |  | | Assigned     | |  | | Assigned     | | |
| | | [Move v]     | |  | | [Move v]     | |  | | [Move v]     | | |
| | | Edit  Delete | |  | | Edit  Delete | |  | | Edit  Delete | | |
| | +--------------+ |  | +--------------+ |  | +--------------+ | |
| +------------------+  +------------------+  +------------------+ |
|                                                                  |
+------------------------------------------------------------------+
```mermaid
flowchart TD
    A([Open site]) --> B{Logged in?}
    B -- No --> C[Login page]
    B -- Yes --> H[Team board]

    C --> D{New user?}
    D -- Yes --> E[Register]
    E --> C
    D -- No --> F[Enter details]
    F --> G{Valid?}
    G -- No --> C
    G -- Yes --> H

    H --> I[Add or edit task]
    I --> V{Valid input?}
    V -- No --> W[Show error message]
    W --> I
    V -- Yes --> H

    H --> K[Change status]
    K --> H

    H --> L[Delete task]
    L --> N{Creator?}
    N -- Yes --> O[Task deleted]
    O --> H
    N -- No --> P[Show message: only the creator can delete]
    P --> H

    H --> M[Log out]
    M --> C
```
Data model
```mermaid
erDiagram
    USERS ||--o{ TASKS : creates
    USERS ||--o{ TASKS : "is assigned"
    USERS ||--o{ TASKS : "last edited"

    USERS {
        int id PK
        text username
        text password_hash
    }

    TASKS {
        int id PK
        text title
        text description
        text status
        text priority
        text due_date
        int assigned_to FK
        int created_by FK
        int updated_by FK
        text created_at
        text updated_at
    }





