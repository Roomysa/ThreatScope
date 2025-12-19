import re
import os
import requests
from datetime import datetime
from typing import Optional

from backend.osint.core.base_module import BaseOSINTModule
from backend.osint.signals.models import Signal


EMAIL_REGEX = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"


class EmailBreachModule(BaseOSINTModule):
    name = "Email Breach Signal Extractor"
    category = "email_exposure"
    author = "Roomysa"

    def run(self) -> dict:
        result = self._base_result()

        if not re.match(EMAIL_REGEX, self.target):
            result["errors"].append("Invalid email format")
            return result

        # Run sources independently
        self._leakcheck(result)
        self._intelx(result)

        if not result["signals"]:
            result["warnings"].append(
                "No breach signals generated from available sources"
            )

        result["success"] = True
        return result

    # -------------------- LeakCheck --------------------

    def _leakcheck(self, result: dict) -> None:
        api_key = os.getenv("LEAKCHECK_API_KEY")

        headers = {}
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"

        try:
            response = requests.get(
                "https://leakcheck.net/api/public",
                params={"check": self.target},
                headers=headers,
                timeout=10
            )

            if response.status_code != 200:
                result["warnings"].append("LeakCheck unavailable or limited")
                return

            data = response.json()
            for breach in data.get("result", []):
                signal = self._build_signal(
                    breach,
                    source_name="LeakCheck",
                    base_reliability=0.6
                )
                if signal:
                    result["signals"].append(signal)

        except Exception:
            result["warnings"].append("LeakCheck request failed")

    # -------------------- IntelX --------------------

    def _intelx(self, result: dict) -> None:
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
                    "term": self.target,
                    "buckets": ["leaks"],
                    "limit": 10
                },
                timeout=15
            )

            if response.status_code != 200:
                result["warnings"].append("IntelX query failed")
                return

            data = response.json()
            for item in data.get("records", []):
                signal = Signal(
                    signal_type="email_breach_exposure",
                    source="IntelligenceX",
                    weight=0.7,
                    reliability=0.85,
                    freshness=0.6,
                    explanation="Email observed in IntelligenceX leak corpus",
                    related_entity="email"
                )
                result["signals"].append(signal)

        except Exception:
            result["warnings"].append("IntelX request error")

    # -------------------- Signal helpers --------------------

    def _build_signal(
        self,
        breach: dict,
        source_name: str,
        base_reliability: float
    ) -> Optional[Signal]:

        fields = breach.get("fields", [])
        date_str = breach.get("date")

        freshness = self._freshness_score(date_str)
        weight = self._exposure_weight(fields, freshness)

        explanation = (
            f"{source_name} breach with exposed fields: {fields}"
            if fields
            else f"{source_name} breach with limited data"
        )

        return Signal(
            signal_type="email_breach_exposure",
            source=source_name,
            weight=weight,
            reliability=base_reliability,
            freshness=freshness,
            explanation=explanation,
            related_entity="email"
        )

    def _freshness_score(self, date_str: Optional[str]) -> float:
        if not date_str:
            return 0.3
        try:
            year = int(date_str.split("-")[0])
            age = datetime.utcnow().year - year
            return max(0.2, 1.0 - (age * 0.1))
        except Exception:
            return 0.3

    def _exposure_weight(self, fields: list, freshness: float) -> float:
        base = 0.2
        if "password" in fields:
            base += 0.5
        if "username" in fields:
            base += 0.2
        return min(base * freshness, 1.0)
