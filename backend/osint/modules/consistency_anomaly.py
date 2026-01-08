# backend/osint/modules/consistency_anomaly.py

class ConsistencyAnomalyModule:
    name = "consistency_anomaly"

    def run(self, dns_data: dict, history_data: dict) -> dict:
        anomalies = []

        age = history_data.get("domain_age_days")
        records = dns_data.get("records_present", [])
        ttl = dns_data.get("ttl_pattern")

        if age is not None and age < 30 and "MX" in records:
            anomalies.append(
                "Email infrastructure present on very new domain"
            )

        if age is not None and age < 30 and ttl == "low":
            anomalies.append(
                "Low TTL values on newly registered domain"
            )

        consistency_level = "high"
        if anomalies:
            consistency_level = "low"

        return {
            "consistency_level": consistency_level,
            "anomalies": anomalies,
            "confidence_notes": [
                "Findings are pattern-based and non-conclusive"
            ]
        }
