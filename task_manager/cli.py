import click
from task_manager import models


@click.group()
def cli():
    """Task Manager - A simple CLI task tracker."""
    pass


@cli.command()
@click.argument("title")
def add(title):
    """Add a new task."""
    task_id = models.add_task(title)
    click.echo(f"Added task #{task_id}: {title}")


@cli.command("list")
def list_tasks():
    """List all tasks."""
    tasks = models.get_all_tasks()

    if not tasks:
        click.echo("No tasks found. Add one with: task add \"your task\"")
        return

    click.echo(f"\n  {'ID':<6}{'Title':<30}{'Status':<12}")
    click.echo(f"  {'─'*6}{'─'*30}{'─'*12}")

    for t in tasks:
        status = "[x] done" if t["completed"] else "[ ] pending"
        click.echo(f"  {t['id']:<6}{t['title']:<30}{status:<12}")

    click.echo()


@cli.command()
@click.argument("task_id", type=int)
def complete(task_id):
    """Mark a task as completed."""
    if models.complete_task(task_id):
        click.echo(f"Task #{task_id} marked as done.")
    else:
        click.echo(f"Task #{task_id} not found.", err=True)


@cli.command()
@click.argument("task_id", type=int)
def delete(task_id):
    """Delete a task."""
    if models.delete_task(task_id):
        click.echo(f"Deleted task #{task_id}.")
    else:
        click.echo(f"Task #{task_id} not found.", err=True)


if __name__ == "__main__":
    cli()
