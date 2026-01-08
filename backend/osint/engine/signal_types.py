# backend/osint/engine/signal_types.py

SIGNAL_TYPES = {
    "MATURITY",
    "INFRASTRUCTURE_COMPLEXITY",
    "CONFIGURATION_READINESS",
    "VOLATILITY",
}

ALLOWED_SIGNAL_STATES = {
    "low",
    "moderate",
    "high",
    "unknown",
}
