import os
import re
import requests
from datetime import datetime

from backend.osint.core.base_module import BaseOSINTModule
from backend.osint.signals.models import Signal


class IPReputationModule(BaseOSINTModule):
    name = "IP Reputation Intelligence"
    category = "ip_intel"
    author = "Roomysa"

    def run(self) -> dict:
        result = self._base_result()
        ip = self.target.strip()

        if not self._is_valid_ip(ip):
            result["errors"].append("Invalid IP address")
            return result

        self._abuseipdb(ip, result)
        self._virustotal(ip, result)

        if not result["signals"]:
            result["warnings"].append("No IP reputation signals generated")

        result["success"] = True
        return result

    # ---------------- Validation ----------------

    def _is_valid_ip(self, ip: str) -> bool:
        return bool(re.match(r"^(?:\d{1,3}\.){3}\d{1,3}$", ip))

    # ---------------- AbuseIPDB ----------------

    def _abuseipdb(self, ip: str, result: dict) -> None:
        api_key = os.getenv("ABUSEIPDB_API_KEY")
        if not api_key:
            result["warnings"].append("AbuseIPDB API key not set")
            return

        try:
            response = requests.get(
                "https://api.abuseipdb.com/api/v2/check",
                headers={
                    "Key": api_key,
                    "Accept": "application/json"
                },
                params={
                    "ipAddress": ip,
                    "maxAgeInDays": 90
                },
                timeout=10
            )

            if response.status_code != 200:
                result["warnings"].append("AbuseIPDB query failed")
                return

            data = response.json()["data"]

            result["signals"].append(
                Signal(
                    signal_type="ip_abuse_confidence",
                    source="AbuseIPDB",
                    weight=data.get("abuseConfidenceScore", 0) / 100,
                    reliability=0.9,
                    freshness=1.0,
                    explanation=f"Abuse confidence score: {data.get('abuseConfidenceScore')}%",
                    related_entity="ip"
                )
            )

        except Exception:
            result["warnings"].append("AbuseIPDB request error")

    # ---------------- VirusTotal ----------------

    def _virustotal(self, ip: str, result: dict) -> None:
        api_key = os.getenv("VIRUSTOTAL_API_KEY")
        if not api_key:
            result["warnings"].append("VirusTotal API key not set")
            return

        try:
            response = requests.get(
                f"https://www.virustotal.com/api/v3/ip_addresses/{ip}",
                headers={
                    "x-apikey": api_key
                },
                timeout=15
            )

            if response.status_code != 200:
                result["warnings"].append("VirusTotal query failed")
                return

            stats = response.json()["data"]["attributes"]["last_analysis_stats"]
            malicious = stats.get("malicious", 0)
            total = sum(stats.values())

            ratio = malicious / total if total else 0.0

            result["signals"].append(
                Signal(
                    signal_type="ip_engine_detection_ratio",
                    source="VirusTotal",
                    weight=ratio,
                    reliability=0.7,
                    freshness=1.0,
                    explanation=f"{malicious}/{total} engines flagged this IP",
                    related_entity="ip"
                )
            )

        except Exception:
            result["warnings"].append("VirusTotal request error")
