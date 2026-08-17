import os
import argparse
import yaml
import numpy as np
import torch
import gymnasium as gym
import flappy_bird_gymnasium
from dqn import DQN

def evaluate_agent(param_set, num_episodes, render):
    """
    Evaluates a trained agent for a set number of episodes with exploration disabled.
    """
    print(f"\nEvaluating agent for parameter set: {param_set}")
    
    # Load model configuration to verify paths
    model_path = os.path.join("runs", f"{param_set}.pt")
    if not os.path.exists(model_path):
        print(f"Error: Model checkpoint '{model_path}' not found! Please train the model first.")
        return
    
    # Create gymnasium environment
    env = gym.make("FlappyBird-v0", render_mode="human" if render else None, use_lidar=True)
    num_states = env.observation_space.shape[0]
    num_actions = env.action_space.n
    
    # Device setup
    device = "cuda" if torch.cuda.is_available() else ("mps" if torch.backends.mps.is_available() else "cpu")
    print(f"Using device: {device}")
    
    # Load policy DQN
    model = DQN(num_states, num_actions).to(device)
    model.load_state_dict(torch.load(model_path, map_location=device))
    model.eval()
    
    rewards = []
    
    for ep in range(num_episodes):
        state, _ = env.reset()
        state = torch.tensor(state, dtype=torch.float, device=device)
        terminated = False
        ep_reward = 0
        
        while not terminated:
            with torch.no_grad():
                # Exploit learned policy (greedy action selection)
                action = model(state.unsqueeze(0)).squeeze().argmax().item()
            
            state, reward, terminated, _, _ = env.step(action)
            state = torch.tensor(state, dtype=torch.float, device=device)
            ep_reward += reward
            
        rewards.append(ep_reward)
        print(f"  Episode {ep+1}/{num_episodes}: Reward = {ep_reward}")
        
    env.close()
    
    # Calculate statistics
    mean_reward = np.mean(rewards)
    std_reward = np.std(rewards)
    max_reward = np.max(rewards)
    min_reward = np.min(rewards)
    
    print("\n" + "="*40)
    print(f" EVALUATION STATISTICS FOR {param_set.upper()}")
    print("="*40)
    print(f"Episodes evaluated: {num_episodes}")
    print(f"Mean Reward:        {mean_reward:.2f}")
    print(f"Std Deviation:      {std_reward:.2f}")
    print(f"Max Reward:         {max_reward:.2f}")
    print(f"Min Reward:         {min_reward:.2f}")
    print("="*40 + "\n")


