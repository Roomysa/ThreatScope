def present(result: dict) -> None:
    print("\n=== OSINT RESULT ===")
    print("Entity:", result.get("entity"))
    print("Target:", result.get("target"))

    print("\nSignals:")
    if result["signals"]:
        for s in result["signals"]:
            print(" -", s)
    else:
        print(" (none)")

    if result["warnings"]:
        print("\nWarnings:")
        for w in result["warnings"]:
            print(" -", w)

    if result["errors"]:
        print("\nErrors:")
        for e in result["errors"]:
            print(" -", e)
