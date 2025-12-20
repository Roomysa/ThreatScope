from typing import List, Dict


class ConfidenceEngine:
    """
    Confidence & Contradiction Engine v1
    - Computes evidence strength
    - Detects conflicting signals
    - Explains reasoning
    """

    def analyze(self, signals: List) -> Dict:
        if not signals:
            return {
                "confidence": "LOW",
                "score": 0.0,
                "reasoning": "No signals available",
                "contradictions": [],
                "missing": ["No intelligence signals found"]
            }

        effective_scores = []
        directions = []

        for s in signals:
            weight = getattr(s, "weight", 0)
            reliability = getattr(s, "reliability", 0)
            freshness = getattr(s, "freshness", 0)

            eff = weight * reliability * freshness
            effective_scores.append(eff)

            # direction heuristic
            if weight >= 0.6:
                directions.append("high")
            elif weight <= 0.3:
                directions.append("low")

        total = sum(effective_scores)
        normalized = total / len(effective_scores)

        # Confidence band
        if normalized > 0.6:
            band = "HIGH"
        elif normalized > 0.3:
            band = "MEDIUM"
        else:
            band = "LOW"

        # Contradiction detection
        contradictions = []
        if "high" in directions and "low" in directions:
            contradictions.append(
                "Conflicting signals detected (strong and weak indicators present)"
            )

        # Missing evidence hints
        missing = []
        if len(signals) < 2:
            missing.append("Limited number of signals")
        if not any("VirusTotal" in s.source for s in signals):
            missing.append("No multi-engine reputation signal")
        if not any("local_analysis" in s.source for s in signals):
            missing.append("No pattern-based analysis signal")

        reasoning = (
            f"Normalized evidence score={normalized:.2f} "
            f"based on {len(signals)} signals"
        )

        return {
            "confidence": band,
            "score": round(normalized, 2),
            "reasoning": reasoning,
            "contradictions": contradictions,
            "missing": missing
        }
