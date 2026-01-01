import sys
from backend.osint.engine.registry import MODULE_REGISTRY


def print_result(entity_type: str, result: dict) -> None:
    print("\n=== OSINT RESULT ===")
    print(f"Entity  : {entity_type}")
    print(f"Target  : {result['target']}\n")

    if result["signals"]:
        print("Signals:\n")
        for i, s in enumerate(result["signals"], 1):
            print(f"[{i}] Signal Type : {s.signal_type}")
            print(f"    Source       : {s.source}")
            print(f"    Weight       : {round(s.weight, 3)}")
            print(f"    Reliability  : {s.reliability}")
            print(f"    Freshness    : {s.freshness}")
            print(f"    Explanation  : {s.explanation}")
            print(f"    Entity       : {s.related_entity}\n")
    else:
        print("Signals:\n  No signals generated\n")

    if result["warnings"]:
        print("Warnings:")
        for w in result["warnings"]:
            print(f" - {w}")
        print()

    if result["errors"]:
        print("Errors:")
        for e in result["errors"]:
            print(f" - {e}")
        print()

    print("=====================\n")


def main():
    if len(sys.argv) != 3:
        print("Usage:")
        print("  python3 main.py <entity_type> <target>")
        print("Example:")
        print("  python3 main.py domain google.com")
        print("  python3 main.py email test@gmail.com")
        print("  python3 main.py darkweb test")
        sys.exit(1)

    entity_type = sys.argv[1].lower()
    target = sys.argv[2]

    if entity_type not in MODULE_REGISTRY:
        print(f"Unknown entity type: {entity_type}")
        print("Available modules:", ", ".join(MODULE_REGISTRY.keys()))
        sys.exit(1)

    module_class = MODULE_REGISTRY[entity_type]
    module = module_class(target)
    result = module.run()

    print_result(entity_type, result)


if __name__ == "__main__":
    main()
