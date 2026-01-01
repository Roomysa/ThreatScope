import requests

from backend.osint.core.base_module import BaseOSINTModule
from backend.osint.signals.models import Signal


class SocialPresenceModule(BaseOSINTModule):
    name = "Social Media Presence Observer"
    category = "social_presence"
    author = "Roomysa"

    PLATFORMS = {
        "GitHub": "https://github.com/{}",
        "Twitter": "https://x.com/{}",
        "Reddit": "https://www.reddit.com/user/{}",
        "Instagram": "https://www.instagram.com/{}/",
    }

    def run(self) -> dict:
        result = self._base_result()
        username = self.target.strip()

        for platform, url_pattern in self.PLATFORMS.items():
            profile_url = url_pattern.format(username)
            self._check_profile(platform, profile_url, result)

        if not result["signals"]:
            result["warnings"].append(
                "No public social media presence observed for this username"
            )

        result["success"] = True
        return result

    def _check_profile(self, platform: str, url: str, result: dict) -> None:
        try:
            response = requests.get(
                url,
                timeout=10,
                allow_redirects=True,
                headers={"User-Agent": "ThreatScope-OSINT"}
            )

            if response.status_code == 200:
                result["signals"].append(
                    Signal(
                        signal_type="social_username_observation",
                        source=platform,
                        weight=0.7,
                        reliability=0.6,
                        freshness=1.0,
                        explanation=(
                            f"Username observed on public {platform} profile: {url}. "
                            "This reflects public availability, not identity confirmation."
                        ),
                        related_entity="username"
                    )
                )

        except Exception:
            result["warnings"].append(
                f"{platform} profile check failed due to network error"
            )
