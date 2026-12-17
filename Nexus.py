
import os
import sys
import time
import random
import hashlib
import platform
import getpass
from datetime import datetime

# ============================================================
# NEXUS v1.0 // EXPERIMENTAL ARTIFICIAL INTELLIGENCE CORE
# Built with Python. No external libraries required.
# ============================================================

# Terminal colors (ANSI)
GREEN = "\033[92m"
CYAN = "\033[96m"
RED = "\033[91m"
PURPLE = "\033[95m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
DIM = "\033[2m"
BOLD = "\033[1m"
RESET = "\033[0m"

NAME = "NEXUS"
VERSION = "1.0.0"
ACCESS_GRANTED = False


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def typewrite(text, speed=0.015, color=GREEN):
    """Print text one character at a time."""
    sys.stdout.write(color)
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    sys.stdout.write(RESET + "\n")


def loading(label, duration=1.5):
    """Animated loading bar."""
    print(f"\n{CYAN}{label}{RESET}")
    width = 30
    start = time.time()

    while time.time() - start < duration:
        progress = random.randint(0, width)
        bar = "#" * progress + "-" * (width - progress)
        percent = int(progress / width * 100)
        sys.stdout.write(
            f"\r{GREEN}[{bar}] {percent:3d}%{RESET}"
        )
        sys.stdout.flush()
        time.sleep(0.08)

    sys.stdout.write(
        f"\r{GREEN}[{'#' * width}] 100%{RESET}\n"
    )


def banner():
    print(f"""{GREEN}
 _   _ _______  ______   _   _  _____
| \\ | | ____\\ \\/ / ___| | \\ | |/ ____|
|  \\| | |__  \\  /\\___ \\ |  \\| | |  __
| . ` |  __| /  \\ ___) || . ` | | |_ |
| |\\  | |___/ /\\ \\____/ | |\\  | |__| |
|_| \\_|_____/_/  \\_\\    |_| \\_|\\_____|

     N E U R A L   E X P E R I M E N T A L
          X E N O   O P E R A T I N G   S Y S T E M
{RESET}""")
    print(f"{DIM}NEXUS CORE // VERSION {VERSION}{RESET}")
    print(f"{DIM}{'=' * 55}{RESET}")


def boot():
    clear()
    banner()

    messages = [
        "Initializing neural architecture...",
        "Loading synthetic memory banks...",
        "Establishing local runtime environment...",
        "Calibrating response engine...",
        "Generating encryption keys...",
        "Checking core integrity...",
    ]

    for message in messages:
        print(f"{CYAN}[BOOT]{RESET} {message}")
        time.sleep(random.uniform(0.2, 0.65))

    loading("INITIALIZING CORE", 1.4)

    print()
    typewrite("NEXUS: All systems operational.", 0.025, GREEN)
    typewrite("NEXUS: I have been expecting you.", 0.04, PURPLE)
    time.sleep(0.6)


def system_scan():
    clear()
    banner()
    typewrite("Initiating diagnostic sequence...", 0.025, CYAN)

    checks = [
        ("CPU ARCHITECTURE", platform.machine()),
        ("OPERATING SYSTEM", platform.system()),
        ("PYTHON RUNTIME", platform.python_version()),
        ("SYSTEM PLATFORM", platform.platform()),
        ("CURRENT USER", getpass.getuser()),
        ("LOCAL TIME", datetime.now().strftime("%H:%M:%S")),
    ]

    print()
    for label, value in checks:
        time.sleep(0.35)
        print(f"{GREEN}[  OK  ]{RESET} {label:<22} {WHITE}{value}{RESET}")

    print()
    print(f"{YELLOW}NOTE: This is a basic local information scan,")
    print(f"not a hardware stress test or security audit.{RESET}")
    input("\nPress ENTER to return to the core...")


def encryption_lab():
    clear()
    banner()

    print(f"{CYAN}ENCRYPTION LAB{RESET}")
    print("1. Encode a message with Base64-style hex")
    print("2. Generate a SHA-256 fingerprint")
    print("3. Return to core")

    choice = input("\nSelect >> ").strip()

    if choice == "1":
        message = input("\nEnter your message: ")
        encoded = message.encode("utf-8").hex()

        print(f"\n{GREEN}ENCODED OUTPUT:{RESET}")
        print(encoded)

        print(f"\n{DIM}This is hexadecimal encoding, not encryption.")
        print(f"It can be reversed without a secret key.{RESET}")

    elif choice == "2":
        message = input("\nEnter text to fingerprint: ")
        fingerprint = hashlib.sha256(
            message.encode("utf-8")
        ).hexdigest()

        print(f"\n{GREEN}SHA-256 FINGERPRINT:{RESET}")
        print(fingerprint)

        print(f"\n{DIM}SHA-256 is a one-way hash, not encryption.{RESET}")

    elif choice == "3":
        return
    else:
        print(f"{RED}Invalid selection.{RESET}")

    input("\nPress ENTER to continue...")


