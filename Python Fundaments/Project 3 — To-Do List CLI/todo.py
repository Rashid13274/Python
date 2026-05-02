# ═══════════════════════════════════════════════════════════════
# PROJECT 3 — To-Do List (CLI)
#
# NODE.JS SIMILARITY:
#   json module        ≈  JSON.stringify() / JSON.parse()
#   open() + json      ≈  fs.readFileSync() / fs.writeFileSync()
#   dataclass          ≈  a TypeScript class/interface
#   list comprehension ≈  array.filter() / array.map()
#   argparse           ≈  commander.js / yargs in Node
#   enumerate()        ≈  array.entries() or .forEach((v,i))
#   __post_init__      ≈  constructor body logic in JS class
#   @dataclass         ≈  a class with TypeScript decorators
#
# FEATURES:
#   ✔ Add tasks with optional priority and due date
#   ✔ List tasks (all / pending / done / by priority)
#   ✔ Mark tasks as complete
#   ✔ Delete tasks
#   ✔ Edit task title
#   ✔ Search tasks
#   ✔ Persistent storage in JSON file (survives restarts)
#
# RUN:
#   python todo.py                      interactive menu
#   python todo.py add "Buy groceries"
#   python todo.py add "Finish project" --priority high --due 2025-08-15
#   python todo.py list
#   python todo.py list --filter pending
#   python todo.py done 3
#   python todo.py delete 2
#   python todo.py search "project"
# ═══════════════════════════════════════════════════════════════

import json
import os
import argparse
from datetime import datetime, date
from dataclasses import dataclass, field, asdict


# ─────────────────────────────────────────────────────────────
# CONSTANTS
# ─────────────────────────────────────────────────────────────

# Where tasks are stored — same folder as this script
# __file__ ≈ __filename in Node.js
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
DATA_FILE  = os.path.join(BASE_DIR, "tasks.json")

PRIORITIES = ["low", "medium", "high"]

PRIORITY_EMOJI = {
    "low":    "🟢",
    "medium": "🟡",
    "high":   "🔴",
}


# ─────────────────────────────────────────────────────────────
# TASK MODEL
# @dataclass auto-generates __init__, __repr__, __eq__
# based on the typed fields — similar to a TypeScript class.
#
# TypeScript equivalent:
#   interface Task {
#     id: number;
#     title: string;
#     done: boolean;
#     priority: 'low' | 'medium' | 'high';
#     due_date?: string;
#     created_at: string;
#     completed_at?: string;
#   }
# ─────────────────────────────────────────────────────────────

@dataclass
class Task:
    id:           int
    title:        str
    done:         bool          = False
    priority:     str           = "medium"
    due_date:     str | None    = None     # "YYYY-MM-DD" or None
    created_at:   str           = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M"))
    completed_at: str | None    = None

    def __post_init__(self):
        """
        Runs right after __init__ — like extra logic in a constructor.
        Validates priority field.
        """
        if self.priority not in PRIORITIES:
            raise ValueError(f"Priority must be one of: {PRIORITIES}")

    def complete(self) -> None:
        """Mark this task as done and record the timestamp."""
        self.done         = True
        self.completed_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    def is_overdue(self) -> bool:
        """Check if the due date has passed and task is still pending."""
        if self.due_date and not self.done:
            return date.fromisoformat(self.due_date) < date.today()
        return False

    def to_dict(self) -> dict:
        """
        Convert to plain dict for JSON serialisation.
        asdict() recursively converts a dataclass → dict.
        Like JSON.stringify-friendly plain object in JS.
        """
        return asdict(self)    # from dataclasses import asdict

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        """
        Create a Task from a plain dict (loaded from JSON).
        @classmethod ≈ static factory method in JS:
            static fromJSON(data) { return new Task(...data); }
        """
        return cls(**data)


# ─────────────────────────────────────────────────────────────
# STORAGE — read/write JSON file
# Like fs.readFileSync / fs.writeFileSync in Node.js
# ─────────────────────────────────────────────────────────────

def load_tasks() -> list[Task]:
    """
    Load tasks from JSON file.
    If file doesn't exist yet, return empty list.
    """
    if not os.path.exists(DATA_FILE):
        return []   # first run — no file yet

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        raw: list[dict] = json.load(f)   # JSON array → Python list of dicts

    # Convert each dict back to a Task object
    # JS: raw.map(item => Task.fromJSON(item))
    return [Task.from_dict(item) for item in raw]


