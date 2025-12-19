import re
import requests
from math import log2

from backend.osint.core.base_module import BaseOSINTModule
from backend.osint.signals.models import Signal


class UsernameIntelModule(BaseOSINTModule):
    name = "Username Intelligence Module"
    category = "username_intel"
    author = "Roomysa"

    def run(self) -> dict:
        result = self._base_result()
        username = self.target.strip()

        if not self._is_valid(username):
            result["errors"].append("Invalid username format")
            return result

        # Pattern-based signal (no API)
        result["signals"].append(
            self._pattern_quality_signal(username)
        )

        # Platform presence checks (passive)
        self._check_platform(
            result,
            platform="GitHub",
            url=f"https://github.com/{username}",
            reliability=0.8
        )

        self._check_platform(
            result,
            platform="GitLab",
            url=f"https://gitlab.com/{username}",
            reliability=0.7
        )

        self._check_platform(
            result,
            platform="Reddit",
            url=f"https://www.reddit.com/user/{username}",
            reliability=0.6
        )

        if not result["signals"]:
            result["warnings"].append("No username intelligence signals generated")

        result["success"] = True
        return result

    # ---------------- Validation ----------------

    def _is_valid(self, username: str) -> bool:
        return bool(re.match(r"^[a-zA-Z0-9_.]{3,30}$", username))

    # ---------------- Pattern Analysis ----------------

    def _pattern_quality_signal(self, username: str) -> Signal:
        entropy = self._entropy(username)
        numeric_tail = bool(re.search(r"\d{2,}$", username))
        repeated = bool(re.search(r"(.)\1{2,}", username))

        score = 0.6
        if entropy < 3.0:
            score -= 0.2
        if numeric_tail:
            score -= 0.1
        if repeated:
            score -= 0.1

        score = max(min(score, 1.0), 0.1)

        explanation = (
            f"Entropy={entropy:.2f}, "
            f"numeric_tail={numeric_tail}, "
            f"repeated_chars={repeated}"
        )

        return Signal(
            signal_type="username_pattern_quality",
            source="local_analysis",
            weight=score,
            reliability=0.5,
            freshness=1.0,
            explanation=explanation,
            related_entity="username"
        )

    def _entropy(self, text: str) -> float:
        freq = {}
        for c in text:
            freq[c] = freq.get(c, 0) + 1

        entropy = 0.0
        for count in freq.values():
            p = count / len(text)
            entropy -= p * log2(p)
        return entropy

    # ---------------- Platform Presence ----------------

    def _check_platform(
        self,
        result: dict,
        platform: str,
        url: str,
        reliability: float
    ) -> None:
        try:
            response = requests.get(url, timeout=8)
            if response.status_code == 200:
                result["signals"].append(
                    Signal(
                        signal_type="username_presence",
                        source=platform,
                        weight=0.7,
                        reliability=reliability,
                        freshness=1.0,
                        explanation=f"Username found on {platform}: {url}",
                        related_entity="username"
                    )
                )
        except Exception:
            result["warnings"].append(f"{platform} check failed")
