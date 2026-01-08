# backend/osint/modules/historical_context.py

from datetime import datetime
import whois

class HistoricalContextModule:
    name = "historical_context"

    def run(self, domain: str) -> dict:
        result = {
            "domain_age_days": None,
            "creation_date": None,
            "historical_notes": []
        }

        try:
            w = whois.whois(domain)
            creation = w.creation_date

            if isinstance(creation, list):
                creation = creation[0]

            result["creation_date"] = creation.isoformat()
            age_days = (datetime.utcnow() - creation).days
            result["domain_age_days"] = age_days

            if age_days < 60:
                result["historical_notes"].append("Recently registered domain")

        except Exception:
            result["historical_notes"].append("WHOIS data unavailable")

        return result