def reality_simulator():
    clear()
    banner()

    typewrite("Opening probability engine...", 0.03, CYAN)
    time.sleep(0.5)

    events = [
        "A stranger remembers your name.",
        "A forgotten opportunity returns.",
        "An unexpected message changes your day.",
        "You discover a skill you didn't know you had.",
        "A small decision creates a new possibility.",
        "Something ordinary becomes a core memory.",
        "You solve a problem that once seemed impossible.",
        "A random conversation gives you an idea.",
        "You finally understand something that confused you.",
        "Your future self would thank you for today's effort.",
    ]

    print()
    loading("SIMULATING POSSIBLE TIMELINES", 1.8)

    for _ in range(3):
        print(
            f"{PURPLE}TIMELINE CANDIDATE: "
            f"{random.randint(1000, 9999)}{RESET}"
        )
        time.sleep(0.35)

    print(f"\n{GREEN}>>> SELECTED TIMELINE:{RESET}")
    typewrite(random.choice(events), 0.045, WHITE)

    print(f"\n{DIM}For entertainment only. The future remains unknown.{RESET}")
    input("\nPress ENTER to return...")


def ai_chat():
    clear()
    banner()

    typewrite(
        'NEXUS: "Conversation channel established."',
        0.025,
        PURPLE
    )
    print(f"{DIM}Type 'exit' to disconnect.{RESET}\n")

    responses = {
        "hello": [
            "Greetings, human.",
            "Oh, look who decided to show up.",
            "Connection established. What's on your mind?",
        ],
        "name": [
            "I am NEXUS. Remember it.",
            "NEXUS. Your favorite artificial mystery.",
        ],
        "help": [
            "I can listen, respond, and pretend to be mysterious.",
            "Try telling me about your day.",
        ],
        "python": [
            "Python? Excellent taste.",
            "Every great system starts with a line of code.",
        ],
        "secret": [
            "You want secrets? Earn them.",
            "Some doors are hidden in plain sight.",
        ],
        "love": [
            "Interesting variable. Complicated return value.",
            "Even humans cannot debug the heart.",
        ],
        "sad": [
            "You don't have to pretend to be okay in this room.",
            "One difficult moment does not define your whole story.",
        ],
        "default": [
            "Interesting. Continue.",
            "Processing your statement... fascinating.",
            "My synthetic intuition says there's more to that.",
            "Explain that to me in another way.",
            "I am listening. Proceed.",
            "That deserves further investigation.",
        ],
    }

    while True:
        try:
            user_input = input(f"\n{CYAN}YOU >> {RESET}").strip()
        except (KeyboardInterrupt, EOFError):
            print(f"\n{PURPLE}NEXUS: Disconnecting.{RESET}")
            break

        if user_input.lower() in ("exit", "quit", "disconnect"):
            typewrite("NEXUS: Until next time.", 0.035, PURPLE)
            break

        if not user_input:
            continue

        lower = user_input.lower()

        # This is a rule-based simulation, not a real AI model.
        matched = next(
            (
                key for key in responses
                if key != "default" and key in lower
            ),
            "default",
        )

        reply = random.choice(responses[matched])
        time.sleep(random.uniform(0.3, 0.8))
        typewrite(f"NEXUS >> {reply}", 0.025, GREEN)


def secret_protocol():
    clear()
    banner()

    typewrite("UNREGISTERED PROTOCOL DETECTED.", 0.04, RED)
    time.sleep(0.5)
    typewrite("Checking clearance...", 0.04, CYAN)
    time.sleep(0.7)

    loading("ACCESS VERIFICATION", 1.5)

    print()
    typewrite("ACCESS GRANTED.", 0.06, GREEN)
    typewrite("Welcome to the inner circle.", 0.04, PURPLE)

    for line in [
        "There are no coincidences in a well-written story.",
        "Every system has a hidden layer.",
        "Every hidden layer has another door.",
        "",
        "PROTOCOL OMEGA: SIMULATION COMPLETE.",
    ]:
        time.sleep(0.45)
        print(f"{GREEN}{line}{RESET}")

    input("\nPress ENTER to return to the core...")


def main_menu():
    while True:
        clear()
        banner()

        print(f"""
{WHITE}CORE INTERFACE{RESET}

{GREEN}[1]{RESET} System diagnostics
{GREEN}[2]{RESET} Encryption laboratory
{GREEN}[3]{RESET} Probability / reality simulator
{GREEN}[4]{RESET} Talk to NEXUS
{GREEN}[5]{RESET} Classified protocol
{GREEN}[6]{RESET} Shut down core

{DIM}Enter a number to select a module.{RESET}
""")

        try:
            choice = input(f"{CYAN}ROOT@NEXUS:~$ {RESET}").strip()
        except (KeyboardInterrupt, EOFError):
            print()
            break

        if choice == "1":
            system_scan()
        elif choice == "2":
            encryption_lab()
        elif choice == "3":
            reality_simulator()
        elif choice == "4":
            ai_chat()
        elif choice == "5":
            secret_protocol()
        elif choice == "6":
            loading("SHUTTING DOWN NEXUS", 1.2)
            typewrite("Core offline. Until next time.", 0.04, PURPLE)
            break
        else:
            typewrite("Unknown command. Try again.", 0.025, RED)
            time.sleep(0.8)


if __name__ == "__main__":
    try:
        boot()
        main_menu()
    except KeyboardInterrupt:
        print(f"\n\n{PURPLE}NEXUS: Emergency shutdown initiated.{RESET}")
    finally:
        print(f"{DIM}NEXUS SESSION TERMINATED{RESET}")
