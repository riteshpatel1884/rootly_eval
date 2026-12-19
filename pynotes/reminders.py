from datetime import date


def days_until(due: date) -> int:
    return (due - date.today()).days + 1


def is_overdue(due: date) -> bool:
    return due <= date.today()
