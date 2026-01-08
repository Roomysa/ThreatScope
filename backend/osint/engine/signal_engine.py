# backend/osint/engine/signal_engine.py

from backend.osint.engine.signal_types import SIGNAL_TYPES, ALLOWED_SIGNAL_STATES
from backend.osint.engine.signal_mapping import EVIDENCE_TO_SIGNAL


class SignalEngine:
    """
    Phase-3 Signal Engine

    Converts evidence tokens into:
    - Signals
    - Descriptive states
    - Explainable support lists
    """

    def generate(self, evidence: list) -> list:
        signal_support = {}

        # Initialize signal buckets
        for signal in SIGNAL_TYPES:
            signal_support[signal] = []

        # Map evidence → signals
        for e in evidence:
            mapped_signals = EVIDENCE_TO_SIGNAL.get(e, [])
            for signal in mapped_signals:
                signal_support[signal].append(e)

        # Build final signal objects
        signals = []

        for signal, supporting_evidence in signal_support.items():
            state = self._derive_state(signal, supporting_evidence)

            if state not in ALLOWED_SIGNAL_STATES:
                raise ValueError(f"Invalid signal state: {state}")

            signals.append({
                "signal": signal,
                "state": state,
                "supported_by": supporting_evidence
            })

        return signals


    def _derive_state(self, signal: str, evidence: list) -> str:
        """
        VERY SIMPLE STATE LOGIC (INTENTIONALLY)
        """

        if not evidence:
            return "unknown"

        if signal == "MATURITY":
            return "high"

        if signal == "INFRASTRUCTURE_COMPLEXITY":
            if len(evidence) >= 4:
                return "high"
            return "moderate"

        if signal == "CONFIGURATION_READINESS":
            return "high"

        if signal == "VOLATILITY":
            return "unknown"

        return "unknown"
