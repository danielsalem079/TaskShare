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