def save_tasks(tasks: list[Task]) -> None:
    """
    Save tasks list to JSON file.
    Converts each Task → dict first, then serialises to JSON.
    """
    data = [t.to_dict() for t in tasks]   # list of Task → list of dicts
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        # indent=2 makes it human-readable (like JSON.stringify(data, null, 2))
        json.dump(data, f, indent=2, ensure_ascii=False)


def next_id(tasks: list[Task]) -> int:
    """
    Generate the next ID — max existing ID + 1.
    If no tasks, start at 1.
    JS: Math.max(...tasks.map(t => t.id), 0) + 1
    """
    return max((t.id for t in tasks), default=0) + 1


# ─────────────────────────────────────────────────────────────
# CRUD OPERATIONS — each returns the updated list
# ─────────────────────────────────────────────────────────────

def add_task(tasks: list[Task], title: str,
             priority: str = "medium", due_date: str | None = None) -> Task:
    """
    Create and append a new task.
    Returns the new task so the caller can confirm it.
    """
    task = Task(
        id=next_id(tasks),
        title=title.strip(),
        priority=priority.lower(),
        due_date=due_date,
    )
    tasks.append(task)   # .append() ≈ array.push()
    save_tasks(tasks)
    return task


def find_task(tasks: list[Task], task_id: int) -> Task | None:
    """
    Find a task by its ID.
    next() with a generator — like array.find() in JS:
        tasks.find(t => t.id === task_id)
    """
    return next((t for t in tasks if t.id == task_id), None)


def complete_task(tasks: list[Task], task_id: int) -> Task | None:
    """Mark a task as done. Returns the task or None if not found."""
    task = find_task(tasks, task_id)
    if task and not task.done:
        task.complete()
        save_tasks(tasks)
    return task


def delete_task(tasks: list[Task], task_id: int) -> bool:
    """
    Remove a task by ID.
    List comprehension to filter it out — like array.filter() in JS:
        tasks.filter(t => t.id !== task_id)
    """
    original_len = len(tasks)
    # Reassign tasks list in-place using slice assignment
    tasks[:] = [t for t in tasks if t.id != task_id]
    if len(tasks) < original_len:
        save_tasks(tasks)
        return True
    return False


def edit_task(tasks: list[Task], task_id: int, new_title: str) -> Task | None:
    """Update a task's title."""
    task = find_task(tasks, task_id)
    if task:
        task.title = new_title.strip()
        save_tasks(tasks)
    return task


def search_tasks(tasks: list[Task], query: str) -> list[Task]:
    """
    Case-insensitive title search.
    JS: tasks.filter(t => t.title.toLowerCase().includes(query.toLowerCase()))
    """
    q = query.lower()
    return [t for t in tasks if q in t.title.lower()]


def filter_tasks(tasks: list[Task], mode: str) -> list[Task]:
    """Filter by mode: all / pending / done / high / medium / low."""
    match mode:
        case "pending":  return [t for t in tasks if not t.done]
        case "done":     return [t for t in tasks if t.done]
        case "overdue":  return [t for t in tasks if t.is_overdue()]
        case p if p in PRIORITIES:
            return [t for t in tasks if t.priority == p and not t.done]
        case _:          return tasks   # 'all' or anything else


# ─────────────────────────────────────────────────────────────
# DISPLAY HELPERS
# ─────────────────────────────────────────────────────────────

def format_task_row(t: Task, index: int | None = None) -> str:
    """
    Format a single task for CLI display.
    Builds a rich one-liner per task.
    """
    # Status icon
    status = "✔" if t.done else "○"

    # Priority badge
    pri_icon = PRIORITY_EMOJI.get(t.priority, "")

    # Due date — flag overdue tasks with a warning
    due_str = ""
    if t.due_date:
        due_str = f"  📅 {t.due_date}"
        if t.is_overdue():
            due_str += " ⚠️ OVERDUE"

    # Completed timestamp (shown only for done tasks)
    done_str = f"  ✔ {t.completed_at}" if t.done and t.completed_at else ""

    # Strikethrough simulation for done tasks — use dim text
    title = f"[{t.title}]" if t.done else t.title

    num = f"{index}." if index is not None else f"#{t.id}"

    return f"  {num:<5} {status} {pri_icon} {title}{due_str}{done_str}"


