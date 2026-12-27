"""
ui.py: how things look in the terminal.

KEY IDEA: the model and the user need different views of the same result.
The model gets the plain string from run_tool(); the user gets a tree and
colors. Nothing in this file changes what the model sees.
"""

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.text import Text
from rich.tree import Tree

console = Console()


def show_tool(name: str, arguments: dict, result: str) -> None:
    """Show which tool ran, and its result in a readable form."""
    path = str(arguments.get("path", "."))
    console.print(Text(f"\n● {name}({path})", style="bold yellow"))

    if result.startswith("Error:"):
        console.print(Text(result, style="red"))
    elif name == "list_files":
        console.print(file_tree(path, result))
    else:
        # a whole file would flood the screen, so only show its size
        console.print(Text(f"└── {len(result.splitlines())} lines", style="dim"))


def file_tree(path: str, listing: str) -> Tree:
    """Turn the text from list_files (one name per line) into a tree."""
    # Text() prints names literally; a plain str like "[id].js" would be
    # read by rich as a style tag
    tree = Tree(Text(path, style="bold blue"), guide_style="dim")
    names = listing.splitlines()
    # folders first: False sorts before True
    for name in sorted(names, key=lambda n: (not n.endswith("/"), n)):
        tree.add(Text(name, style="bold blue" if name.endswith("/") else ""))
    return tree


def show_answer(text: str) -> None:
    """Show the model's answer, with its Markdown rendered."""
    console.print()
    console.print(Panel(Markdown(text), title="Agent", title_align="left", border_style="green"))
