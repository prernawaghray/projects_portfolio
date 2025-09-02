# To-Do CLI (Python) — System Design Document

## 1. Overview
A layered, testable **command-line To-Do application** that persists tasks locally. Designed to mirror enterprise structure so we can later port the same design to Java and/or expose a REST API.

## 2. Goals & Non-Goals
### Goals
- Simple task tracking from terminal (add, list, done, delete)
- Clean layering for maintainability and testability
- Pluggable persistence (JSON now, DB later)
- Ready to evolve into REST service

### Non-Goals (v1)
- Multi-user authentication
- Cloud sync
- Concurrency across processes

## 3. Requirements
### Functional
- `add <title>`: create a new task
- `list`: show tasks with status and id
- `done <id>`: mark a task complete
- `delete <id>`: remove a task

### Non-Functional
- **Performance:** sub-200ms for 1k tasks
- **Reliability:** tolerate corrupted JSON by resetting safely
- **UX:** clear messages and usage hints
- **Testability:** unit tests on business logic
- **Portability:** Python 3.10+

## 4. Architecture (Layered)
Presentation (CLI) → main.py
Controller (Command dispatcher) → controller.py
Business Logic (Service) → services.TaskService
Data Access (Repository) → services.TaskRepository
Storage → tasks.json (swap with SQLite later)

python
Copy
Edit
**Patterns used:** Command (controller), Repository (storage abstraction), SRP + SoC.

## 5. Data Model
```
Task:
  id: str (UUID)
  title: str
  completed: bool
Storage representation: JSON array of Task objects.
```
## 6. CLI Contract (v1)
```
add <title>          # create task
list                 # list tasks
done <task_id>       # mark done
delete <task_id>     # delete
Exit statuses: 0 on success; non-zero (future) for errors.
```

## 7. Error Handling
* Missing/invalid arguments → print usage
* Unknown command → list available commands
* Corrupted JSON → treat as empty list (warn in future)

## 8. Algorithms & DS
* Add: append to list → O(1)
* List: iterate over list → O(n)
* Find by id: linear scan → O(n) (can optimize later with dict/DB)
* Delete: filter list → O(n)
* Persistence: full-file read/write → O(n)

## 9. Testing Strategy
* Unit tests for TaskService using a temp repository
* Avoid touching real filesystem in tests
* CI (future): run pytest in GitHub Actions

## 10. Security & Privacy (right-sized)
* Local-only data; no PII beyond titles
* No external network I/O

## 11. Observability (future)
* Verbose flag for debugging
* Logging to file

## 12. Deployment
* Source distribution via Git
* Optional packaging: python -m build (future)
* Entry point: python -m todo.main <cmd>

## 13. Roadmap
* v1: CLI with JSON
* v2: SQLite repository + search/filter
* v3: FastAPI wrapper (same service)
* v4: Java port (CLI + Spring Boot API)

## 14. Risks & Mitigations
* Corrupted file → safe reset on load
* Scaling limits → move to DB repository
* Command sprawl → registry-based Command pattern

## 15. Appendix: Mapping to Java
* TaskService ↔ Spring @Service
* TaskRepository ↔ Spring Data repository
* Controller ↔ @RestController (for API) or CLI runner