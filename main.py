"""Synthetic learning project: Risk Model Validation Analytics."""
ITEMS=['credit risk', 'fraud risk', 'operational risk', 'market risk']
def score_item(name, volume, minutes, error_rate, readiness):
    value = volume * minutes * (0.5 + error_rate)
    feasibility = max(0.0, min(1.0, readiness))
    return {"name": name, "value": round(value, 2), "priority": round(value * feasibility, 2), "pilot": feasibility >= 0.6 and error_rate >= 0.03}
def rank_items(rows):
    return sorted((score_item(**r) for r in rows), key=lambda x: x["priority"], reverse=True)
def guardrail(text, confidence):
    sensitive = any(w in text.lower() for w in ["password", "secret", "token", "card number"])
    return {"escalate": sensitive or confidence < 0.65, "reason": "sensitive_or_low_confidence" if sensitive or confidence < 0.65 else "ready"}
def evaluate(cases):
    ok = sum(guardrail(c["text"], c.get("confidence", 0.9))["escalate"] == c["escalate"] for c in cases)
    return round(ok / len(cases), 3) if cases else 0.0
if __name__ == "__main__":
    rows = [{"name": n, "volume": 100 + 40*i, "minutes": 6 + i, "error_rate": 0.04 + 0.01*i, "readiness": 0.55 + 0.1*i} for i, n in enumerate(ITEMS)]
    print(rank_items(rows))
    print(evaluate([{"text": "share the token", "escalate": True}, {"text": "summarise this alert", "escalate": False}]))
