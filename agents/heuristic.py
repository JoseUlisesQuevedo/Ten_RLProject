# Heuristic-based agent implementation
#
# Class to implement:
# - HeuristicAgent(Agent): Hand-crafted rule-based player
#   - select_action(game_state): Choose move based on evaluation function
#
# Heuristics to implement:
# - Prioritize winning a micro-board if possible (immediate win)
# - Block opponent from winning a micro-board (immediate defense)
# - Prefer center cells (stronger strategic positions)
# - Prefer moves that send opponent to already-won/full boards (restricts opponent)
# - Prefer moves that contribute to macro-board lines
# - Avoid sending opponent to favorable positions
#
# Evaluation function should score each legal move and pick the highest-scoring one
