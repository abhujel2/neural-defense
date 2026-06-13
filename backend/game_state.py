from typing import Dict, Any
from config import CHARACTER_CLASSES, GAME_CONFIG

class GameState:
    def __init__(self, character_class: str = "logic_sage"):
        self.state = self._init(character_class)

    def _init(self, char_class: str) -> Dict[str, Any]:
        return {
            "level": 1,
            "xp": 0,
            "xp_to_next_level": 100,
            "health": 100,
            "max_health": 100,
            "corruption": 0,
            "realm": "Forest of Phishing Illusions",
            "abilities": ["truth_vision", "packet_sense"],
        }

    def add_xp(self, amount: int) -> bool:
        self.state["xp"] += amount
        if self.state["xp"] >= self.state["xp_to_next_level"]:
            self.state["level"] += 1
            self.state["xp"] = 0
            self.state["xp_to_next_level"] = self.state["level"] * 100
            self.state["max_health"] += 5
            self.state["health"] = self.state["max_health"]
            return True
        return False

    def get_snapshot(self) -> Dict[str, Any]:
        return self.state
