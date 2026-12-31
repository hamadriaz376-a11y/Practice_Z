#!/usr/bin/env python3
"""Simple CLI Task Manager."""
import os 
import json

tasks = []
DATA_FILE = "tasks.json"

print("Task Manager")

def save_tasks():
    """Save tasks to JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)
    print(f"Saved {len(tasks)} tasks to {DATA_FILE}")


def load_tasks():
    """Load tasks from JSON file if it exists."""
    global tasks
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            tasks = json.load(f)
        print(f"Loaded {len(tasks)} tasks from {DATA_FILE}")
    else:
        print("No saved tasks found.")

def add_task(title):
    """Add a new task."""
    tasks.append({"title": title, "done": False})
    print(f"Added: {title}")


def list_tasks():
    """List all tasks."""
    if not tasks:
        print("No tasks yet.")
        return
    for i, task in enumerate(tasks, 1):
        status = "✓" if task["done"] else " "
        print(f"{i}. [{status}] {task['title']}")

def complete_task(index):
    """Mark a task as done by 1-based index."""
    if 1 <= index <= len(tasks):
        tasks[index - 1]["done"] = True
        print(f"Completed: {tasks[index - 1]['title']}")
    else:
        print(f"Task {index} not found.")        
def delete_task(index):
    """Delete a task by 1-based index."""
    if 1 <= index <= len(tasks):
        removed = tasks.pop(index - 1)
        print(f"Deleted: {removed['title']}")
    else:
        print(f"Task {index} not found.")



def save_tasks():
    """Save tasks to JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)
    print(f"Saved {len(tasks)} tasks to {DATA_FILE}")


def load_tasks():
    """Load tasks from JSON file if it exists."""
    global tasks
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            tasks = json.load(f)
        print(f"Loaded {len(tasks)} tasks from {DATA_FILE}")
    else:
        print("No saved tasks found.")

def stats():
    """Show task statistics."""
    total = len(tasks)
    done = sum(1 for t in tasks if t["done"])
    print(f"Total: {total}, Done: {done}, Pending: {total - done}")


def main():
    print("Task Manager")
    add_task("Learn Git")
    add_task("Practice rebase")
    list_tasks()
    complete_task(1)
    delete_task(2)
    list_tasks()
    list_tasks()
    print("this change in remote by khas one")
    stats()
    save_tasks()
    load_tasks()


if __name__ == "__main__":
    main()
