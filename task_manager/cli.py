import click
from task_manager import models
from task_manager.utils import format_priority, format_status, format_date


@click.group()
def cli():
    """Task Manager - A simple CLI task tracker."""
    pass


@cli.command()
@click.argument("title")
@click.option("--priority", "-p", type=click.Choice(["high", "medium", "low"]), default="medium", help="Task priority")
@click.option("--due", "-d", default=None, help="Due date (YYYY-MM-DD)")
def add(title, priority, due):
    """Add a new task."""
    task_id = models.add_task(title, priority=priority, due_date=due)
    styled_priority = format_priority(priority)
    due_str = f" (due {due})" if due else ""
    click.echo(f"Added task #{task_id}: {title} [{styled_priority}]{due_str}")


@cli.command("list")
@click.option("--filter", "-f", "status", type=click.Choice(["all", "done", "pending"]), default="all", help="Filter by status")
@click.option("--priority", "-p", type=click.Choice(["high", "medium", "low"]), default=None, help="Filter by priority")
@click.option("--sort", "-s", type=click.Choice(["created_at", "due", "priority"]), default="created_at", help="Sort order")
def list_tasks(status, priority, sort):
    """List all tasks."""
    filter_status = None if status == "all" else status
    tasks = models.get_all_tasks(status=filter_status, priority=priority, sort_by=sort)

    if not tasks:
        click.echo("No tasks found. Add one with: task add \"your task\"")
        return

    click.echo(f"\n  {'ID':<6}{'Title':<28}{'Priority':<12}{'Due':<12}{'Status':<14}")
    click.echo(f"  {'-'*6}{'-'*28}{'-'*12}{'-'*12}{'-'*14}")

    for t in tasks:
        pri = format_priority(t["priority"])
        status_str = format_status(t["completed"])
        due = format_date(t["due_date"])
        click.echo(f"  {t['id']:<6}{t['title']:<28}{pri:<21}{due:<21}{status_str}")

    click.echo(f"\n  {len(tasks)} task(s) shown\n")


@cli.command()
@click.argument("task_id", type=int)
def complete(task_id):
    """Mark a task as completed."""
    if models.complete_task(task_id):
        click.echo(click.style(f"Task #{task_id} marked as done.", fg="green"))
    else:
        click.echo(click.style(f"Task #{task_id} not found.", fg="red"), err=True)


@cli.command()
@click.argument("task_id", type=int)
def delete(task_id):
    """Delete a task."""
    task = models.get_task(task_id)
    if not task:
        click.echo(click.style(f"Task #{task_id} not found.", fg="red"), err=True)
        return

    if click.confirm(f"Delete task #{task_id} \"{task['title']}\"?"):
        models.delete_task(task_id)
        click.echo(f"Deleted task #{task_id}.")


@cli.command()
@click.argument("query")
def search(query):
    """Search tasks by title."""
    tasks = models.search_tasks(query)

    if not tasks:
        click.echo(f"No tasks matching \"{query}\"")
        return

    click.echo(f"\n  Results for \"{query}\":\n")
    click.echo(f"  {'ID':<6}{'Title':<28}{'Priority':<12}{'Due':<12}{'Status':<14}")
    click.echo(f"  {'-'*6}{'-'*28}{'-'*12}{'-'*12}{'-'*14}")

    for t in tasks:
        pri = format_priority(t["priority"])
        status_str = format_status(t["completed"])
        due = format_date(t["due_date"])
        click.echo(f"  {t['id']:<6}{t['title']:<28}{pri:<21}{due:<21}{status_str}")

    click.echo(f"\n  {len(tasks)} result(s)\n")


if __name__ == "__main__":
    cli()
