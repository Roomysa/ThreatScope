import requests

from backend.osint.core.base_module import BaseOSINTModule
from backend.osint.signals.models import Signal


class DarkWebDiscoveryModule(BaseOSINTModule):
    """
    Discovery-only dark web module.

    - Uses Ahmia as an external discovery service
    - Metadata only (NO scraping, NO content access)
    - Phase-1 / Phase-2 safe
    """

    name = "Dark Web Discovery (Metadata Only)"
    category = "darkweb_discovery"
    author = "Roomysa"

    # IMPORTANT: ASCII ONLY (no Unicode lookalikes)
    AHMIA_API_URL = "http://127.0.0.1:8002/api/search/"

    def run(self) -> dict:
        result = self._base_result()
        query = self.target.strip()

        if not query or len(query) < 2:
            result["errors"].append("Query too short for dark web discovery")
            return result

        try:
            response = requests.get(
                self.AHMIA_API_URL,
                params={"q": query},
                timeout=20
            )

            if response.status_code != 200:
                result["warnings"].append(
                    f"Ahmia service returned HTTP {response.status_code}"
                )
                return result

            data = response.json()
            count = data.get("count", 0)

            if count == 0:
                result["warnings"].append(
                    "No dark web references observed in discovery index"
                )
            else:
                result["signals"].append(
                    Signal(
                        signal_type="darkweb_discovery_reference",
                        source="Ahmia",
                        weight=min(0.3 + (count * 0.05), 0.7),
                        reliability=0.6,
                        freshness=0.5,
                        explanation=(
                            f"Query observed in dark web discovery index "
                            f"({count} metadata references). "
                            "Content was not retrieved."
                        ),
                        related_entity="keyword"
                    )
                )

            result["success"] = True
            return result

        except requests.exceptions.Timeout:
            result["errors"].append("Ahmia service timeout")
            return result

        except Exception as e:
            result["errors"].append(f"Dark web discovery error: {str(e)}")
            return result
