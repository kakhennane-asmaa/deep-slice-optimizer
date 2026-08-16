import gym
import numpy as np
from gym import spaces

class FiveGNetworkSlicingEnv(gym.Env):
    def __init__(self):
        super().__init__()
        # ثلاثة شرائح: eMBB, URLLC, mMTC
        self.action_space = spaces.Box(low=0, high=1, shape=(3,), dtype=np.float32)
        self.observation_space = spaces.Box(low=0, high=1, shape=(6,), dtype=np.float32)
        self.state = np.zeros(6)
        self.total_resources = 1.0  # 100% من الموارد

    def step(self, action):
        # Normalize action to sum to 1
        action = action / np.sum(action)
        # Simulate demand
        demand = np.random.rand(3)
        # Compute QoS for each slice (simple formula)
        qos = np.minimum(action, demand) / demand
        reward = np.mean(qos) - 0.1 * np.sum(action)  # Balance QoS and energy
        # Update state
        self.state[:3] = demand
        self.state[3:] = action
        # Done after 100 steps
        done = False
        return self.state, reward, done, {}

    def reset(self):
        self.state = np.zeros(6)
        return self.state
