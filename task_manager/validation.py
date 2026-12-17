from datetime import datetime

def validate_task_title(title):
    if not isinstance(title, str) or title.strip() == "":
        print("Error: Title cannot be empty.")
        return False
    return True

def validate_task_description(description):
    if not isinstance(description, str) or description.strip() == "":
        print("Error: Description cannot be empty.")
        return False
    return True

def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        print("Error: Due date must be in YYYY-MM-DD format, e.g. 2024-06-26.")
        return False