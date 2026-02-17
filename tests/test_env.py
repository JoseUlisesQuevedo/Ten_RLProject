# Unit tests for Gymnasium environment (ten/env.py)
#
# Test cases to implement (≥8 tests):
#
# - test_env_initialization(): TenEnv() creates valid env with correct spaces
# - test_reset_returns_valid_observation(): obs shape matches observation_space
# - test_step_returns_correct_tuple(): (obs, reward, terminated, truncated, info)
# - test_action_space_size(): Discrete(81) space
# - test_observation_space_shape(): Correct multi-channel tensor shape
# - test_legal_move_mask_in_obs(): Mask channel correctly identifies legal moves
# - test_reward_on_win(): +1 for winning move
# - test_reward_on_loss(): -1 for losing
# - test_reward_on_draw(): 0 for draw
# - test_episode_terminates_on_game_end(): terminated flag set correctly
# - test_invalid_action_handling(): Illegal move raises error or returns large negative reward
# - test_gymnasium_check_env(): Passes gymnasium.utils.env_checker.check_env()
# - test_reset_info_dict(): Info contains useful debugging information
# - test_multiple_episodes(): Can reset and play multiple episodes
