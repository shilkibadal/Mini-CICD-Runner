import yaml
import time

from git_manager import check_git_status

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from executor import execute_command
from logger import (
    save_report,
    save_log,
    get_build_number,
    save_history
)


console = Console()


def run_pipeline():

    # Load pipeline configuration
    with open("pipeline.yml") as file:
        pipeline = yaml.safe_load(file)


    results = []

    start_time = time.time()
    build_number = get_build_number()


    # Header
    console.print(
        Panel(
            "[bold cyan]🚀 Mini CI/CD Runner[/bold cyan]\n"
            f"Pipeline: {pipeline['name']}"
        )
    )


    # Git Status Check
    git = check_git_status()

    console.print(
        "\n[bold]Git Status[/bold]"
    )


    if git["status"] == "CLEAN":

        console.print(
            "[green]✓ Repository Clean[/green]"
        )

    elif git["status"] == "CHANGES_FOUND":

        console.print(
            "[yellow]⚠ Changes Detected[/yellow]"
        )

    else:

        console.print(
            "[red]✗ Git Error[/red]"
        )


    # Execute Pipeline Steps
    for index, step in enumerate(
        pipeline["steps"],
        start=1
    ):

        console.print(
            f"\n[yellow]Step {index}:[/yellow] {step['name']}"
        )


        result = execute_command(
            step["command"]
        )


        save_log(
            f"{step['name']} : {result['status']}"
        )


        results.append(
            {
                "step": step["name"],
                "status": result["status"]
            }
        )


        if result["status"] == "SUCCESS":

            console.print(
                "[green]✓ SUCCESS[/green]"
            )

        else:

            console.print(
                "[red]✗ FAILED[/red]"
            )

            console.print(
                "[red]Pipeline stopped![/red]"
            )

            break


    # Calculate build time
    end_time = time.time()

    duration = round(
        end_time - start_time,
        2
    )


    # Save build report
    save_report(results)


    # Build Summary Table
    table = Table(
        title="📦 Build Summary"
    )

    table.add_column("Step")
    table.add_column("Status")


    for item in results:

        if item["status"] == "SUCCESS":

            status = "[green]SUCCESS ✓[/green]"

        else:

            status = "[red]FAILED ✗[/red]"


        table.add_row(
            item["step"],
            status
        )


    console.print(table)


    console.print(
        f"\n⏱ Build Time: {duration} seconds"
    )


    # Save Build History
    build_status = "SUCCESS"

    for item in results:

        if item["status"] == "FAILED":

            build_status = "FAILED"


    save_history(
        {
            "build": build_number,
            "status": build_status,
            "time": str(time.ctime()),
            "duration": duration
        }
    )


    console.print(
        f"\n[bold green]Build #{build_number} Completed 🎉[/bold green]"
    )


if __name__ == "__main__":

    run_pipeline()