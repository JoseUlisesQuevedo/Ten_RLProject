# Main entry point for playing Ten
#
# Command-line interface for launching games
#
# Usage examples:
# - python scripts/play.py --gui
# - python scripts/play.py --gui --p1 human --p2 mcts
# - python scripts/play.py --gui --p2 rl_agent --model checkpoints/best.pth
# - python scripts/play.py --cli --p1 human --p2 random
#
# Arguments to implement:
# - --gui / --cli: Choose interface mode
# - --p1, --p2: Player types (human, random, heuristic, mcts, rl_agent)
# - --model: Path to trained model (for rl_agent)
# - --mcts-sims: Number of MCTS simulations (default 500)
#
# Implementation:
# 1. Parse command-line arguments
# 2. Initialize appropriate players/agents based on args
# 3. Launch GUI (gui/game_gui.py) or CLI (ten/display.py) interface
# 4. Run game loop until completion
