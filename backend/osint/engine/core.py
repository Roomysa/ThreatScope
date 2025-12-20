from backend.osint.engine.registry import MODULE_REGISTRY


class CoreOSINTEngine:
    """
    Core OSINT Engine v1
    - Enforces scope
    - Runs exactly one module
    - Returns raw intelligence result
    """

    def run(self, entity: str, value: str) -> dict:
        entity = entity.lower().strip()

        if entity not in MODULE_REGISTRY:
            return {
                "success": False,
                "target": value,
                "signals": [],
                "warnings": [],
                "errors": [f"Unsupported entity: {entity}"],
            }

        module_cls = MODULE_REGISTRY[entity]
        module = module_cls(value)

        result = module.run()

        # Scope enforcement (future-proof hook)
        result["entity"] = entity
        return result
