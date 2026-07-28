import json
import os

from rich.console import Console
from rich.table import Table
from rich.panel import Panel


console = Console()


def show_history():

    file_path = "reports/build_history.json"


    if not os.path.exists(file_path):

        console.print(
            "[red]No build history found[/red]"
        )

        return


    with open(file_path) as file:
        history = json.load(file)


    console.print(
        Panel(
            "[bold cyan]📊 CI/CD Build History[/bold cyan]"
        )
    )


    table = Table()

    table.add_column("Build")
    table.add_column("Status")
    table.add_column("Time")
    table.add_column("Duration")


    for build in history:

        if build["status"] == "SUCCESS":

            status = "[green]SUCCESS ✓[/green]"

        else:

            status = "[red]FAILED ✗[/red]"


        table.add_row(
            f"#{build['build']}",
            status,
            build["time"],
            f"{build['duration']} sec"
        )


    console.print(table)



if __name__ == "__main__":

    show_history()