"""
Mini Shell - A Custom Terminal Emulator
========================================
A beginner-friendly yet professional shell implementation
built entirely using Python's standard library.
"""

import os
import sys
import platform


# ─────────────────────────────────────────
#  ANSI Color Codes
# ─────────────────────────────────────────

class Color:
    """ANSI escape codes for terminal colors."""
    GREEN   = "\033[92m"
    CYAN    = "\033[96m"
    RED     = "\033[91m"
    YELLOW  = "\033[93m"
    BOLD    = "\033[1m"
    RESET   = "\033[0m"


def colorize(text: str, color: str) -> str:
    """Wrap text in a color code and reset after."""
    return f"{color}{text}{Color.RESET}"


# ─────────────────────────────────────────
#  Command History
# ─────────────────────────────────────────

command_history: list[str] = []


def record(command: str) -> None:
    """Append a non-empty command to the history list."""
    if command.strip():
        command_history.append(command.strip())


# ─────────────────────────────────────────
#  Core Commands
# ─────────────────────────────────────────

def cmd_pwd() -> None:
    """Print the current working directory."""
    print(colorize(os.getcwd(), Color.CYAN))


def cmd_ls() -> None:
    """List all files and folders in the current directory."""
    try:
        entries = os.listdir(".")
        if not entries:
            print(colorize("(empty directory)", Color.YELLOW))
            return

        for entry in sorted(entries):
            full_path = os.path.join(".", entry)
            if os.path.isdir(full_path):
                # Directories shown in bold cyan with a trailing slash
                print(colorize(f"  {entry}/", Color.CYAN + Color.BOLD))
            else:
                print(f"  {entry}")
    except PermissionError:
        print(colorize("Error: Permission denied.", Color.RED))


def cmd_cd(path: str) -> None:
    """Change the current working directory to the given path."""
    if not path:
        # Default to the user's home directory when no path is given
        path = os.path.expanduser("~")

    try:
        os.chdir(path)
    except FileNotFoundError:
        print(colorize(f"Error: Directory '{path}' not found.", Color.RED))
    except NotADirectoryError:
        print(colorize(f"Error: '{path}' is not a directory.", Color.RED))
    except PermissionError:
        print(colorize(f"Error: Permission denied for '{path}'.", Color.RED))


def cmd_mkdir(folder: str) -> None:
    """Create a new directory (including intermediate ones)."""
    if not folder:
        print(colorize("Usage: mkdir <folder_name>", Color.YELLOW))
        return

    try:
        os.makedirs(folder, exist_ok=False)
        print(colorize(f"Directory '{folder}' created.", Color.GREEN))
    except FileExistsError:
        print(colorize(f"Error: '{folder}' already exists.", Color.RED))
    except OSError as e:
        print(colorize(f"Error: {e}", Color.RED))


def cmd_touch(filename: str) -> None:
    """Create a new empty file (or update its timestamp if it exists)."""
    if not filename:
        print(colorize("Usage: touch <file_name>", Color.YELLOW))
        return

    try:
        # 'a' mode creates the file if missing without truncating it
        with open(filename, "a"):
            os.utime(filename, None)
        print(colorize(f"File '{filename}' created/updated.", Color.GREEN))
    except OSError as e:
        print(colorize(f"Error: {e}", Color.RED))


def cmd_history() -> None:
    """Display all previously entered commands with index numbers."""
    if not command_history:
        print(colorize("No commands in history yet.", Color.YELLOW))
        return

    for index, entry in enumerate(command_history, start=1):
        print(f"  {colorize(str(index).rjust(3), Color.YELLOW)}  {entry}")


def cmd_clear() -> None:
    """Clear the terminal screen (cross-platform)."""
    # 'cls' for Windows, 'clear' for Unix/macOS
    os.system("cls" if platform.system() == "Windows" else "clear")


# ─────────────────────────────────────────
#  Prompt Builder
# ─────────────────────────────────────────

