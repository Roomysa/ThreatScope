from backend.osint.engine.registry import MODULE_REGISTRY
from backend.osint.engine.confidence import ConfidenceEngine


class CoreOSINTEngine:
    """
    Core OSINT Engine v1
    - Scoped execution
    - Confidence reasoning
    """

    def __init__(self):
        self.confidence_engine = ConfidenceEngine()

    def run(self, entity: str, value: str) -> dict:
        entity = entity.lower().strip()

        if entity not in MODULE_REGISTRY:
            return {
                "success": False,
                "entity": entity,
                "target": value,
                "signals": [],
                "warnings": [],
                "errors": [f"Unsupported entity: {entity}"],
            }

        module_cls = MODULE_REGISTRY[entity]
        module = module_cls(value)
        result = module.run()

        result["entity"] = entity

        # Confidence analysis
        confidence = self.confidence_engine.analyze(result.get("signals", []))
        result["confidence"] = confidence

        return result
