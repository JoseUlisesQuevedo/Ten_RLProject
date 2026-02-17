# Utility functions and constants for Ten
#
# Constants:
# - PLAYER_X, PLAYER_O, EMPTY: Player/cell markers
# - BOARD_SIZE, MICRO_BOARDS: Dimension constants
# - WINNING_LINES: All possible 3-in-a-row combinations
#
# Helper functions:
# - action_to_coords(action): Convert flat action index (0-80) to (board_idx, cell_idx)
# - coords_to_action(board_idx, cell_idx): Convert coordinates to flat action index
# - encode_state_for_nn(game_state): Convert GameState to neural network input tensor
# - decode_action_from_nn(nn_output, legal_moves): Sample action from NN policy output
# - get_symmetries(state, action): Generate board symmetries for data augmentation