def print_task_list(tasks: list[Task], title: str = "Tasks") -> None:
    """Print a formatted task list with a header."""
    print(f"\n{'─'*50}")
    print(f"  {title}  ({len(tasks)} item{'s' if len(tasks) != 1 else ''})")
    print(f"{'─'*50}")

    if not tasks:
        print("  ✨ Nothing here!\n")
        return

    # Sort: pending first (by priority), then done
    priority_order = {"high": 0, "medium": 1, "low": 2}
    pending = sorted([t for t in tasks if not t.done],
                     key=lambda t: priority_order.get(t.priority, 1))
    done    = [t for t in tasks if t.done]

    for i, t in enumerate(pending + done, 1):
        print(format_task_row(t, i))

    # Summary line
    n_done    = sum(1 for t in tasks if t.done)
    n_pending = len(tasks) - n_done
    n_overdue = sum(1 for t in tasks if t.is_overdue())
    print(f"{'─'*50}")
    print(f"  Pending: {n_pending}  |  Done: {n_done}", end="")
    if n_overdue:
        print(f"  |  ⚠️  Overdue: {n_overdue}", end="")
    print("\n")


def print_menu() -> None:
    print("""
┌──────────────────────────────┐
│        TO-DO LIST MENU       │
├──────────────────────────────┤
│  1  Add task                 │
│  2  List all                 │
│  3  List pending             │
│  4  List done                │
│  5  Mark done                │
│  6  Delete task              │
│  7  Edit task                │
│  8  Search                   │
│  9  List overdue             │
│  q  Quit                     │
└──────────────────────────────┘""")


# ─────────────────────────────────────────────────────────────
# INTERACTIVE MODE — menu-driven CLI
# ─────────────────────────────────────────────────────────────

def interactive_mode(tasks: list[Task]) -> None:
    """Full interactive menu loop."""
    print("\n" + "═" * 40)
    print("  PyTodo — To-Do List")
    print("═" * 40)

    while True:
        print_menu()
        choice = input("  Choose: ").strip().lower()

        if choice == "q":
            print("  Goodbye! 👋\n")
            break

        # ── 1. Add ────────────────────────────────────────────
        elif choice == "1":
            title = input("\n  Task title: ").strip()
            if not title:
                print("  ✘ Title cannot be empty.")
                continue

            # Priority selection
            print(f"  Priority? ({'/'.join(PRIORITIES)}) [default: medium]: ", end="")
            pri = input().strip().lower() or "medium"
            if pri not in PRIORITIES:
                pri = "medium"

            due = input("  Due date? (YYYY-MM-DD or blank): ").strip() or None

            task = add_task(tasks, title, priority=pri, due_date=due)
            print(f"\n  ✔ Added: [{task.id}] {task.title}  {PRIORITY_EMOJI[task.priority]}")

        # ── 2. List all ───────────────────────────────────────
        elif choice == "2":
            print_task_list(tasks, "All Tasks")

        # ── 3. Pending ────────────────────────────────────────
        elif choice == "3":
            print_task_list(filter_tasks(tasks, "pending"), "Pending Tasks")

        # ── 4. Done ───────────────────────────────────────────
        elif choice == "4":
            print_task_list(filter_tasks(tasks, "done"), "Completed Tasks")

        # ── 5. Mark done ──────────────────────────────────────
        elif choice == "5":
            print_task_list(filter_tasks(tasks, "pending"), "Pending Tasks")
            try:
                tid = int(input("  Enter task ID to mark done: ").strip())
                task = complete_task(tasks, tid)
                if task:
                    print(f"  ✔ Marked done: {task.title}")
                else:
                    print(f"  ✘ Task #{tid} not found or already done.")
            except ValueError:
                print("  ✘ Enter a valid number.")

        # ── 6. Delete ─────────────────────────────────────────
        elif choice == "6":
            print_task_list(tasks, "All Tasks")
            try:
                tid = int(input("  Enter task ID to delete: ").strip())
                task = find_task(tasks, tid)
                if task:
                    confirm = input(f"  Delete '{task.title}'? (y/n): ").strip().lower()
                    if confirm == "y":
                        delete_task(tasks, tid)
                        print(f"  ✔ Deleted task #{tid}")
                else:
                    print(f"  ✘ Task #{tid} not found.")
            except ValueError:
                print("  ✘ Enter a valid number.")

        # ── 7. Edit ───────────────────────────────────────────
        elif choice == "7":
            print_task_list(tasks, "All Tasks")
            try:
                tid = int(input("  Enter task ID to edit: ").strip())
                task = find_task(tasks, tid)
                if task:
                    print(f"  Current title: {task.title}")
                    new_title = input("  New title: ").strip()
                    if new_title:
                        edit_task(tasks, tid, new_title)
                        print(f"  ✔ Updated to: {new_title}")
                    else:
                        print("  ✘ Title cannot be empty — no changes made.")
                else:
                    print(f"  ✘ Task #{tid} not found.")
            except ValueError:
                print("  ✘ Enter a valid number.")

        # ── 8. Search ─────────────────────────────────────────
        elif choice == "8":
            query   = input("  Search: ").strip()
            results = search_tasks(tasks, query)
            print_task_list(results, f"Results for '{query}'")

        # ── 9. Overdue ────────────────────────────────────────
        elif choice == "9":
            print_task_list(filter_tasks(tasks, "overdue"), "Overdue Tasks")

        else:
            print("  ✘ Invalid choice. Use 1-9 or q.")


