import click
from datetime import datetime

PRIORITY_COLORS = {
    "high": "red",
    "medium": "yellow",
    "low": "green",
}


def format_priority(priority):
    """Return a color-styled priority string."""
    color = PRIORITY_COLORS.get(priority, "white")
    return click.style(priority.upper(), fg=color, bold=True)


def format_status(completed):
    """Return a color-styled status string."""
    if completed:
        return click.style("[x] done", fg="green")
    return click.style("[ ] pending", fg="yellow")


def format_date(date_str):
    """Return a formatted date string, red if overdue."""
    if not date_str:
        return click.style("--", dim=True)
    try:
        date = datetime.strptime(date_str, "%Y-%m-%d")
        formatted = date.strftime("%b %d")
        if date.date() < datetime.now().date():
            return click.style(formatted + " !", fg="red", bold=True)
        return click.style(formatted, fg="cyan")
    except ValueError:
        return date_str
