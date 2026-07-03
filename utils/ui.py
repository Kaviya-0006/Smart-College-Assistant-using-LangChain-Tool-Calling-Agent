"""
utils/ui.py
===========
Terminal UI utilities for the Smart College Assistant.
Provides styled banners, prompts, response formatting, and helper display functions.
"""

import os
import textwrap
from datetime import datetime


# ── ANSI colour helpers ────────────────────────────────────────────────────────

class Color:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"

    # Foreground
    CYAN    = "\033[96m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    RED     = "\033[91m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    WHITE   = "\033[97m"
    GRAY    = "\033[90m"

    # Background
    BG_BLUE  = "\033[44m"
    BG_GREEN = "\033[42m"


def _c(text: str, *codes: str) -> str:
    """Wrap *text* with ANSI codes and auto-reset."""
    return "".join(codes) + text + Color.RESET


# ── Banner & headers ───────────────────────────────────────────────────────────

BANNER = f"""
{Color.CYAN}{Color.BOLD}
╔══════════════════════════════════════════════════════════╗
║          🎓  SMART COLLEGE ASSISTANT AI  🎓              ║
║             Powered by LangChain + Ollama                ║
╚══════════════════════════════════════════════════════════╝
{Color.RESET}"""

EXAMPLE_QUERIES = [
    ("📊", "Attendance",   "I attended 72 classes out of 90. Am I eligible for exams?"),
    ("📝", "Results",      "My marks are 95, 90, 88, 91 and 87. What is my grade?"),
    ("💰", "Fee Balance",  "My course fee is 50000 and I paid 35000. How much is pending?"),
    ("📚", "Library Fine", "I returned a book 8 days late. What is the fine?"),
    ("🏠", "Hostel Fee",   "Hostel fee is 6000/month and I stayed 5 months. Total?"),
    ("🧑‍🎓", "Student Info", "Show information for Student ID 101."),
]

DIVIDER   = _c("─" * 60, Color.GRAY)
THICK_DIV = _c("═" * 60, Color.CYAN)


def clear_screen() -> None:
    """Clear the terminal screen cross-platform."""
    os.system("cls" if os.name == "nt" else "clear")

def print_divider(char="─"):
    """Print a divider line."""
    print(char * 60)

def print_examples():
    """Print example queries."""
    print("\nExample queries:\n")

    for icon, label, example in EXAMPLE_QUERIES:
        print(f"{icon} {label}: {example}")

    print()

def print_banner() -> None:
    """Print the application banner and example queries."""
    print(BANNER)
    print(_c("  What can I help you with today?\n", Color.WHITE, Color.BOLD))

    print(_c("  Example queries you can try:", Color.YELLOW))
    for icon, label, example in EXAMPLE_QUERIES:
        print(f"  {icon}  {_c(label + ':', Color.GREEN, Color.BOLD)} "
              f"{_c(example, Color.GRAY)}")

    print()
    print(_c("  💡  Tip: You can ask multi-step questions in one message!", Color.MAGENTA))
    print(_c("  Type  'exit' or 'quit' to leave.\n", Color.DIM))
    print(THICK_DIV)


# ── Prompt ─────────────────────────────────────────────────────────────────────

def get_user_input() -> str:
    """
    Display a styled input prompt and return the stripped user input.
    Returns 'exit' if the user hits Ctrl-C or Ctrl-D.
    """
    print()
    try:
        user_input = input(_c("  🧑  You › ", Color.CYAN, Color.BOLD)).strip()
    except (EOFError, KeyboardInterrupt):
        return "exit"
    return user_input


# ── Spinner / thinking indicator ───────────────────────────────────────────────

def print_thinking() -> None:
    """Print a visual 'thinking' indicator while the agent is processing."""
    print()
    print(_c("  🤖  Assistant › ", Color.GREEN, Color.BOLD)
          + _c("Thinking …", Color.YELLOW))


# ── Response formatting ────────────────────────────────────────────────────────

def _wrap(text: str, width: int = 70, indent: str = "    ") -> str:
    """Word-wrap *text* and indent every line."""
    lines = text.splitlines()
    wrapped = []
    for line in lines:
        if line.strip() == "":
            wrapped.append("")
        else:
            wrapped.extend(
                textwrap.wrap(line, width=width,
                              initial_indent=indent,
                              subsequent_indent=indent)
            )
    return "\n".join(wrapped)


def print_response(response: str) -> None:
    """
    Pretty-print the agent's final response inside a styled box.

    Parameters
    ----------
    response : str
        The plain-text answer returned by the AgentExecutor.
    """
    print()
    print(DIVIDER)
    print(_c("  🎓  Assistant Response", Color.GREEN, Color.BOLD))
    print(DIVIDER)
    print(_wrap(response))
    print(DIVIDER)


# ── Error display ──────────────────────────────────────────────────────────────

def print_error(message: str) -> None:
    """Display a formatted error message."""
    print()
    print(_c(f"  ❌  Error: {message}", Color.RED, Color.BOLD))


# ── Session footer ─────────────────────────────────────────────────────────────

def print_goodbye() -> None:
    """Print a farewell message when the user exits."""
    print()
    print(THICK_DIV)
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(_c(f"  👋  Session ended at {ts}. Goodbye!", Color.CYAN, Color.BOLD))
    print(THICK_DIV)
    print()


# ── Tool-call trace (handy when verbose=False) ─────────────────────────────────

def print_tool_call(tool_name: str, inputs: dict) -> None:
    """
    Display which tool is being called and with what inputs.

    Parameters
    ----------
    tool_name : str
        Name of the LangChain tool being invoked.
    inputs : dict
        The input arguments passed to the tool.
    """
    print()
    print(_c("  🔧  Invoking tool: ", Color.MAGENTA, Color.BOLD)
          + _c(tool_name, Color.YELLOW, Color.BOLD))
    for key, value in inputs.items():
        print(_c(f"      • {key}: ", Color.GRAY) + str(value))


# ── Quick info box ─────────────────────────────────────────────────────────────

def print_info_box(title: str, lines: list) -> None:
    """
    Render a simple titled info box.

    Parameters
    ----------
    title : str
        Box header text.
    lines : list[str]
        Content lines to display inside the box.

    Example
    -------
    >>> print_info_box("Attendance Result", ["Percentage: 80%", "Status: Eligible"])
    """
    if not lines:
        return
    inner_width = max(len(title), max(len(l) for l in lines)) + 4
    border = "─" * inner_width
    print()
    print(_c(f"  ┌{border}┐", Color.CYAN))
    padded_title = f"  {title.upper()}"
    print(_c(f"  │{padded_title:<{inner_width}}│", Color.CYAN, Color.BOLD))
    print(_c(f"  ├{border}┤", Color.CYAN))
    for line in lines:
        padded_line = f"  {line}"
        print(_c(f"  │{padded_line:<{inner_width}}│", Color.WHITE))
    print(_c(f"  └{border}┘", Color.CYAN))


# ── Module self-test ───────────────────────────────────────────────────────────

if __name__ == "__main__":
    clear_screen()
    print_banner()
    print_thinking()
    print_response(
        "Your attendance is 80.00%.\n"
        "Status: Eligible for Exam\n\n"
        "Your average marks are 90.00.\n"
        "Grade: A  |  Result: Pass\n\n"
        "Pending Fee: Rs.15,000"
    )
    print_info_box(
        "Quick Summary",
        [
            "Attendance : 80.00% -> Eligible",
            "Grade      : A  (Avg 90.00)",
            "Pending Fee: Rs.15,000",
        ]
    )
    print_tool_call(
        "attendance_calculator",
        {"total_classes": 100, "attended_classes": 80}
    )
    print_goodbye()
