from typing import Dict, List, Tuple, Any

class CLIEngine:
    def __init__(self):
        self.commands = ["enter_realm", "scan_network", "inspect_node", "cast_ability", "request_aria_guidance", "status_report", "trace_corruption", "analyze_logs"]

    def parse_command(self, raw_input: str) -> Tuple[str, List[str]]:
        parts = raw_input.strip().lower().split()
        return (parts[0] if parts else "", parts[1:] if len(parts) > 1 else [])

    def execute_command(self, command: str, args: List[str], state: Dict[str, Any]) -> Dict[str, Any]:
        handlers = {
            "enter_realm": lambda a, s: {"success": True, "message": "Entering realm...", "log_entries": ["[ARIA]: Welcome to the Lost Grid Realms, seeker.", "[SYSTEM]: Entering Forest of Phishing Illusions"]},
            "scan_network": lambda a, s: {"success": True, "message": "Network scanned", "log_entries": ["[SYSTEM] Scanning network...", "[NEXUS]: I sense your presence...", "Nodes detected: 3"]},
            "inspect_node": lambda a, s: {"success": True, "message": f"Node {a[0] if a else '?'} analyzed", "log_entries": [f"[SYSTEM] Analyzing node {a[0] if a else '?'}...", "SSL: Valid" if (a and a[0] != '2') else "SSL: FORGED ❌", "[ORACLE]: +25 XP"], "state_update": {"xp_gained": 25}},
            "status_report": lambda a, s: {"success": True, "message": "Status", "log_entries": [f"Level: {s.get('level', 1)}/50", f"Health: {s.get('health', 100)}/100", f"XP: {s.get('xp', 0)}", f"Realm: Forest of Phishing"]},
            "request_aria_guidance": lambda a, s: {"success": True, "message": "ARIA Guidance", "log_entries": ["[ARIA]: You seek wisdom?", "Look for signs of deception: forged certificates, spoofed domains.", "Email spoofing is the art of false identity. Master it, and you grow stronger."]},
            "cast_ability": lambda a, s: {"success": True, "message": "Ability cast", "log_entries": [f"[SYSTEM] {a[0] if a else 'ability'} activated"]},
            "trace_corruption": lambda a, s: {"success": True, "message": "Corruption traced", "log_entries": ["[SYSTEM] Following corruption vectors...", "Attack origin: Phishing email", "[ORACLE]: +30 XP"], "state_update": {"xp_gained": 30}},
            "analyze_logs": lambda a, s: {"success": True, "message": "Logs analyzed", "log_entries": ["[SYSTEM] System Logs:", "Email received - suspicious", "User clicked link - compromised", "[ARIA]: Can you see the pattern?"]},
        }
        handler = handlers.get(command)
        return handler(args, state) if handler else {"success": False, "message": "Unknown command", "log_entries": []}
