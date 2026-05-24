"""
kscan scan — Analyze lines of code per language in a directory
"""

import typer
from pathlib import Path
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
from rich.text import Text
from collections import defaultdict

app = typer.Typer(help="Analyze lines of code in a directory.")
console = Console()

LANGUAGE_MAP = {
    ".py": ("Python", "green"),
    ".js": ("JavaScript", "yellow"),
    ".ts": ("TypeScript", "blue"),
    ".tsx": ("TypeScript/React", "blue"),
    ".jsx": ("JavaScript/React", "yellow"),
    ".java": ("Java", "red"),
    ".c": ("C", "cyan"),
    ".cpp": ("C++", "cyan"),
    ".h": ("C/C++ Header", "cyan"),
    ".cs": ("C#", "magenta"),
    ".go": ("Go", "cyan"),
    ".rs": ("Rust", "red"),
    ".rb": ("Ruby", "red"),
    ".php": ("PHP", "blue"),
    ".html": ("HTML", "bright_red"),
    ".css": ("CSS", "bright_blue"),
    ".scss": ("SCSS", "magenta"),
    ".json": ("JSON", "bright_yellow"),
    ".yaml": ("YAML", "bright_yellow"),
    ".yml": ("YAML", "bright_yellow"),
    ".sh": ("Shell", "green"),
    ".md": ("Markdown", "white"),
    ".sql": ("SQL", "bright_cyan"),
    ".kt": ("Kotlin", "magenta"),
    ".swift": ("Swift", "red"),
    ".dart": ("Dart", "blue"),
    ".r": ("R", "blue"),
}

IGNORE_DIRS = {
    ".git", "node_modules", "__pycache__", ".venv", "venv",
    "env", ".env", "dist", "build", ".idea", ".vscode",
    "coverage", ".pytest_cache", ".mypy_cache", "eggs",
    ".eggs", "*.egg-info",
}


def count_lines(file_path: Path) -> int:
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            return sum(1 for _ in f)
    except Exception:
        return 0


@app.command()
def run(
    path: str = typer.Argument(".", help="Directory to analyze"),
    sort: str = typer.Option("lines", "--sort", "-s", help="Sort by: lines | files | name"),
    top: int = typer.Option(0, "--top", "-t", help="Show only top N languages (0 = all)"),
):
    """
    📊 Analyze and display lines of code per language in a directory.

    Examples:

        kscan scan .

        kscan scan ./my-project --sort files --top 5
    """
    root = Path(path).resolve()

    if not root.exists() or not root.is_dir():
        console.print(f"[red]❌ Path not found: {root}[/red]")
        raise typer.Exit(1)

    console.print(f"\n[bold]🔍 Scanning[/bold] [cyan]{root}[/cyan]\n")

    stats: dict[str, dict] = defaultdict(lambda: {"lines": 0, "files": 0, "color": "white"})
    total_lines = 0
    total_files = 0
    unknown_lines = 0
    unknown_files = 0

    for file in root.rglob("*"):
        # Skip ignored directories
        if any(part in IGNORE_DIRS for part in file.parts):
            continue
        if not file.is_file():
            continue

        ext = file.suffix.lower()
        lines = count_lines(file)

        if ext in LANGUAGE_MAP:
            lang, color = LANGUAGE_MAP[ext]
            stats[lang]["lines"] += lines
            stats[lang]["files"] += 1
            stats[lang]["color"] = color
            total_lines += lines
            total_files += 1
        else:
            unknown_lines += lines
            unknown_files += 1

    if not stats:
        console.print("[yellow]⚠️  No recognizable source files found.[/yellow]")
        raise typer.Exit()

    # Sort
    sort_key = "lines" if sort == "lines" else ("files" if sort == "files" else None)
    items = sorted(stats.items(), key=lambda x: x[1].get(sort_key, 0) if sort_key else x[0], reverse=(sort_key is not None))

    if top > 0:
        items = items[:top]

    # Table
    table = Table(
        box=box.ROUNDED,
        show_header=True,
        header_style="bold white",
        border_style="bright_black",
        show_lines=False,
        padding=(0, 1),
    )

    table.add_column("Language", style="bold", min_width=20)
    table.add_column("Files", justify="right", style="dim")
    table.add_column("Lines", justify="right")
    table.add_column("Share", justify="right", min_width=12)

    for lang, data in items:
        pct = (data["lines"] / total_lines * 100) if total_lines else 0
        bar_len = int(pct / 5)
        bar = "█" * bar_len + "░" * (20 - bar_len)
        share_text = Text()
        share_text.append(f"{pct:5.1f}% ", style=data["color"])
        share_text.append(bar[:bar_len], style=data["color"])
        share_text.append(bar[bar_len:], style="bright_black")

        table.add_row(
            Text(lang, style=data["color"]),
            str(data["files"]),
            f"{data['lines']:,}",
            share_text,
        )

    console.print(table)

    # Summary
    summary = (
        f"  📁 [bold]{total_files:,}[/bold] files  •  "
        f"📝 [bold]{total_lines:,}[/bold] lines  •  "
        f"🌐 [bold]{len(stats)}[/bold] languages"
    )
    if unknown_files:
        summary += f"  •  ❓ [dim]{unknown_files} unknown[/dim]"

    console.print(Panel(summary, border_style="bright_black", padding=(0, 1)))
    console.print()