def build_prompt() -> str:
    """
    Build the shell prompt string.
    Format:  mini-shell  ~/some/path  $
    """
    cwd = os.getcwd()

    # Replace the home directory prefix with '~' for brevity
    home = os.path.expanduser("~")
    if cwd.startswith(home):
        cwd = "~" + cwd[len(home):]

    shell_label = colorize("mini-shell", Color.BOLD)
    path_label  = colorize(cwd, Color.GREEN + Color.BOLD)
    dollar      = colorize("$", Color.YELLOW + Color.BOLD)

    return f"{shell_label}  {path_label}  {dollar} "


# ─────────────────────────────────────────
#  Input Parser
# ─────────────────────────────────────────

def parse_input(raw: str) -> tuple[str, str]:
    """
    Split raw user input into a command and its argument.

    Returns:
        (command, argument) — argument is an empty string if none given.
    """
    parts = raw.strip().split(maxsplit=1)
    command  = parts[0].lower() if parts else ""
    argument = parts[1] if len(parts) > 1 else ""
    return command, argument


# ─────────────────────────────────────────
#  Command Dispatcher
# ─────────────────────────────────────────

def dispatch(command: str, argument: str) -> bool:
    """
    Route a parsed command to its handler function.

    Returns:
        False when the shell should exit, True otherwise.
    """
    if command == "pwd":
        cmd_pwd()

    elif command == "ls":
        cmd_ls()

    elif command == "cd":
        cmd_cd(argument)

    elif command == "mkdir":
        cmd_mkdir(argument)

    elif command == "touch":
        cmd_touch(argument)

    elif command == "history":
        cmd_history()

    elif command == "clear":
        cmd_clear()

    elif command == "exit":
        print(colorize("Goodbye! Exiting Mini Shell.", Color.CYAN))
        return False

    elif command == "help":
        show_help()

    elif command == "":
        pass  # User pressed Enter on an empty line — do nothing

    else:
        print(colorize(f"'{command}' is not a recognized command. Type 'help' for a list.", Color.RED))

    return True  # Keep the shell running


# ─────────────────────────────────────────
#  Help Menu
# ─────────────────────────────────────────

def show_help() -> None:
    """Display a formatted help menu of all available commands."""
    commands = [
        ("pwd",            "Print the current working directory"),
        ("ls",             "List files and folders in the current directory"),
        ("cd <path>",      "Change the current directory"),
        ("mkdir <folder>", "Create a new folder"),
        ("touch <file>",   "Create a new empty file"),
        ("history",        "Show previously entered commands"),
        ("clear",          "Clear the terminal screen"),
        ("help",           "Show this help menu"),
        ("exit",           "Exit Mini Shell"),
    ]

    print()
    print(colorize("  Available Commands", Color.BOLD + Color.CYAN))
    print(colorize("  " + "─" * 40, Color.CYAN))
    for cmd, desc in commands:
        print(f"  {colorize(cmd.ljust(20), Color.GREEN)}{desc}")
    print()


# ─────────────────────────────────────────
#  Startup Banner
# ─────────────────────────────────────────

def show_banner() -> None:
    """Print the welcome banner when the shell starts."""
    banner = r"""
  ╔══════════════════════════════════════╗
  ║        Mini Shell  v1.0             ║
  ║    A Custom Python Terminal         ║
  ╚══════════════════════════════════════╝
    """
    print(colorize(banner, Color.GREEN + Color.BOLD))
    print(colorize("  Type 'help' to see available commands.", Color.YELLOW))
    print(colorize("  Type 'exit' to quit.\n", Color.YELLOW))


# ─────────────────────────────────────────
#  Main Loop
# ─────────────────────────────────────────

def main() -> None:
    """Entry point — runs the interactive shell loop."""
    show_banner()

    while True:
        try:
            # Display prompt and read user input
            raw_input = input(build_prompt())

        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully without crashing
            print(colorize("\n  (Use 'exit' to quit Mini Shell)", Color.YELLOW))
            continue

        except EOFError:
            # Handle Ctrl+D (end of file) gracefully
            print(colorize("\nGoodbye!", Color.CYAN))
            sys.exit(0)

        # Record the command in history before executing
        record(raw_input)

        # Parse and dispatch the command
        command, argument = parse_input(raw_input)
        should_continue   = dispatch(command, argument)

        if not should_continue:
            sys.exit(0)


# ─────────────────────────────────────────
#  Entry Point Guard
# ─────────────────────────────────────────

if __name__ == "__main__":
    main()
