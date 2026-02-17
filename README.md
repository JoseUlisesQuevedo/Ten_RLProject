# Ten — Ultimate Tic-Tac-Toe + Deep RL Agent

A personal project to implement the board game **Ten** (Ultimate Tic-Tac-Toe) from scratch
and train a deep reinforcement learning agent to play it at a strong level.

## Game Rules (Ten / Ultimate Tic-Tac-Toe)

- A 3×3 **macro-board** where each cell contains a 3×3 **micro-board** (81 cells total).
- Players alternate turns placing their mark (X / O) in a micro-board cell.
- The micro-board you must play in is **determined by your opponent's last move**
  (the cell position within the micro-board maps to the macro-board position).
- If a player is sent to an already-won or full micro-board, they may play in **any** open micro-board.
- Win three micro-boards in a row (horizontal, vertical, or diagonal) on the macro-board to win.
- If all micro-boards are decided/full with no macro-line, the game is a **draw**.

---

## Tech Stack & Libraries

| Area | Recommended | Notes |
|---|---|---|
| Language | **Python 3.11+** | Ecosystem maturity for both game logic and ML |
| Game logic | Pure Python (+ `numpy`) | Keep it dependency-light; numpy for board representations |
| Testing | `pytest` | Unit tests for rules, edge cases |
| CLI play | `argparse` / `click` | Human-vs-human or human-vs-AI via terminal |
| GUI | **pygame** | Visual board for human play and AI demonstrations |
| Tensor library | **PyTorch 2.x** | More flexible than TF for research-style RL |
| RL framework | **Stable-Baselines3** | PPO implementation with good documentation |
| Self-play infra | Custom loop | Easier to debug than framework-managed self-play |
| Experiment tracking | **Weights & Biases** (`wandb`) or **TensorBoard** | Track reward curves, win-rates, hyperparams |
| Baseline search | **MCTS** (custom) | Monte Carlo Tree Search as comparison agent |

---

## Roadmap

### Phase 1 — Game Engine + GUI

> **Goal:** A fully correct, well-tested game engine with both GUI and CLI interfaces.

| # | Milestone | Deliverable |
|---|---|---|
| 1.1 | **Design board representation** | Data structure spec document (can be inline comments): 9 micro-boards (3×3 each), 1 macro-board state, current player, active micro-board pointer |
| 1.2 | **Implement `GameState` class** | Core state representation with numpy arrays or nested structures |
| 1.3 | **Implement `get_legal_moves()` method** | Returns list of valid cell indices respecting "sent-to" rule and "any board" fallback |
| 1.4 | **Implement `apply_move()` method** | Pure function: `apply_move(state, action) → new_state` (immutable) |
| 1.5 | **Implement micro-board win detection** | Method to check if a 3×3 micro-board has a winner |
| 1.6 | **Implement macro-board win detection** | Method to check if the game is won/drawn based on macro-board state |
| 1.7 | **Write ≥ 20 unit tests** | Cover: normal moves, sent-to-won-board fallback, micro-wins, macro-wins, draws, illegal move rejection, edge cases |
| 1.8 | **Implement CLI interface** | `play.py` script: text-based board display, coordinate input parser, two-human game loop |
| 1.9 | **Implement pygame GUI** | Visual 9×9 grid rendering, mouse click handling, turn indicators, win/draw screens |
| 1.10 | **GUI human-vs-human mode** | Fully playable two-player game with visual feedback |

**Phase 1 Complete When:**
- `pytest` shows ≥ 20 tests passing with ≥ 95% coverage on game logic
- `python play.py --gui` launches a playable GUI game
- `python play.py --cli` works for terminal play
- Code includes: `GameState`, `Board`, `MoveValidator`, `WinChecker` classes (or equivalent)

---

### Phase 2 — Baseline AI Agents

> **Goal:** Non-learning agents to serve as training opponents and benchmarks.

