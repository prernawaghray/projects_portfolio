"""Controller layer (Command Pattern dispatcher).

This module maps CLI commands to business logic (service) calls.
We keep this thin on purpose: parse args, validate, and delegate.
"""
from .services import TaskService

# Command registry (command -> handler function)
COMMANDS = {} # using the decorator factory below we are registering all the commands in the COMMANDS dict

def command(name):
    """Decorator to register a function as a CLI command."""
    def _wrap(fn):
        COMMANDS[name] = fn
        return fn
    return _wrap

service = TaskService()

@command("add") #Take the function below and pass it as the argument to the function returned by the decorator factory
def add_cmd(args):
    if not args:
        print("Error: missing title. Usage: add <title>")
        return
    title = " ".join(args).strip()
    task = service.add_task(title)
    print(f"✅ Added: {task.title} ({task.id})")

@command("list")
def list_cmd(_args):
    tasks = service.list_tasks()
    if not tasks:
        print("No tasks found.")
        return
    for i, t in enumerate(tasks, 1):
        status = "[x]" if t.completed else "[ ]"
        print(f"{i}. {status} {t.title} ({t.id})")

@command("done")
def done_cmd(args):
    if not args:
        print("Error: missing task id. Usage: done <task_id>")
        return
    ok = service.mark_done(args[0])
    if ok:
        print("✅ Marked as done.")
    else:
        print("❌ Task not found.")

@command("delete")
def delete_cmd(args):
    if not args:
        print("Error: missing task id. Usage: delete <task_id>")
        return
    ok = service.delete_task(args[0])
    if ok:
        print("🗑 Deleted.")
    else:
        print("❌ Task not found.")

def handle_command(argv):
    if not argv:
        print("Usage: add|list|done|delete ...")
        return
    cmd, *args = argv
    handler = COMMANDS.get(cmd)
    if not handler:
        print(f"Unknown command: {cmd}")
        print("Available:", ", ".join(COMMANDS.keys()))
        return
    handler(args)
