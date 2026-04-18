# Para + Zette

A hybrid **PARA + Zettelkasten** Obsidian vault for building a personal knowledge system.

## Structure

| Folder | Purpose | What goes here |
|--------|---------|----------------|
| `00 - Inbox` | Quick capture | Raw thoughts, unprocessed ideas — review within 48h |
| `01 - Zettelkasten` | Permanent notes | Atomic ideas in your own words (the core of the system) |
| `02 - References` | Source material | Books, articles, courses — organized by type |
| `03 - Areas` | Ongoing responsibilities | Career, health, finance — things you maintain |
| `04 - Projects` | Active work | Time-bound deliverables with clear outcomes |
| `05 - Templates` | Note templates | Reusable formats for each note type |
| `06 - Archives` | Completed items | Finished projects, outdated areas |
| `_Attachments` | Media files | Images, PDFs, diagrams |

## Workflow

```
Capture → Process → Connect → Review
```

1. **Capture** anything into `00 - Inbox` (don't filter yet)
2. **Process** within 48h: create a proper note or discard
3. **Connect** every new note to at least 2 existing notes via `[[links]]`
4. **Review** weekly: revisit random notes, add new connections

## Templates

| Template | Use for | Location |
|----------|---------|----------|
| Fleeting Note | Quick captures in Inbox | `05 - Templates/Fleeting Note.md` |
| Book Note | Book summaries in References | `05 - Templates/Book Note.md` |
| Article Note | Article/web summaries | `05 - Templates/Article Note.md` |
| Permanent Note | Atomic ideas in Zettelkasten | `05 - Templates/Permanent Note.md` |
| Project Note | Active projects | `05 - Templates/Project Note.md` |
| Daily Note | Daily journal | `05 - Templates/Daily Note.md` |

## Recommended Plugins

Install these in Obsidian (`Settings > Community Plugins`):

| Plugin | Why |
|--------|-----|
| **Templater** | Insert templates with dynamic dates and prompts |
| **Dataview** | Query your notes like a database |
| **Calendar** | Visual daily note navigation |
| **Periodic Notes** | Daily/weekly/monthly note automation |

Optional (add later when you need them):
- **Tasks** — Track tasks across all notes
- **Excalidraw** — Visual thinking and diagrams
- **QuickAdd** — Fast note creation with macros

## Obsidian Setup

After opening this vault in Obsidian:

1. **Settings > Files & Links > Default location for new notes** → `00 - Inbox`
2. **Settings > Files & Links > Default location for attachments** → `_Attachments`
3. **Core Plugins > Templates** → Set template folder to `05 - Templates`
4. Install Templater → Set template folder to `05 - Templates`

## Key Principles

- **One idea per note** — If a note has two ideas, split it
- **Write in your own words** — No copy-paste; rephrase to understand
- **Link aggressively** — Every note should connect to at least 2 others
- **Review regularly** — Open random notes weekly and add connections
- **Don't over-organize** — The links matter more than the folders

## Recreating This Vault

Run the setup script to regenerate the structure from scratch:

```bash
python setup_vault.py
```

Or with a custom path:

```bash
python setup_vault.py "/path/to/MyVault"
```
