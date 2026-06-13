import random

class ARIA:
    def generate_guidance(self, level: int, topic: str) -> dict:
        hints = {
            "phishing": "Look for forged certificates and spoofed domains. Trust nothing without verification.",
            "encryption": "Some use one key, others use two. Symmetric and asymmetric both have their place.",
        }
        return {"agent": "ARIA", "hint": hints.get(topic, "Seek the truth in chaos.")}

class NEXUS:
    def generate_attack(self, level: int) -> dict:
        attacks = [
            "Phishing email detected",
            "Network scan incoming",
            "Malware spreading",
            "SSL stripping attempt",
        ]
        return {"attack": random.choice(attacks), "message": f"[NEXUS]: {random.choice(attacks)}..."}

class ORACLE:
    def evaluate(self, level: int, accuracy: float) -> dict:
        xp = int(level * 20 * accuracy)
        return {"xp": xp, "feedback": "Well done, seeker."}