| # | Milestone | Deliverable |
|---|---|---|
| 2.1 | **Define `Agent` abstract base class** | Interface with `select_action(state) → action` method |
| 2.2 | **Implement `RandomAgent` class** | Uniformly samples from legal moves |
| 2.3 | **Implement `HeuristicAgent` class** | Hand-crafted evaluation: prefer center, block/win micro-boards, prioritize macro-board tactics |
| 2.4 | **Implement `MCTSAgent` class** | Vanilla Monte Carlo Tree Search with configurable simulation count (100–1000) |
| 2.5 | **Write ≥ 10 agent tests** | Verify agents return legal moves, MCTS beats random >90% of time |
| 2.6 | **Implement arena evaluation script** | `arena.py` plays N games between any two agents, outputs win/draw/loss statistics |
| 2.7 | **GUI integration for AI agents** | Update GUI to support human-vs-AI and AI-vs-AI modes |

**Phase 2 Complete When:**
- `python arena.py --p1 mcts --p2 random --games 200` outputs results
- `python play.py --gui --opponent mcts` lets you play against MCTS in the GUI
- Code includes: `Agent`, `RandomAgent`, `HeuristicAgent`, `MCTSAgent` classes
- MCTS(500 sims) achieves >85% win rate vs. random

---

### Phase 3 — RL Environment Wrapper

> **Goal:** Wrap the game engine in a Gymnasium-compatible interface for RL training.

| # | Milestone | Deliverable |
|---|---|---|
| 3.1 | **Implement `TenEnv(gymnasium.Env)` class** | With `reset()`, `step(action)`, `render()` methods |
| 3.2 | **Define observation encoding** | Multi-channel tensor: (C, 9, 9) where channels = [X positions, O positions, legal move mask, micro-board status, macro-board status] |
| 3.3 | **Define action space** | Discrete(81) with illegal action masking |
| 3.4 | **Implement reward function** | Sparse rewards: +1 win, −1 loss, 0 draw (optional: +0.1 for micro-board wins) |
| 3.5 | **Write ≥ 8 environment tests** | Verify Gym API compliance, reward correctness, observation shape, episode termination |
| 3.6 | **Validate with `check_env()`** | Pass `gymnasium.utils.env_checker.check_env()` |
| 3.7 | **Test env with random policy** | Run 100+ episodes to verify no crashes, correct game flow |

**Phase 3 Complete When:**
- `TenEnv` passes `check_env()` with no errors
- Code includes: `TenEnv` class with proper observation/action spaces
- Can run: `env = TenEnv(); obs, info = env.reset(); env.step(action)`

---

### Phase 4 — Deep RL Training (PPO)

> **Goal:** Train a neural network policy via self-play to reach strong performance.

| # | Milestone | Deliverable |
|---|---|---|
| 4.1 | **Design CNN policy network** | Architecture spec: input (C,9,9) → conv layers → policy head (81-d) + value head (1-d). Start with 4–6 conv blocks, 64–128 filters |
| 4.2 | **Implement `TenPolicyNetwork` class** | PyTorch model with masked softmax for policy output |
| 4.3 | **Implement illegal-move masking** | Apply legal-move mask to logits before action sampling |
| 4.4 | **Set up PPO training script** | Using Stable-Baselines3 PPO with custom policy network |
| 4.5 | **Train vs. random opponent** | Baseline training: agent plays as both X and O against RandomAgent |
| 4.6 | **Implement opponent curriculum** | Progressive training: random → heuristic → MCTS(100) → MCTS(500) |
| 4.7 | **Implement self-play training loop** | Agent plays against copies of itself or checkpoint pool |
| 4.8 | **Set up experiment tracking** | Wandb or TensorBoard logging: episode reward, win rate, policy entropy, value loss |
| 4.9 | **Implement evaluation checkpoints** | Every 50k steps: freeze model, play 100 games vs. MCTS(500), log win rate |
| 4.10 | **Hyperparameter tuning** | Grid/random search over: learning rate, entropy coefficient, discount factor, batch size |
| 4.11 | **Train to target performance** | Agent achieves ≥ 60% win rate vs. MCTS(1000) over 200 games |

**Phase 4 Complete When:**
- Trained model checkpoint exists that beats MCTS(1000) >60% of the time
- Code includes: `TenPolicyNetwork`, `train_ppo.py`, `self_play.py`, `config.yaml`
- Training curves show convergence (uploaded to wandb/tensorboard)
- GUI can load trained agent: `python play.py --gui --opponent rl_agent --model checkpoints/best.pth`

---

