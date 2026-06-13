from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from models import CommandRequest
from cli_engine import CLIEngine
from game_state import GameState
from ai_agents import ARIA, NEXUS, ORACLE

app = FastAPI(title="Neural Defense API", version="1.0.0")

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

game_state: Optional[GameState] = None
cli_engine = CLIEngine()
aria = ARIA()
nexus = NEXUS()
oracle = ORACLE()

@app.get("/health")
async def health():
    return {"status": "online"}

@app.post("/initialize")
async def init(character_class: str = "logic_sage", player_name: str = "Seeker"):
    global game_state
    game_state = GameState(character_class)
    return {
        "success": True,
        "initial_state": game_state.get_snapshot(),
        "initial_log": [
            "[ARIA]: The Lost Grid Realms stir. You are chosen for this quest.",
            "[NEXUS]: A new player arrives... I will test your worth.",
            "[ORACLE]: Begin your journey, seeker.",
        ],
    }

@app.post("/command")
async def command(req: CommandRequest):
    global game_state
    if not game_state:
        return {"success": False, "message": "Game not initialized"}
    
    cmd, args = cli_engine.parse_command(req.command)
    result = cli_engine.execute_command(cmd, args, game_state.state)
    
    xp_gained = result.get("state_update", {}).get("xp_gained", 0)
    if xp_gained:
        level_up = game_state.add_xp(xp_gained)
        result["log_entries"].append(f"[SYSTEM]: +{xp_gained} XP")
        if level_up:
            result["log_entries"].append("[ORACLE]: LEVEL UP!")
    
    result["log_entries"].append(nexus.generate_attack(game_state.state["level"])["message"])
    
    return {
        "success": True,
        "message": result.get("message"),
        "log_entries": result.get("log_entries", []),
        "state_update": game_state.get_snapshot(),
        "xp_gained": xp_gained,
    }

@app.get("/state")
async def get_state():
    if not game_state:
        return {"error": "Not initialized"}
    return game_state.get_snapshot()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
