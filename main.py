import sys

from backend.osint.modules.domain_intel import DomainIntelModule
from backend.osint.engine.confidence import ConfidenceEngine


MODULE_REGISTRY = {
    "domain": DomainIntelModule,
}


def print_result(entity_type: str, result: dict):
    print("\n=== OSINT RESULT ===")
    print(f"Entity  : {entity_type}")
    print(f"Target  : {result['target']}\n")

    print("Signals:")

    if not result["signals"]:
        print("  No signals generated")
    else:
        for i, s in enumerate(result["signals"], 1):
            print(f"\n[{i}] Signal Type : {s.signal_type}")
            print(f"    Source       : {s.source}")
            print(f"    Weight       : {s.weight}")
            print(f"    Reliability  : {s.reliability}")
            print(f"    Freshness    : {s.freshness}")
            print(f"    Explanation  : {s.explanation}")
            print(f"    Entity       : {s.related_entity}")

    if result["warnings"]:
        print("\nWarnings:")
        for w in result["warnings"]:
            print(f" - {w}")

    if result["errors"]:
        print("\nErrors:")
        for e in result["errors"]:
            print(f" - {e}")

    # Confidence assessment (already exists in your project)
    confidence = ConfidenceEngine().assess(result["signals"])

    print("\nConfidence Assessment:")
    print(f" Level     : {confidence['level']}")
    print(f" Reasoning : {confidence['reason']}")

    print("\n=====================\n")


def main():
    if len(sys.argv) != 3:
        print("Usage:")
        print("  python3 main.py <entity_type> <target>")
        print("Example:")
        print("  python3 main.py domain google.com")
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
