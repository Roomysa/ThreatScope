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

        # Primary heuristic & factual signals
        self._domain_pattern_heuristic(domain, result)
        self._domain_dns_observation(domain, result)
        self._domain_age_heuristic(domain, result)

        # Supporting external intelligence (optional)
        self._virustotal_domain_consensus(domain, result)

        if not result["signals"]:
            result["warnings"].append("No domain intelligence signals generated")

        result["success"] = True
        return result

    # ---------------- Validation ----------------

    def _is_valid_domain(self, domain: str) -> bool:
        return bool(re.match(r"^(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}$", domain))

    # ---------------- Lexical Heuristic ----------------

    def _domain_pattern_heuristic(self, domain: str, result: dict) -> None:
        """
        Lexical heuristics only.
        These are non-probabilistic indicators intended for analyst prioritization,
        not standalone risk judgments.
        """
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
            "Heuristic lexical pattern analysis. "
            f"hyphen={has_hyphen}, digits={has_digits}, keyword_hit={keyword_hit}. "
            "Weights are non-probabilistic indicators for analyst prioritization."
        )

        result["signals"].append(
            Signal(
                signal_type="domain_pattern_heuristic",
                source="local_analysis",
                weight=score,
                reliability=0.6,
                freshness=1.0,
                explanation=explanation,
                related_entity="domain"
            )
        )

    # ---------------- DNS Observation ----------------

    def _domain_dns_observation(self, domain: str, result: dict) -> None:
        try:
            socket.gethostbyname(domain)
            explanation = "Domain resolves via DNS at time of check"
            weight = 0.1
        except Exception:
            explanation = "Domain does not resolve via DNS at time of check"
            weight = 0.1  # observational, not risk-based

        result["signals"].append(
            Signal(
                signal_type="domain_dns_observation",
                source="dns",
                weight=weight,
                reliability=0.7,
                freshness=1.0,
                explanation=explanation,
                related_entity="domain"
            )
        )

    # ---------------- Domain Age Heuristic (RDAP) ----------------

    def _domain_age_heuristic(self, domain: str, result: dict) -> None:
        try:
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

            explanation = (
                f"Domain age observed as {age_days} days. "
                "Age-based weighting is heuristic and intended for analyst context."
            )

            result["signals"].append(
                Signal(
                    signal_type="domain_age_heuristic",
                    source="rdap",
                    weight=score,
                    reliability=0.8,
                    freshness=1.0,
                    explanation=explanation,
                    related_entity="domain"
                )
            )

        except Exception:
            result["warnings"].append("Domain age analysis failed")

    # ---------------- VirusTotal Consensus ----------------

    def _virustotal_domain_consensus(self, domain: str, result: dict) -> None:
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

            explanation = (
                f"{malicious}/{total} engines flagged this domain. "
                "This reflects tool consensus, not ground truth."
            )

            result["signals"].append(
                Signal(
                    signal_type="domain_engine_consensus",
                    source="VirusTotal",
                    weight=ratio,
                    reliability=0.7,
                    freshness=1.0,
                    explanation=explanation,
                    related_entity="domain"
                )
            )

        except Exception:
            result["warnings"].append("VirusTotal domain request error")

