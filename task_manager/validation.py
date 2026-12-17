from datetime import datetime

def validate_task_title(title):
    if not isinstance(title, str) or title.strip() == "":
        raise ValueError("Title cannot be empty.")
    return True

def validate_task_description(description):
    if not isinstance(description, str) or description.strip() == "":
        raise ValueError("Description cannot be empty.")
    if len(description) > 500:
        raise ValueError("Description cannot be longer than 500 characters.")
    return True

def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except (ValueError, TypeError):
        raise ValueError("Due date must be in YYYY-MM-DD format, e.g. 2024-06-26.")
    return True