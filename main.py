
import json
import base64
import hashlib
import urllib.parse
import uuid
import os


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def title():
    print("=" * 45)
    print("             DEVKIT TOOLKIT")
    print("       Simple Tools for Developers")
    print("=" * 45)


def json_formatter():
    print("\n--- JSON Formatter ---")
    data = input("Enter JSON: ")

    try:
        parsed = json.loads(data)
        print("\nFormatted JSON:\n")
        print(json.dumps(parsed, indent=4))
    except json.JSONDecodeError as e:
        print("Invalid JSON:", e)


def base64_tool():
    print("\n--- Base64 Tool ---")
    print("1. Encode")
    print("2. Decode")

    choice = input("Choose: ")
    text = input("Enter text: ")

    try:
        if choice == "1":
            result = base64.b64encode(
                text.encode("utf-8")
            ).decode("utf-8")
        elif choice == "2":
            result = base64.b64decode(
                text, validate=True
            ).decode("utf-8")
        else:
            print("Invalid choice")
            return

        print("\nResult:", result)

    except Exception as e:
        print("Error:", e)


def url_tool():
    print("\n--- URL Encoder / Decoder ---")
    print("1. Encode")
    print("2. Decode")

    choice = input("Choose: ")
    text = input("Enter text: ")

    if choice == "1":
        print("\nResult:", urllib.parse.quote(text))
    elif choice == "2":
        print("\nResult:", urllib.parse.unquote(text))
    else:
        print("Invalid choice")


def text_converter():
    print("\n--- Text Converter ---")
    print("1. UPPERCASE")
    print("2. lowercase")
    print("3. Title Case")
    print("4. Reverse Text")

    choice = input("Choose: ")
    text = input("Enter text: ")

    if choice == "1":
        result = text.upper()
    elif choice == "2":
        result = text.lower()
    elif choice == "3":
        result = text.title()
    elif choice == "4":
        result = text[::-1]
    else:
        print("Invalid choice")
        return

    print("\nResult:", result)


def file_hash():
    print("\n--- File Hash Generator ---")
    path = input("Enter file path: ")

    try:
        sha256 = hashlib.sha256()

        with open(path, "rb") as file:
            for chunk in iter(lambda: file.read(4096), b""):
                sha256.update(chunk)

        print("\nSHA-256:", sha256.hexdigest())

    except FileNotFoundError:
        print("File not found.")
    except PermissionError:
        print("Permission denied.")
    except OSError as e:
        print("Error:", e)


def uuid_generator():
    print("\n--- UUID Generator ---")
    print("Generated UUID:", uuid.uuid4())


def main():
    while True:
        clear()
        title()

        print("""
1. JSON Formatter
2. Base64 Encoder / Decoder
3. URL Encoder / Decoder
4. Text Converter
5. File SHA-256 Hash
6. UUID Generator
7. Exit
""")

        choice = input("Select an option: ")

        if choice == "1":
            json_formatter()
        elif choice == "2":
            base64_tool()
        elif choice == "3":
            url_tool()
        elif choice == "4":
            text_converter()
        elif choice == "5":
            file_hash()
        elif choice == "6":
            uuid_generator()
        elif choice == "7":
            print("Thanks for using DevKit!")
            break
        else:
            print("Invalid option.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
