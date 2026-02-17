# Unit tests for agents (agents/*.py)
#
# Test cases to implement (≥10 tests):
#
# RandomAgent tests:
# - test_random_agent_returns_legal_move(): Action always in legal_moves
# - test_random_agent_distribution(): Over many samples, approximately uniform
#
# HeuristicAgent tests:
# - test_heuristic_takes_winning_move(): Wins micro-board when possible
# - test_heuristic_blocks_opponent_win(): Prevents opponent micro-board win
# - test_heuristic_prefers_center(): Chooses center over corner when equal value
#
# MCTSAgent tests:
# - test_mcts_returns_legal_move(): Action always in legal_moves
# - test_mcts_deterministic_with_seed(): Same seed produces same action
# - test_mcts_performance_vs_random(): Win rate >85% in 100 games
# - test_mcts_finds_forced_win(): Wins in 1-move-to-win positions
# - test_mcts_simulation_count_affects_strength(): More sims = better play
#
# General agent tests:
# - test_all_agents_implement_interface(): Each agent has select_action method
# - test_agents_handle_single_legal_move(): All agents pick the only legal move
# - test_agents_reset_between_games(): reset() clears any internal state
