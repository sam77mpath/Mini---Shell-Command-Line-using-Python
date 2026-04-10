# Mini Shell — Custom Python Terminal

A lightweight, fully functional terminal emulator built entirely with Python's **standard library** — no external packages required.

---

## Description

Mini Shell mimics the behaviour of a real Unix/Linux shell, letting you navigate your file system, manage files and folders, and track your command history — all from a colourful, interactive prompt. It is designed to be clean, beginner-friendly, and easy to extend.

---

## Features

| Feature | Command | Description |
|---|---|---|
| Current directory | `pwd` | Prints the full path of your working directory |
| List contents | `ls` | Lists all files and folders (folders highlighted in cyan) |
| Change directory | `cd <path>` | Navigates to a given path; `cd` alone goes to home |
| Create folder | `mkdir <folder>` | Creates a new directory (supports nested paths) |
| Create file | `touch <file>` | Creates an empty file or updates its timestamp |
| Command history | `history` | Shows a numbered list of all previous commands |
| Clear screen | `clear` | Clears the terminal (works on Windows and Unix) |
| Help menu | `help` | Displays all available commands with descriptions |
| Exit | `exit` | Exits Mini Shell cleanly |

**Advanced features:**

- Coloured prompt — green path, yellow `$` symbol
- Directories shown in bold cyan in `ls` output
- Graceful handling of `Ctrl+C` (KeyboardInterrupt) and `Ctrl+D` (EOFError)
- Descriptive, colour-coded error messages for every command
- Home directory abbreviated to `~` in the prompt
- Modular design — each command lives in its own function

---

## Project Structure

```
mini-shell/
├── shell.py      # Main shell program
└── README.md     # Project documentation
```

---

## Requirements

- Python 3.10 or higher (uses `list[str]` and `tuple[str, str]` type hints)
- No third-party libraries — only the standard library (`os`, `sys`, `platform`)

---

## How to Run

1. Clone or download this project.
2. Open a terminal and navigate to the `mini-shell/` folder.
3. Run the shell with:

```bash
python shell.py
```

You will see the welcome banner and an interactive prompt immediately.

---

## Example Session

```
  ╔══════════════════════════════════════╗
  ║        Mini Shell  v1.0             ║
  ║    A Custom Python Terminal         ║
  ╚══════════════════════════════════════╝

  Type 'help' to see available commands.
  Type 'exit' to quit.

mini-shell  ~/Desktop  $ pwd
/Users/yourname/Desktop

mini-shell  ~/Desktop  $ mkdir my_project
Directory 'my_project' created.

mini-shell  ~/Desktop  $ cd my_project

mini-shell  ~/Desktop/my_project  $ touch main.py
File 'main.py' created/updated.

mini-shell  ~/Desktop/my_project  $ ls
  main.py

mini-shell  ~/Desktop/my_project  $ cd ..

mini-shell  ~/Desktop  $ history
    1  pwd
    2  mkdir my_project
    3  cd my_project
    4  touch main.py
    5  ls
    6  cd ..

mini-shell  ~/Desktop  $ exit
Goodbye! Exiting Mini Shell.
```

---

## Error Handling Examples

```bash
mini-shell  ~  $ cd nonexistent_folder
Error: Directory 'nonexistent_folder' not found.

mini-shell  ~  $ mkdir
Usage: mkdir <folder_name>

mini-shell  ~  $ foo
'foo' is not a recognized command. Type 'help' for a list.
```

---

## How It Works (Code Overview)

| Module / Section | Purpose |
|---|---|
| `Color` class | Holds ANSI escape codes for coloured output |
| `colorize()` | Wraps any string in a colour and resets after |
| `record()` | Appends every command to the history list |
| `cmd_*` functions | One function per shell command — single responsibility |
| `build_prompt()` | Constructs the coloured shell prompt string |
| `parse_input()` | Splits raw input into `(command, argument)` |
| `dispatch()` | Routes the command to its handler; returns `False` to exit |
| `show_help()` | Prints a formatted table of all commands |
| `show_banner()` | Displays the welcome banner on startup |
| `main()` | The main loop — reads input, records, parses, dispatches |

---

## Extending Mini Shell

You can add new commands in three simple steps:

1. Write a new `cmd_yourcommand()` function.
2. Add an `elif command == "yourcommand":` branch in `dispatch()`.
3. Add a row for it in `show_help()`.

---

## License

This project is released for educational purposes. Feel free to use, modify, and share it.
