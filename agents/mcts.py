# Monte Carlo Tree Search agent implementation
#
# Classes to implement:
# - MCTSNode: Tree node for MCTS search
#   - Stores: state, parent, children, visit_count, win_count, untried_actions
#   - Methods: uct_value(), select_child(), expand(), update()
#
# - MCTSAgent(Agent): Tree search-based agent
#   - __init__(num_simulations): Configure search budget (e.g., 100-1000 rollouts)
#   - select_action(game_state): Run MCTS and return best action
#   - search(root_state): Execute MCTS iterations (selection, expansion, simulation, backpropagation)
#   - simulate(state): Random rollout to terminal state
#
# Algorithm:
# 1. Selection: Traverse tree using UCT (Upper Confidence Bound for Trees)
# 2. Expansion: Add new child node for unexplored action
# 3. Simulation: Play out game randomly from new node
# 4. Backpropagation: Update visit/win counts up the tree
#
# This serves as the strong baseline opponent for RL training
