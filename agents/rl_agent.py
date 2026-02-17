# Reinforcement learning agent wrapper
#
# Class to implement:
# - RLAgent(Agent): Wrapper for trained neural network policy
#   - __init__(model_path, device): Load trained PyTorch model
#   - select_action(game_state): 
#     - Encode state to tensor
#     - Forward pass through network
#     - Apply legal move mask
#     - Sample from policy distribution (or take argmax for deterministic play)
#   - load_checkpoint(path): Load model weights from file
#
# This class bridges the trained RL model to the Agent interface
# so it can play in the GUI and arena alongside other agents
