# Core game logic for Ten (Ultimate Tic-Tac-Toe)
#
# Classes to implement:
# - GameState: Immutable representation of the current game state
#   - Holds: 9 micro-boards (3x3 each), macro-board status, current player, active board pointer
#   - Methods: get_legal_moves(), apply_move(), is_terminal(), get_winner()
#
# - Board: Helper class for 3x3 board operations
#   - Methods: check_winner(), is_full(), get_empty_cells()
#
# - MoveValidator: Validates moves according to Ten rules
#   - Methods: is_legal_move(), get_target_board()
#
# - WinChecker: Checks win conditions for micro and macro boards
#   - Methods: check_micro_board_win(), check_macro_board_win(), check_draw()
