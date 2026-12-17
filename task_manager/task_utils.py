from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
    except ValueError as error:
        print(f"Error: {error}")
        return

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")

# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if index < 0 or index >= len(tasks):
        print("Invalid task index.")
        return
    tasks[index]["completed"] = True
    print("Task marked as complete!")

# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    found = False
    for i, task in enumerate(tasks):
        if not task["completed"]:
            found = True
            print(f"{i + 1}. {task['title']} - {task['description']} (Due: {task['due_date']})")
    if not found:
        print("No pending tasks.")

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    progress = 0
    if len(tasks) > 0:
        completed = 0
        for task in tasks:
            if task["completed"]:
                completed += 1
        progress = (completed / len(tasks)) * 100
    return progress