import sys

from backend.osint.modules.email_breach import EmailBreachModule
from backend.osint.modules.username_intel import UsernameIntelModule
from backend.osint.modules.ip_reputation import IPReputationModule
from backend.osint.modules.domain_intel import DomainIntelModule


def main():
    if len(sys.argv) != 3:
        print("Usage:")
        print("  python3 main.py email <email>")
        print("  python3 main.py username <username>")
        print("  python3 main.py ip <ip_address>")
        print("  python3 main.py domain <domain>")
        sys.exit(1)

    entity = sys.argv[1].lower()
    value = sys.argv[2]

    if entity == "email":
        module = EmailBreachModule(value)
    elif entity == "username":
        module = UsernameIntelModule(value)
    elif entity == "ip":
        module = IPReputationModule(value)
    elif entity == "domain":
        module = DomainIntelModule(value)
    else:
        print(f"Unsupported entity: {entity}")
        sys.exit(1)

    result = module.run()

    print("\n=== OSINT RESULT ===")
    print("Target:", result["target"])
    print("Signals:")
    for s in result["signals"]:
        print(" -", s)
    print("Warnings:", result["warnings"])
    print("Errors:", result["errors"])


if __name__ == "__main__":
    main()
