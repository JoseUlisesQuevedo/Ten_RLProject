# PPO training script
#
# Main training loop using Stable-Baselines3 PPO
#
# Steps to implement:
# 1. Parse config file (config.yaml) for hyperparameters
# 2. Initialize TenEnv with opponent (random, heuristic, or self-play)
# 3. Create custom ActorCriticPolicy using TenPolicyNetwork
# 4. Initialize PPO model with:
#    - Learning rate, batch size, n_steps, n_epochs
#    - Entropy coefficient (for exploration)
#    - Clip range, value function coefficient
# 5. Set up callbacks:
#    - EvalCallback: Periodic evaluation vs. fixed opponents
#    - CheckpointCallback: Save model every N steps
#    - WandbCallback: Log metrics to Weights & Biases
# 6. Train model with model.learn(total_timesteps)
# 7. Save final checkpoint
#
# Command line args:
# - --config: Path to config.yaml
# - --resume: Path to checkpoint to resume from
# - --opponent: Opponent type (random/heuristic/self)
