# Gymnasium-compatible environment wrapper for Ten
#
# Classes to implement:
# - TenEnv(gymnasium.Env): RL environment for training agents
#   - observation_space: Multi-channel tensor (C, 9, 9)
#   - action_space: Discrete(81) with illegal action masking
#   - Methods: reset(), step(), render(), close()
#
# Observation encoding:
# - Channel 0: X positions (1 where X, 0 elsewhere)
# - Channel 1: O positions (1 where O, 0 elsewhere)  
# - Channel 2: Legal move mask (1 for legal, 0 for illegal)
# - Channel 3: Micro-board status (encoded wins/draws)
# - Channel 4: Macro-board status
#
# Reward function:
# - +1 for win, -1 for loss, 0 for draw
# - Optional: +0.1 for winning a micro-board