# ─────────────────────────────────────────────────────────────
# CLI / COMMAND MODE — run as a one-liner command
# Like a CLI tool built with commander.js or yargs in Node.js
#
# python todo.py add "Buy milk" --priority high
# python todo.py list --filter pending
# python todo.py done 3
# ─────────────────────────────────────────────────────────────

def setup_cli() -> argparse.ArgumentParser:
    """
    argparse ≈ commander.js / yargs.
    Sets up the CLI command structure.
    """
    parser = argparse.ArgumentParser(
        prog="todo",
        description="PyTodo — CLI Task Manager",
    )
    subparsers = parser.add_subparsers(dest="command")

    # todo add "title" --priority high --due 2025-08-15
    add_p = subparsers.add_parser("add", help="Add a new task")
    add_p.add_argument("title",                help="Task title")
    add_p.add_argument("--priority", "-p",     default="medium",
                       choices=PRIORITIES,     help="Priority level")
    add_p.add_argument("--due",      "-d",     default=None,
                       help="Due date YYYY-MM-DD")

    # todo list --filter pending
    list_p = subparsers.add_parser("list", help="List tasks")
    list_p.add_argument("--filter", "-f", default="all",
                        choices=["all","pending","done","overdue"] + PRIORITIES,
                        help="Filter tasks")

    # todo done <id>
    done_p = subparsers.add_parser("done", help="Mark task as complete")
    done_p.add_argument("id", type=int, help="Task ID")

    # todo delete <id>
    del_p = subparsers.add_parser("delete", help="Delete a task")
    del_p.add_argument("id", type=int, help="Task ID")

    # todo search <query>
    srch_p = subparsers.add_parser("search", help="Search tasks")
    srch_p.add_argument("query", help="Search term")

    return parser


def run_command(args, tasks: list[Task]) -> None:
    """Execute the parsed CLI command."""
    match args.command:
        case "add":
            task = add_task(tasks, args.title, args.priority, args.due)
            print(f"✔ Added [{task.id}] {task.title}  {PRIORITY_EMOJI[task.priority]}")

        case "list":
            filtered = filter_tasks(tasks, args.filter)
            label    = f"Tasks ({args.filter})"
            print_task_list(filtered, label)

        case "done":
            task = complete_task(tasks, args.id)
            if task:
                print(f"✔ Marked done: {task.title}")
            else:
                print(f"✘ Task #{args.id} not found.")

        case "delete":
            task = find_task(tasks, args.id)
            if task and delete_task(tasks, args.id):
                print(f"✔ Deleted: {task.title}")
            else:
                print(f"✘ Task #{args.id} not found.")

        case "search":
            results = search_tasks(tasks, args.query)
            print_task_list(results, f"Results: '{args.query}'")


# ─────────────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    # Load tasks from JSON file (or start fresh if file doesn't exist)
    tasks = load_tasks()

    # Check if any CLI arguments were passed
    # sys.argv[1:] ≈ process.argv.slice(2) in Node.js
    import sys
    if len(sys.argv) > 1:
        # CLI mode — parse and run one command
        parser = setup_cli()
        args   = parser.parse_args()
        run_command(args, tasks)
    else:
        # Interactive menu mode
        interactive_mode(tasks)