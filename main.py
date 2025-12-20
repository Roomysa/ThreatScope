import sys

from backend.osint.engine.core import CoreOSINTEngine
from backend.osint.engine.presenter import present


def main():
    if len(sys.argv) != 3:
        print("Usage:")
        print("  python3 main.py email <email>")
        print("  python3 main.py username <username>")
        print("  python3 main.py ip <ip_address>")
        print("  python3 main.py domain <domain>")
        sys.exit(1)

    entity = sys.argv[1]
    value = sys.argv[2]

    engine = CoreOSINTEngine()
    result = engine.run(entity, value)

    present(result)


if __name__ == "__main__":
    main()
