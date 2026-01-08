# backend/osint/engine/evidence_inventory.py

from backend.osint.engine.evidence_thresholds import DOMAIN_AGE_GT_10Y
from backend.osint.engine.evidence_vocab import EVIDENCE_VOCAB


class EvidenceInventory:
    """
    Phase-2 / Phase-2.5 component

    Responsibility:
    - Convert Phase-1 factual outputs into
      normalized, named evidence tokens.
    - NO interpretation
    - NO scoring
    - NO signal mapping
    """

    def from_dns(self, dns_data: dict) -> list:
        evidence = []

        records = dns_data.get("records_present", [])
        notes = dns_data.get("infrastructure_notes", [])

        if "A" in records:
            evidence.append("DNS_RECORD_A_PRESENT")

        if "MX" in records:
            evidence.append("DNS_RECORD_MX_PRESENT")

        if "NS" in records:
            evidence.append("DNS_RECORD_NS_PRESENT")

        if "AAAA" in records:
            evidence.append("DNS_RECORD_AAAA_PRESENT")

        if "SOA" in records:
            evidence.append("DNS_RECORD_SOA_PRESENT")

        if "Email configured" in notes:
            evidence.append("EMAIL_INFRA_CONFIGURED")

        # HARD VALIDATION — DO NOT REMOVE
        for e in evidence:
            if e not in EVIDENCE_VOCAB:
                raise ValueError(f"Unknown evidence token: {e}")

        return evidence


    def from_history(self, history_data: dict) -> list:
        evidence = []

        age_days = history_data.get("domain_age_days")

        if age_days is not None and age_days > DOMAIN_AGE_GT_10Y:
            evidence.append("DOMAIN_AGE_GT_10Y")

        # HARD VALIDATION — DO NOT REMOVE
        for e in evidence:
            if e not in EVIDENCE_VOCAB:
                raise ValueError(f"Unknown evidence token: {e}")

        return evidence
