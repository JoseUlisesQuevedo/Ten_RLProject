# Unit tests for core game logic (ten/game.py)
#
# Test cases to implement (≥20 tests):
#
# GameState tests:
# - test_initial_state(): Verify fresh game setup
# - test_apply_move_updates_state(): Move changes board correctly
# - test_apply_move_immutability(): Original state unchanged after apply_move
# - test_get_legal_moves_first_move(): Any board available on first move
# - test_get_legal_moves_normal(): Correct sent-to board
# - test_get_legal_moves_sent_to_won_board(): "Any board" rule triggers
# - test_get_legal_moves_sent_to_full_board(): "Any board" rule triggers
# - test_player_alternates(): Current player switches after each move
#
# Win detection tests:
# - test_micro_board_win_horizontal(): Detect row win in micro-board
# - test_micro_board_win_vertical(): Detect column win
# - test_micro_board_win_diagonal(): Detect diagonal win
# - test_macro_board_win_horizontal(): Game win via horizontal line
# - test_macro_board_win_vertical(): Game win via vertical line
# - test_macro_board_win_diagonal(): Game win via diagonal line
# - test_draw_condition(): All boards full, no winner
#
# Edge cases:
# - test_play_in_already_won_micro_board(): Should be illegal
# - test_illegal_move_rejection(): Invalid moves raise error or return None
# - test_occupied_cell(): Cannot play in filled cell
# - test_simultaneous_micro_wins(): Winning micro-board updates macro-board
# - test_game_over_no_more_moves(): is_terminal() returns True
