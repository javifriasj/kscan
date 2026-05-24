"""
kscan gitignore — Generate .gitignore files based on project type
"""

import typer
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Confirm
from rich import box
from rich.table import Table
from rich.text import Text

app = typer.Typer(help="Generate .gitignore files for your project.")
console = Console()

TEMPLATES: dict[str, dict] = {
    "python": {
        "label": "Python",
        "color": "green",
        "emoji": "🐍",
        "content": """# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# Distribution / packaging
.Python
build/
dist/
*.egg-info/
*.egg
MANIFEST

# Virtual environments
.env
.venv
env/
venv/
ENV/

# Pytest / coverage
.pytest_cache/
.coverage
htmlcov/
.tox/

# MyPy
.mypy_cache/
.dmypy.json

# IDE
.idea/
.vscode/
*.swp
*.swo

# Logs
*.log
logs/
""",
    },
    "node": {
        "label": "Node.js",
        "color": "yellow",
        "emoji": "📦",
        "content": """# Dependencies
node_modules/
.npm

# Production build
dist/
build/

# Environment
.env
.env.local
.env.*.local

# Logs
npm-debug.log*
yarn-debug.log*
yarn-error.log*
*.log

# Runtime
.DS_Store
Thumbs.db

# IDE
.idea/
.vscode/
*.swp
""",
    },
    "react": {
        "label": "React",
        "color": "cyan",
        "emoji": "⚛️",
        "content": """# Dependencies
node_modules/
.npm

# Build
build/
dist/

# Environment
.env
.env.local
.env.development.local
.env.test.local
.env.production.local

# Logs
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# OS
.DS_Store
Thumbs.db

# IDE
.idea/
.vscode/
""",
    },
    "java": {
        "label": "Java",
        "color": "red",
        "emoji": "☕",
        "content": """# Compiled class file
*.class

# Log file
*.log

# BlueJ files
*.ctxt

# Package Files
*.jar
*.war
*.nar
*.ear
*.zip
*.tar.gz
*.rar

# Build output
target/
build/
out/

# IDE
.idea/
*.iml
.vscode/
.classpath
.project
.settings/
""",
    },
    "go": {
        "label": "Go",
        "color": "bright_cyan",
        "emoji": "🐹",
        "content": """# Binaries
*.exe
*.exe~
*.dll
*.so
*.dylib

# Test binary
*.test

# Output of go coverage tool
*.out

# Dependency directory
vendor/

# Go workspace
go.work
""",
    },
    "rust": {
        "label": "Rust",
        "color": "bright_red",
        "emoji": "🦀",
        "content": """# Rust build artifacts
/target/
Cargo.lock

# Editor
.idea/
.vscode/

# Logs
*.log
""",
    },
}


@app.command()
def run(
    project_type: str = typer.Argument(..., help="Project type: python, node, react, java, go, rust"),
    output: str = typer.Option(".", "--output", "-o", help="Output directory"),
    force: bool = typer.Option(False, "--force", "-f", help="Overwrite existing .gitignore"),
):
    """
    🎨 Generate a .gitignore file for your project type.

    Examples:

        kscan gitignore python

        kscan gitignore react --output ./my-app

        kscan gitignore node --force
    """
    ptype = project_type.lower()

    if ptype not in TEMPLATES:
        console.print(f"\n[red]❌ Unknown project type: [bold]{ptype}[/bold][/red]")
        console.print("\n[dim]Available types:[/dim]")
        _print_available()
        raise typer.Exit(1)

    template = TEMPLATES[ptype]
    out_dir = Path(output).resolve()
    gitignore_path = out_dir / ".gitignore"

    if gitignore_path.exists() and not force:
        overwrite = Confirm.ask(
            f"\n[yellow]⚠️  .gitignore already exists at {gitignore_path}. Overwrite?[/yellow]"
        )
        if not overwrite:
            console.print("[dim]Cancelled.[/dim]\n")
            raise typer.Exit()

    out_dir.mkdir(parents=True, exist_ok=True)
    gitignore_path.write_text(template["content"].lstrip(), encoding="utf-8")

    console.print(
        Panel(
            f"{template['emoji']}  Generated [bold]{template['label']}[/bold] .gitignore\n"
            f"   [dim]→ {gitignore_path}[/dim]",
            border_style=template["color"],
            padding=(0, 2),
        )
    )
    console.print()


@app.command(name="list")
def list_templates():
    """📋 List all available project type templates."""
    _print_available()


def _print_available():
    table = Table(box=box.SIMPLE, show_header=True, header_style="bold white", border_style="bright_black")
    table.add_column("Type", style="bold")
    table.add_column("Label")
    for key, val in TEMPLATES.items():
        table.add_row(
            Text(key, style=val["color"]),
            f"{val['emoji']}  {val['label']}",
        )
    console.print(table)
