# Agent evaluation arena
#
# Pit two agents against each other for statistical evaluation
#
# Usage examples:
# - python scripts/arena.py --p1 mcts --p2 random --games 200
# - python scripts/arena.py --p1 rl_agent --model checkpoints/best.pth --p2 mcts --mcts-sims 1000 --games 500
#
# Arguments to implement:
# - --p1, --p2: Agent types
# - --games: Number of games to play
# - --swap: Play half games with colors swapped to account for first-move advantage
# - --model: Model path for RL agent
# - --mcts-sims: MCTS simulation budget
# - --output: Save results to JSON file
# - --verbose: Print game-by-game results
#
# Implementation:
# 1. Load both agents
# 2. Play N games (with optional color swapping)
# 3. Track: wins, losses, draws for each agent
# 4. Calculate statistics: win rate, draw rate, average game length
# 5. Print summary table
# 6. Optionally save detailed results to JSON
#
# Output format:
# ================================
# Arena Results (200 games)
# ================================
# Player 1: MCTS (500 sims)
# Player 2: Random
# --------------------------------
# P1 Wins:   180 (90.0%)
# P2 Wins:    15 (7.5%)
# Draws:       5 (2.5%)
# Avg Length: 42.3 moves
# ================================
