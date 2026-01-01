import os
import requests

from backend.osint.core.base_module import BaseOSINTModule
from backend.osint.signals.models import Signal


class DarkWebExposureModule(BaseOSINTModule):

    name = "Dark Web Exposure Observation"
    category = "darkweb_exposure"
    author = "Roomysa"

    def run(self) -> dict:
        result = self._base_result()
        identifier = self.target.strip()

        # Observation via IntelligenceX only (Phase-1 safe)
        self._intelx_observation(identifier, result)

        if not result["signals"]:
            result["warnings"].append(
                "No dark-web-related exposure observations found for this identifier"
            )

        result["success"] = True
        return result

    # -------------------- IntelligenceX --------------------

    def _intelx_observation(self, identifier: str, result: dict) -> None:
        api_key = os.getenv("INTELX_API_KEY")
        if not api_key:
            result["warnings"].append("IntelX API key not set")
            return

        headers = {
            "x-key": api_key,
            "Content-Type": "application/json"
        }

        try:
            response = requests.post(
                "https://2.intelx.io/intelligent/search",
                headers=headers,
                json={
                    "term": identifier,
                    "buckets": ["leaks", "pastes"],
                    "limit": 5
                },
                timeout=15
            )

            if response.status_code != 200:
                result["warnings"].append("IntelX dark-web exposure query failed")
                return

            data = response.json()
            records = data.get("records", [])

            if not records:
                return

            # Single consolidated observation signal (no over-counting)
            result["signals"].append(
                Signal(
                    signal_type="darkweb_reference_observation",
                    source="IntelligenceX",
                    weight=0.6,
                    reliability=0.8,
                    freshness=0.6,
                    explanation=(
                        "Identifier observed in breach- or paste-related datasets "
                        "indexed by IntelligenceX. This reflects reference presence "
                        "within dark-web-associated intelligence sources, not confirmed "
                        "compromise or content access."
                    ),
                    related_entity="generic"
                )
            )

        except Exception:
            result["warnings"].append("IntelX dark-web exposure request error")
