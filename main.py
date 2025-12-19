import sys

from backend.osint.modules.email_breach import EmailBreachModule
from backend.osint.modules.username_intel import UsernameIntelModule


def main():
    if len(sys.argv) != 3:
        print("Usage:")
        print("  python3 main.py email <email_address>")
        print("  python3 main.py username <username>")
        sys.exit(1)

    entity = sys.argv[1].lower()
    value = sys.argv[2]

    if entity == "email":
        module = EmailBreachModule(value)

    elif entity == "username":
        module = UsernameIntelModule(value)

    else:
        print(f"Unsupported entity: {entity}")
        sys.exit(1)

    result = module.run()

    print("\n=== OSINT RESULT ===")
    print("Target:", result["target"])
    print("Signals:")
    for signal in result["signals"]:
        print(" -", signal)
    print("Warnings:", result["warnings"])
    print("Errors:", result["errors"])


if __name__ == "__main__":
    main()