def plot_learning_curve(param_set, window=50):
    """
    Plots the reward history of a single training run, showing raw rewards,
    a rolling average, and the epsilon exploration decay.
    """
    import pandas as pd
    import matplotlib.pyplot as plt
    
    csv_path = os.path.join("runs", f"{param_set}_history.csv")
    if not os.path.exists(csv_path):
        print(f"Error: Training history file '{csv_path}' not found!")
        return
    
    df = pd.read_csv(csv_path)
    if len(df) == 0:
        print(f"Error: Training history '{csv_path}' has no data.")
        return
    
    fig, ax1 = plt.subplots(figsize=(11, 6))
    
    # Plot raw rewards with transparency to avoid clutter
    ax1.plot(df['episode'], df['reward'], color='deepskyblue', alpha=0.3, label='Raw Reward')
    
    # Plot rolling average for smoothing the trend line
    if len(df) >= window:
        rolling_mean = df['reward'].rolling(window=window).mean()
        ax1.plot(df['episode'], rolling_mean, color='royalblue', linewidth=2, label=f'Rolling Mean (w={window})')
    else:
        rolling_mean = df['reward'].rolling(window=max(1, len(df)//2)).mean()
        ax1.plot(df['episode'], rolling_mean, color='royalblue', linewidth=2, label='Rolling Mean')
        
    ax1.set_xlabel('Episodes', fontsize=12, labelpad=10)
    ax1.set_ylabel('Reward (Score)', color='royalblue', fontsize=12)
    ax1.tick_params(axis='y', labelcolor='royalblue')
    ax1.grid(True, linestyle="--", alpha=0.5)
    
    # Plot epsilon on the secondary axis
    ax2 = ax1.twinx()
    ax2.plot(df['episode'], df['epsilon'], color='crimson', linestyle='--', alpha=0.8, label='Epsilon')
    ax2.set_ylabel('Epsilon (Exploration Rate)', color='crimson', fontsize=12)
    ax2.tick_params(axis='y', labelcolor='crimson')
    
    # Combine legend handles from both axes
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
    
    plt.title(f'Flappy Bird RL Training History - {param_set}', fontsize=14, fontweight='bold', pad=15)
    fig.tight_layout()
    
    output_path = os.path.join("runs", f"{param_set}_learning_curve.png")
    plt.savefig(output_path, dpi=300)
    print(f"Learning curve plot saved to: {output_path}")
    plt.close()


def compare_runs(param_sets, window=50):
    """
    Plots the smoothed rolling average rewards of multiple training runs for side-by-side comparison.
    """
    import pandas as pd
    import matplotlib.pyplot as plt
    
    plt.figure(figsize=(11, 6))
    plt.grid(True, linestyle="--", alpha=0.5)
    
    colors = ['#1f77b4', '#2ca02c', '#ff7f0e', '#d62728', '#9467bd', '#8c564b']
    plotted_any = False
    
    for i, param_set in enumerate(param_sets):
        csv_path = os.path.join("runs", f"{param_set}_history.csv")
        if not os.path.exists(csv_path):
            print(f"Warning: History file for '{param_set}' not found at {csv_path}. Skipping.")
            continue
        
        df = pd.read_csv(csv_path)
        if len(df) == 0:
            continue
            
        color = colors[i % len(colors)]
        
        # Plot raw reward with high transparency
        plt.plot(df['episode'], df['reward'], color=color, alpha=0.1)
        
        # Plot rolling mean
        if len(df) >= window:
            rolling_mean = df['reward'].rolling(window=window).mean()
            plt.plot(df['episode'], rolling_mean, color=color, linewidth=2, label=f'{param_set} (w={window})')
        else:
            rolling_mean = df['reward'].rolling(window=max(1, len(df)//2)).mean()
            plt.plot(df['episode'], rolling_mean, color=color, linewidth=2, label=f'{param_set}')
            
        plotted_any = True
            
    if not plotted_any:
        print("Error: No training histories found for comparison.")
        plt.close()
        return
        
    plt.xlabel('Episodes', fontsize=12, labelpad=10)
    plt.ylabel('Smoothed Reward (Score)', fontsize=12)
    plt.title('Comparison of Flappy Bird RL Configurations', fontsize=14, fontweight='bold', pad=15)
    plt.legend(loc='upper left')
    plt.tight_layout()
    
    output_path = os.path.join("runs", "compare_learning_curves.png")
    plt.savefig(output_path, dpi=300)
    print(f"Comparison plot saved to: {output_path}")
    plt.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Evaluate RL checkpoints and generate metrics/learning curves.")
    parser.add_argument('param_sets', nargs='+', help="Parameter set name(s) (e.g. flappybirdv0). Provide multiple for comparison.")
    parser.add_argument('--eval', action='store_true', help="Run evaluation of a trained checkpoint.")
    parser.add_argument('--plot', action='store_true', help="Plot training learning curve for a single run.")
    parser.add_argument('--compare', action='store_true', help="Compare multiple training runs side-by-side.")
    parser.add_argument('--episodes', type=int, default=10, help="Number of episodes to run during evaluation (default: 10).")
    parser.add_argument('--render', action='store_true', help="Render Pygame screen during evaluation.")
    parser.add_argument('--window', type=int, default=50, help="Rolling average window size for smoothing (default: 50).")
    
    args = parser.parse_args()
    
    # Ensure runs directory exists
    os.makedirs("runs", exist_ok=True)
    
    # Run requests based on CLI flags
    if args.eval:
        # Evaluate only the first parameter set specified
        evaluate_agent(args.param_sets[0], args.episodes, args.render)
        
    if args.plot:
        # Plot learning curve only for the first parameter set
        plot_learning_curve(args.param_sets[0], args.window)
        
    if args.compare:
        if len(args.param_sets) < 2:
            print("Warning: Please specify at least two parameter sets to generate a comparison plot.")
        compare_runs(args.param_sets, args.window)
        
    if not (args.eval or args.plot or args.compare):
        print("Please choose an action: --eval, --plot, and/or --compare.")
        parser.print_help()
