from rich import print
from config import settings


def main():
    print("[bold green]Project setup completed![/bold green]")
    print(f"App name: [cyan]{settings.app_name}[/cyan]")
    print(f"Environment: [cyan]{settings.app_env}[/cyan]")
    print(f"Default model: [cyan]{settings.openai_model}[/cyan]")

    if settings.openai_api_key:
        print("[green]OPENAI_API_KEY loaded successfully.[/green]")
    else:
        print("[yellow]OPENAI_API_KEY is not set yet. This is okay for Lesson 0.[/yellow]")


if __name__ == "__main__":
    main()