import sys
from backend.osint.modules.email_breach import EmailBreachModule

def main():
    if len(sys.argv) != 3:
        print("Usage:")
        print("  python3 main.py email <email_address>")
        sys.exit(1)

    entity = sys.argv[1]
    value = sys.argv[2]

    if entity == "email":
        module = EmailBreachModule(value)
    else:
        print(f"Unsupported entity: {entity}")
        sys.exit(1)

    result = module.run()

    print("\n=== OSINT RESULT ===")
    print("Target:", result["target"])
    print("Signals:", result["signals"])
    print("Warnings:", result["warnings"])
    print("Errors:", result["errors"])

if __name__ == "__main__":
    main()
