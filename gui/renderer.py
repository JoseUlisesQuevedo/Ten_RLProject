# Pygame rendering logic for Ten board
#
# Classes/Functions to implement:
# - BoardRenderer: Handles all drawing operations
#   - __init__(screen, board_size, margin): Set up dimensions and colors
#   - draw_board(game_state): Render the complete 9x9 grid
#   - draw_micro_board(board, x, y, highlighted): Draw a single 3x3 micro-board
#   - draw_cell(value, x, y, size): Draw X, O, or empty cell
#   - draw_grid_lines(): Draw separators between micro-boards (thicker) and cells
#   - highlight_active_board(board_idx): Visual indicator for where player must play
#   - highlight_legal_moves(legal_moves): Show available cells (e.g., subtle color)
#   - draw_hover_effect(cell_coords): Preview where click will place mark
#   - draw_micro_board_winner(board_idx, winner): Overlay large X/O on won boards
#   - draw_status_bar(current_player, message): Bottom bar showing turn/status
#   - draw_win_animation(winning_line): Celebrate game completion
#
# - mouse_pos_to_cell(mouse_x, mouse_y): Convert pixel coordinates to (board_idx, cell_idx)
#
# Color scheme:
# - Background, grid lines (thin/thick), X color, O color, highlight colors
# - Active board highlight, legal move hints, hover preview
