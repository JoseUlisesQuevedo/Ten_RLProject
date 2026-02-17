# Self-play training infrastructure
#
# Functions to implement:
# - create_self_play_env(agent_pool): Create env where opponent is sampled from agent pool
# - update_agent_pool(new_checkpoint, pool, max_size): Add new checkpoint, maintain pool size
# - generate_self_play_games(agent, num_games): Generate training data via self-play
# - save_game_buffer(games, filepath): Save game trajectories to disk
# - load_game_buffer(filepath): Load saved game data
#
# Self-play training loop:
# 1. Agent plays against itself (or past versions) to generate experience
# 2. Store game trajectories (state, action, reward tuples)
# 3. Train on collected experience
# 4. Add new checkpoint to opponent pool
# 5. Repeat
#
# This provides a curriculum where the agent continuously faces improving opponents
# (itself), which is key to converging to strong play
