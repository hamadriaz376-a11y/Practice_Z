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


def main():
    print("Task Manager")
    add_task("Learn Git")
    add_task("Practice rebase")
    list_tasks()


if __name__ == "__main__":
    main()