### Phase 5 — Polish & Stretch Goals

| # | Milestone | Deliverable |
|---|---|---|
| 5.1 | **Enhanced GUI visuals** | Animations, board highlights, move history panel |
| 5.2 | **ELO rating system** | Track ELO across training, assign ratings to all agents |
| 5.3 | **Model interpretability** | Visualize saliency maps or attention on the board state |
| 5.4 | **Deployment packaging** | Standalone executable (PyInstaller) or web demo (Flask/FastAPI + JS frontend) |
| 5.5 | **Documentation & write-up** | Technical report: architecture decisions, training methodology, results analysis |
| 5.6 | **AlphaZero upgrade (optional)** | Replace PPO with AlphaZero-style MCTS + neural net training |

---

## Suggested Project Structure

```
Ten_RLProject/
├── README.md
├── requirements.txt
├── .gitignore
├── ten/
│   ├── __init__.py
│   ├── game.py          # GameState, Board classes
│   ├── env.py           # TenEnv (Gymnasium wrapper)
│   ├── display.py       # Console rendering utilities
│   └── utils.py         # Encoding helpers, constants
├── agents/
│   ├── __init__.py
│   ├── base.py          # Agent abstract base class
│   ├── random_agent.py
│   ├── heuristic.py
│   ├── mcts.py
│   └── rl_agent.py      # Neural net policy wrapper
├── training/
│   ├── __init__.py
│   ├── network.py       # TenPolicyNetwork (PyTorch)
│   ├── train_ppo.py     # PPO training script
│   ├── self_play.py     # Self-play loop
│   └── config.yaml      # Hyperparameters
├── gui/
│   ├── __init__.py
│   ├── game_gui.py      # Pygame main loop
│   ├── renderer.py      # Board rendering logic
│   └── assets/          # Images, fonts (if needed)
├── scripts/
│   ├── play.py          # Main entry point (--gui or --cli)
│   └── arena.py         # Agent-vs-agent evaluation
├── tests/
│   ├── test_game.py
│   ├── test_env.py
│   ├── test_agents.py
│   └── test_training.py
├── notebooks/
│   └── exploration.ipynb  # Prototyping & visualization
└── checkpoints/         # Saved models
    └── .gitkeep
```

---

## Key Design Decisions

1. **Board representation** — Use numpy arrays for performance and convenience. Shape: (9, 3, 3) for micro-boards.
2. **State immutability** — `apply_move()` returns new state (crucial for MCTS and self-play stability).
3. **PPO-first approach** — Simpler to debug than AlphaZero; migrate to AlphaZero in Phase 5 if desired.
4. **Reward shaping** — Start sparse (+1/−1). Add micro-board rewards only if learning stalls.
5. **Action masking** — CRITICAL: mask illegal actions in policy output to prevent invalid moves during training.

---

## Getting Started

```bash
# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install --upgrade pip
pip install numpy pytest gymnasium torch stable-baselines3 pygame wandb

# Verify installation
python -c "import torch; import pygame; print('Setup complete!')"

# Run tests (after implementing Phase 1)
pytest tests/ -v

# Play game (after Phase 1)
python scripts/play.py --gui

# Train agent (after Phase 4)
python training/train_ppo.py --config training/config.yaml
```

---

## Success Metrics by Phase

| Phase | Key Metric |
|---|---|
| Phase 1 | ≥ 20 unit tests passing, GUI playable |
| Phase 2 | MCTS(500) beats random >85%, GUI supports AI opponents |
| Phase 3 | `TenEnv` passes `check_env()` |
| Phase 4 | RL agent beats MCTS(1000) >60% in 200-game match |
| Phase 5 | Deployable standalone app or web demo |

---

## References

- [Ultimate Tic-Tac-Toe rules](https://en.wikipedia.org/wiki/Ultimate_tic-tac-toe)
- [AlphaZero paper (Silver et al., 2017)](https://arxiv.org/abs/1712.01815)
- [PPO paper (Schulman et al., 2017)](https://arxiv.org/abs/1707.06347)
- [Stable-Baselines3 docs](https://stable-baselines3.readthedocs.io/)
- [Gymnasium docs](https://gymnasium.farama.org/)
- [Pygame documentation](https://www.pygame.org/docs/)
