# Abstract base class for all agents
#
# Class to implement:
# - Agent(ABC): Base class defining the agent interface
#   - Methods:
#     - select_action(game_state) -> action: Choose an action given current state
#     - reset(): Reset agent state between games (if stateful)
#     - get_name() -> str: Return agent identifier for logging
#
# All agent implementations should inherit from this base class
# to ensure consistent API across random, heuristic, MCTS, and RL agents
