#!/usr/bin/env python3
"""
setup_vault.py — Bootstrap a hybrid PARA + Zettelkasten Obsidian vault.

Creates the folder structure, templates, and example notes.
Safe to run multiple times (idempotent).

Usage:
    python setup_vault.py                    # Creates vault in current directory
    python setup_vault.py /path/to/vault     # Creates vault at specified path
    python setup_vault.py --help             # Show help
"""

import argparse
import sys
from pathlib import Path
from datetime import datetime

# ---------------------------------------------------------------------------
# Color output (works without external dependencies)
# ---------------------------------------------------------------------------

try:
    from rich.console import Console
    from rich.panel import Panel

    console = Console()

    def success(msg: str) -> None:
        console.print(f"[bold green]  {msg}[/]")

    def info(msg: str) -> None:
        console.print(f"[cyan]  {msg}[/]")

    def heading(msg: str) -> None:
        console.print(Panel(msg, style="bold blue"))

    def warn(msg: str) -> None:
        console.print(f"[yellow]  {msg}[/]")

except ImportError:
    # Fallback: plain print with ANSI codes (works on most terminals)
    def _ansi(code: int, msg: str) -> str:
        return f"\033[{code}m{msg}\033[0m"

    def success(msg: str) -> None:
        print(_ansi(32, f"  {msg}"))

    def info(msg: str) -> None:
        print(_ansi(36, f"  {msg}"))

    def heading(msg: str) -> None:
        print(f"\n{'=' * 50}")
        print(_ansi(1, f"  {msg}"))
        print(f"{'=' * 50}\n")

    def warn(msg: str) -> None:
        print(_ansi(33, f"  {msg}"))


# ---------------------------------------------------------------------------
# Folder structure
# ---------------------------------------------------------------------------

FOLDERS = [
    "00 - Inbox",
    "01 - Zettelkasten",
    "02 - References/Books",
    "02 - References/Articles",
    "02 - References/Courses",
    "03 - Areas",
    "04 - Projects",
    "05 - Templates",
    "06 - Archives",
    "_Attachments",
]

# ---------------------------------------------------------------------------
# Templates
# ---------------------------------------------------------------------------

TODAY = datetime.now().strftime("%Y-%m-%d")

TEMPLATES: dict[str, str] = {
    "05 - Templates/Fleeting Note.md": """\
---
created: "{{date:YYYY-MM-DD}}"
tags: [fleeting]
type: fleeting
---

# {{title}}

> Quick thought — process this into a permanent note or discard within 48h.

## Capture


## Source
<!-- Where did this idea come from? -->

## Next action
- [ ] Process into permanent note
- [ ] Link to existing notes
- [ ] Discard if not valuable
""",
    "05 - Templates/Book Note.md": """\
---
title: "{{title}}"
author: ""
year: "{{date:YYYY}}"
created: "{{date:YYYY-MM-DD}}"
tags: [book]
type: literature
status: reading
rating:
---

# {{title}}

## Main Ideas

## Chapter Notes

### Chapter 1
-

## Key Insights

## Applications
- [ ]

## Atomic Notes Extracted
-

## Quotes
>
""",
    "05 - Templates/Permanent Note.md": """\
---
created: "{{date:YYYY-MM-DD}}"
tags: [idea]
type: permanent
status: draft
source: ""
related: []
---

# {{title}}

## Core Idea
<!-- One clear sentence. If you need more, split into multiple notes. -->


## Why It Matters


## Evidence / Examples


## Related
- [[ ]]

## Source
""",
    "05 - Templates/Article Note.md": """\
---
title: "{{title}}"
author: ""
url: ""
created: "{{date:YYYY-MM-DD}}"
tags: [article]
type: literature
---

# {{title}}

## Summary

## Key Points
-

## My Reactions

## Atomic Notes Extracted
-
""",
    "05 - Templates/Project Note.md": """\
---
created: "{{date:YYYY-MM-DD}}"
tags: [project]
type: project
status: active
deadline: ""
---

# {{title}}

## Outcome
<!-- What does "done" look like? -->

## Tasks
- [ ]

## Notes & Decisions


## Resources
-
""",
    "05 - Templates/Daily Note.md": """\
---
created: "{{date:YYYY-MM-DD}}"
tags: [daily]
type: daily
---

# {{date:dddd, MMMM D, YYYY}}

## Focus Today
-

## Tasks
- [ ]

## Notes


## End of Day
""",
}

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def create_vault(vault_path: Path) -> None:
    heading(f"Creating vault at: {vault_path.resolve()}")

    # Create folders
    for folder in FOLDERS:
        path = vault_path / folder
        path.mkdir(parents=True, exist_ok=True)
        if not any(path.iterdir()):
            # Add .gitkeep so empty folders are tracked by git
            (path / ".gitkeep").touch(exist_ok=True)
        info(f"Folder: {folder}")

    # Create templates
    for rel_path, content in TEMPLATES.items():
        file_path = vault_path / rel_path
        if file_path.exists():
            warn(f"Exists (skipped): {rel_path}")
        else:
            file_path.write_text(content, encoding="utf-8")
            success(f"Created: {rel_path}")

    # Remove .gitkeep from folders that now have files
    for folder in FOLDERS:
        path = vault_path / folder
        gitkeep = path / ".gitkeep"
        if gitkeep.exists() and len(list(path.iterdir())) > 1:
            gitkeep.unlink()

    print()
    success(f"Vault ready at: {vault_path.resolve()}")
    print()
    info("Next steps:")
    info("  1. Open Obsidian and select 'Open folder as vault'")
    info(f"     Path: {vault_path.resolve()}")
    info("  2. Set default note location to '00 - Inbox'")
    info("  3. Set attachment folder to '_Attachments'")
    info("  4. Set template folder to '05 - Templates'")
    info("  5. Install plugins: Templater, Dataview, Calendar")
    print()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Bootstrap a hybrid PARA + Zettelkasten Obsidian vault.",
        epilog="Run without arguments to create the vault in the current directory.",
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Path where the vault will be created (default: current directory)",
    )
    args = parser.parse_args()

    vault_path = Path(args.path).resolve()

    if not vault_path.exists():
        vault_path.mkdir(parents=True)

    create_vault(vault_path)


if __name__ == "__main__":
    main()
