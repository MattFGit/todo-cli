import typer
from todo import core

app = typer.Typer()

@app.command()
def display():
    items = core.list_items()

    if not items:
        typer.echo("Todo list is empty :)")
        return

    for i, item in enumerate(items):
        status = "✓" if item.done else " "
        typer.echo(f"{i}: [{status}] {item.text}")

@app.command()
def add(text: str = typer.Argument(help="Item to add to your todo list")):
    core.add(text)
    typer.echo(f"Added: {text}")

@app.command()
def remove(index: int = typer.Argument(help="Index of item to remove")):
    try:
        removed = core.remove(index)
        typer.echo(f"Removed: {removed.text}")
    except IndexError:
        typer.echo("Invalid index")
        raise typer.Exit(code=1)

@app.command()
def check(index: int = typer.Argument(help="Index of item to mark as done")):
    try:
        item = core.check(index)
        typer.echo(f"Checked: {item.text}")
    except IndexError:
        typer.echo("Invalid index")
        raise typer.Exit(code=1)

@app.command()
def uncheck(index: int = typer.Argument(help="Index of item to be marked as not done")):
    try:
        item = core.uncheck(index)
        typer.echo(f"Unchecked: {item.text}")
    except IndexError:
        typer.echo("Invalid index")
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()