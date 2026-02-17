# Main Pygame GUI application
#
# Class to implement:
# - TenGUI: Main game interface manager
#   - __init__(window_size, fps): Initialize pygame, window, clock
#   - run(player1_agent, player2_agent): Main game loop
#   - handle_events(): Process mouse clicks, keyboard input, quit events
#   - update(): Update game state based on player/agent actions
#   - render(): Draw current game state using renderer
#   - show_menu(): Display start menu (human vs human, human vs AI, AI vs AI)
#   - show_game_over(winner): Display win/draw screen with replay option
#
# Game loop structure:
# 1. Show menu -> select game mode and opponents
# 2. Initialize game state
# 3. Main loop:
#    - Handle events (mouse clicks for human, AI calls for agents)
#    - Update game state on valid moves
#    - Render board, highlights, status
#    - Check for terminal state
# 4. Show game over screen
# 5. Option to restart or quit
