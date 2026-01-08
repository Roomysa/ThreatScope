# backend/osint/engine/evidence_vocab.py

EVIDENCE_VOCAB = {
    # Infrastructure
    "DNS_RECORD_A_PRESENT",
    "DNS_RECORD_MX_PRESENT",
    "DNS_RECORD_NS_PRESENT",
    "DNS_RECORD_AAAA_PRESENT",
    "DNS_RECORD_SOA_PRESENT",
    "EMAIL_INFRA_CONFIGURED",

    # Temporal
    "DOMAIN_AGE_GT_10Y",
}
