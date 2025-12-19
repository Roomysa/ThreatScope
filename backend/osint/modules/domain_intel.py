import os
import re
import socket
import requests
from datetime import datetime, timezone

from backend.osint.core.base_module import BaseOSINTModule
from backend.osint.signals.models import Signal


class DomainIntelModule(BaseOSINTModule):
    name = "Domain Intelligence Module"
    category = "domain_intel"
    author = "Roomysa"

    def run(self) -> dict:
        result = self._base_result()
        domain = self.target.strip().lower()

        if not self._is_valid_domain(domain):
            result["errors"].append("Invalid domain format")
            return result

        # Primary signals (no API)
        self._domain_pattern_signal(domain, result)
        self._domain_dns_signal(domain, result)
        self._domain_age_signal(domain, result)

        # Supporting signal (VirusTotal)
        self._virustotal_domain(domain, result)

        if not result["signals"]:
            result["warnings"].append("No domain intelligence signals generated")

        result["success"] = True
        return result

    # ---------------- Validation ----------------

    def _is_valid_domain(self, domain: str) -> bool:
        return bool(re.match(r"^(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}$", domain))

    # ---------------- Pattern Risk ----------------

    def _domain_pattern_signal(self, domain: str, result: dict) -> None:
        risky_keywords = ["login", "secure", "verify", "update", "account", "bank"]
        has_hyphen = "-" in domain
        has_digits = any(c.isdigit() for c in domain)
        keyword_hit = any(k in domain for k in risky_keywords)

        score = 0.1
        if has_hyphen:
            score += 0.2
        if has_digits:
            score += 0.2
        if keyword_hit:
            score += 0.3

        score = min(score, 1.0)

        explanation = (
            f"Pattern analysis: hyphen={has_hyphen}, "
            f"digits={has_digits}, keyword_hit={keyword_hit}"
        )

        result["signals"].append(
            Signal(
                signal_type="domain_pattern_risk",
                source="local_analysis",
                weight=score,
                reliability=0.6,
                freshness=1.0,
                explanation=explanation,
                related_entity="domain"
            )
        )

    # ---------------- DNS Resolution ----------------

    def _domain_dns_signal(self, domain: str, result: dict) -> None:
        try:
            socket.gethostbyname(domain)
            result["signals"].append(
                Signal(
                    signal_type="domain_dns_resolution",
                    source="dns",
                    weight=0.1,
                    reliability=0.7,
                    freshness=1.0,
                    explanation="Domain resolves via DNS",
                    related_entity="domain"
                )
            )
        except Exception:
            result["signals"].append(
                Signal(
                    signal_type="domain_dns_resolution",
                    source="dns",
                    weight=0.6,
                    reliability=0.7,
                    freshness=1.0,
                    explanation="Domain does not resolve via DNS",
                    related_entity="domain"
                )
            )

    # ---------------- Domain Age (WHOIS via RDAP) ----------------

    def _domain_age_signal(self, domain: str, result: dict) -> None:
        try:
            # RDAP via IANA bootstrap (simple, public)
            response = requests.get(
                f"https://rdap.org/domain/{domain}",
                timeout=10
            )

            if response.status_code != 200:
                result["warnings"].append("WHOIS/RDAP lookup failed")
                return

            data = response.json()
            events = data.get("events", [])
            created = None

            for e in events:
                if e.get("eventAction") == "registration":
                    created = e.get("eventDate")
                    break

            if not created:
                result["warnings"].append("Domain creation date unavailable")
                return

            created_dt = datetime.fromisoformat(created.replace("Z", "+00:00"))
            age_days = (datetime.now(timezone.utc) - created_dt).days

            if age_days < 30:
                score = 0.9
            elif age_days < 180:
                score = 0.6
            elif age_days < 365:
                score = 0.3
            else:
                score = 0.1

            result["signals"].append(
                Signal(
                    signal_type="domain_age_risk",
                    source="rdap",
                    weight=score,
                    reliability=0.8,
                    freshness=1.0,
                    explanation=f"Domain age: {age_days} days",
                    related_entity="domain"
                )
            )

        except Exception:
            result["warnings"].append("Domain age analysis failed")

    # ---------------- VirusTotal ----------------

    def _virustotal_domain(self, domain: str, result: dict) -> None:
        api_key = os.getenv("VIRUSTOTAL_API_KEY")
        if not api_key:
            result["warnings"].append("VirusTotal API key not set")
            return

        try:
            response = requests.get(
                f"https://www.virustotal.com/api/v3/domains/{domain}",
                headers={"x-apikey": api_key},
                timeout=15
            )

            if response.status_code != 200:
                result["warnings"].append("VirusTotal domain query failed")
                return

            stats = response.json()["data"]["attributes"]["last_analysis_stats"]
            malicious = stats.get("malicious", 0)
            total = sum(stats.values())

            ratio = malicious / total if total else 0.0

            result["signals"].append(
                Signal(
                    signal_type="domain_engine_detection_ratio",
                    source="VirusTotal",
                    weight=ratio,
                    reliability=0.7,
                    freshness=1.0,
                    explanation=f"{malicious}/{total} engines flagged this domain",
                    related_entity="domain"
                )
            )

        except Exception:
            result["warnings"].append("VirusTotal domain request error")
