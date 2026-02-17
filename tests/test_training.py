# Unit tests for training components (training/*.py)
#
# Test cases to implement:
#
# TenPolicyNetwork tests:
# - test_network_forward_pass(): Network accepts correct input shape, returns policy+value
# - test_network_output_shapes(): Policy logits (81,), value scalar
# - test_policy_head_sums_to_one(): After softmax, probabilities sum to 1
# - test_value_head_range(): Value output in expected range (e.g., [-1, 1])
# - test_illegal_move_masking(): Masked actions have near-zero probability after softmax
# - test_network_gradients(): Backward pass works, gradients flow
#
# Training utilities tests:
# - test_config_loading(): config.yaml loads correctly
# - test_checkpoint_save_load(): Can save and restore model weights
# - test_encode_state_for_nn(): State encoding produces correct tensor shape
# - test_self_play_game_generation(): Self-play generates valid game trajectories
#
# Integration tests:
# - test_single_training_step(): PPO update step runs without errors
# - test_policy_improves_vs_random(): After minimal training, beats random >60%
