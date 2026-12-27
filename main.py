
import hashlib
import secrets
import string
import platform
import ipaddress
from pathlib import Path
from urllib.parse import urlparse
from datetime import datetime

CYAN = "\033[96m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"


def banner():
    print(CYAN + r"""
 ______ __________ _____  ____
|___  /|  ____|  __ \_   _|/ __ \
   / / | |__  | |__) || || |  | |
  / /  |  __| |  _  / | || |  | |
 / /__ | |____| | \ \_| || |__| |
/_____||______|_|  \_\_____\___\_\

       CYBERSECURITY TOOLKIT
            VERSION 2.1
""" + RESET)

    print("=" * 50)
    print(" Developer: ZERIQ")
    print(" Mode: Defensive Security")
    print("=" * 50)


def password_checker():
    print("\nUse a fictional password only.")
    password = input("Enter sample password: ")

    checks = {
        "Minimum 15 characters": len(password) >= 15,
        "Uppercase letters": any(c.isupper() for c in password),
        "Lowercase letters": any(c.islower() for c in password),
        "Numbers": any(c.isdigit() for c in password),
        "Symbols": any(not c.isalnum() for c in password)
    }

    for name, passed in checks.items():
        if passed:
            print(GREEN + "[PASS] " + name + RESET)
        else:
            print(RED + "[FAIL] " + name + RESET)

    print(f"\nComplexity score: {sum(checks.values())}/5")
    print("Complexity alone does not guarantee security.")


def password_generator():
    try:
        length = int(input("Password length (16-128): "))

        if not 16 <= length <= 128:
            print(RED + "Invalid length." + RESET)
            return

        characters = (
            string.ascii_letters
            + string.digits
            + string.punctuation
        )

        password = "".join(
            secrets.choice(characters)
            for _ in range(length)
        )

        print(GREEN + "\nGenerated password:" + RESET)
        print(password)
        print("Do not use passwords displayed on stream.")

    except ValueError:
        print(RED + "Enter a valid number." + RESET)


def hash_generator():
    text = input("Enter sample text: ")
    result = hashlib.sha256(text.encode()).hexdigest()

    print(GREEN + "\nSHA-256 Hash:" + RESET)
    print(result)


def file_integrity():
    path = Path(input("Sample file path: ")).expanduser()

    try:
        hasher = hashlib.sha256()

        with path.open("rb") as file:
            for chunk in iter(lambda: file.read(65536), b""):
                hasher.update(chunk)

        result = hasher.hexdigest()

        print("\nSHA-256:", result)

        expected = input("Expected hash (optional): ").strip()

        if expected:
            if result == expected.lower():
                print(GREEN + "[+] Hash matches." + RESET)
            else:
                print(RED + "[!] Hash mismatch." + RESET)

    except OSError:
        print(RED + "Unable to read file." + RESET)


def url_analyzer():
    url = input("Enter sample URL: ").strip()

    try:
        parsed = urlparse(url)
        host = parsed.hostname

        if not host or parsed.scheme not in ("http", "https"):
            print("Invalid HTTP or HTTPS URL.")
            return

        print("\nProtocol:", parsed.scheme)
        print("Domain:", host)

        warnings = []

        if parsed.scheme != "https":
            warnings.append("URL does not use HTTPS.")

        if parsed.username is not None:
            warnings.append("URL contains user information.")

        if "xn--" in host:
            warnings.append("Internationalized domain detected.")

        if len(url) > 150:
            warnings.append("Unusually long URL.")

        try:
            ipaddress.ip_address(host)
            warnings.append("IP address used instead of domain.")
        except ValueError:
            pass

        if warnings:
            for warning in warnings:
                print(YELLOW + "[!] " + warning + RESET)
        else:
            print(GREEN + "No basic warning signs detected." + RESET)

        print("This does not guarantee website safety.")
        print("No network requests were made.")

    except ValueError:
        print(RED + "Invalid URL." + RESET)


def file_metadata():
    path = Path(input("Sample file path: ")).expanduser()

    try:
        info = path.stat()

        print("\nFile name:", path.name)
        print("Size:", info.st_size, "bytes")
        print("Extension:", path.suffix or "None")
        print("Modified:", datetime.fromtimestamp(info.st_mtime))

    except OSError:
        print(RED + "Unable to access file." + RESET)


def system_info():
    print(CYAN + "\nSYSTEM INFORMATION" + RESET)

    print("Operating system:", platform.system())
    print("Architecture:", platform.machine())
    print("Python version:", platform.python_version())


def security_checklist():
    questions = [
        "Is two-factor authentication enabled?",
        "Are your applications updated?",
        "Do you use unique passwords?",
        "Are important files backed up?",
        "Is your device protected by a screen lock?"
    ]

    score = 0

    for question in questions:
        answer = input(question + " (y/n): ").lower().strip()

        if answer == "y":
            score += 1

    print(f"\nSecurity checklist score: {score}/5")
    print("This is not a professional security audit.")


def main():
    tools = {
        "1": password_checker,
        "2": password_generator,
        "3": hash_generator,
        "4": file_integrity,
        "5": url_analyzer,
        "6": file_metadata,
        "7": system_info,
        "8": security_checklist
    }

    while True:
        banner()

        print("""
 [1] Password Strength Checker
 [2] Secure Password Generator
 [3] SHA-256 Hash Generator
 [4] File Integrity Checker
 [5] URL Analyzer
 [6] File Metadata Viewer
 [7] System Information
 [8] Security Checklist
 [0] Exit
""")

        choice = input(CYAN + "ZERIQ > " + RESET).strip()

        if choice == "0":
            print("\nClosing ZERIQ Toolkit...")
            break

        if choice in tools:
            tools[choice]()
        else:
            print(RED + "Invalid selection." + RESET)

        input("\nPress Enter to return to menu...")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nToolkit closed.")
