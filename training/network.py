# Neural network architecture for Ten policy
#
# Classes to implement:
# - ResidualBlock(nn.Module): Residual/convolutional block for feature extraction
#   - Conv2d -> BatchNorm -> ReLU -> Conv2d -> BatchNorm -> ReLU (with skip connection)
#
# - TenPolicyNetwork(nn.Module): Main policy-value network
#   - Input: (batch, C, 9, 9) tensor (multi-channel board representation)
#   - Architecture:
#     - Initial conv layer (e.g., 64 filters)
#     - 4-6 residual blocks (64-128 filters each)
#     - Policy head: Conv -> Flatten -> Linear(81) with masked softmax
#     - Value head: Conv -> Flatten -> Linear(256) -> Linear(1) -> Tanh
#   - Forward method returns: (policy_logits, value_estimate)
#
# - apply_legal_move_mask(logits, legal_moves_mask): Set illegal action logits to -inf
#
# Architecture inspired by AlphaZero but adapted for PPO training
