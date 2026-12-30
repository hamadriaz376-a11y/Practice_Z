#!/usr/bin/env python3
"""Simple CLI Task Manager."""

tasks = []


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

def main():
    print("Task Manager")
    add_task("Learn Git")
    add_task("Practice rebase")
    list_tasks()
    complete_task(1)
    delete_task(2)
    list_tasks()
    list_tasks()


if __name__ == "__main__":
    main()
