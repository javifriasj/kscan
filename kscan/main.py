"""
KScan - Developer CLI toolkit
Commands: scan, gitignore
"""

import typer
from . import scanner
from . import gitignore

app = typer.Typer(
    name="kscan",
    help="🔍 KScan — Developer CLI toolkit by javifriasj",
    add_completion=False,
)

app.add_typer(scanner.app, name="scan")
app.add_typer(gitignore.app, name="gitignore")


def main():
    app()
