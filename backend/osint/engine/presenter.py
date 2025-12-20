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

    confidence = result.get("confidence")
    if confidence:
        print("\nConfidence Assessment:")
        print(" Level:", confidence["confidence"])
        print(" Reasoning:", confidence["reasoning"])

        if confidence["contradictions"]:
            print(" ⚠ Contradictions:")
            for c in confidence["contradictions"]:
                print("  -", c)

        if confidence["missing"]:
            print(" ℹ Missing Evidence:")
            for m in confidence["missing"]:
                print("  -", m)

    if result["warnings"]:
        print("\nWarnings:")
        for w in result["warnings"]:
            print(" -", w)

    if result["errors"]:
        print("\nErrors:")
        for e in result["errors"]:
            print(" -", e)
