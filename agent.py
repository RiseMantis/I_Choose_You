import torch
import random
import numpy as np
from collections import deque

from plotter import plot
from model import Linear_Qnet, QTrainer
from gba import BattleAI

MAX_MEMORY = 100_000
BATCH_SIZE = 1000
LR = 0.01

class Agent:
  
  def __init__(self):
    self.n_games = 0
    self.epsilon = 0
    self.gamma = 0.9
    self.memory = deque(maxlen=MAX_MEMORY)
    
    self.model = Linear_Qnet(313,256,10)
    self.trainer = QTrainer(self.model, lr=LR, gamma=self.gamma)
    
  def getMoveState(self, move):
    if move is None:
        return [0.0, 0.0, 0.0, 0.0, 0.0]
        
    return [
      float(move.power),
      float(move.pp),
      float(move.accuracy),
      float(move.kind), 
      float(move.type)
    ]
    
  def get_pkmn_states(self, trainer, lower_range = 0):
    teamState = []
    
    for i in range(6):
      if i < len(trainer.team) and i >= lower_range and trainer.team[i].alive:
        mon = trainer.team[i]
        
        base_features = [
          (mon.hp / mon.stats.hp) if mon.stats.hp > 0 else 0.0,
          float(mon.stats.attack),
          float(mon.stats.defense),
          float(mon.stats.sp_attack),
          float(mon.stats.sp_defense),
          float(mon.stats.speed)
        ]
        
        m0 = self.getMoveState(mon.moves[0] if len(mon.moves) > 0 else None)
        m1 = self.getMoveState(mon.moves[1] if len(mon.moves) > 1 else None)
        m2 = self.getMoveState(mon.moves[2] if len(mon.moves) > 2 else None)
        m3 = self.getMoveState(mon.moves[3] if len(mon.moves) > 3 else None)
        
        flat_mon_features = base_features + m0 + m1 + m2 + m3
        teamState.append(flat_mon_features)
      else:
        teamState.append([0.0] * 26)
        
    return teamState
    
  def get_state(self, game):
    playerMon = game.player.team[0]
    aliveState = 1 if playerMon.alive else 0
    
    player_team = np.array(self.get_pkmn_states(game.player, 0)).flatten().tolist()
    rival_team = np.array(self.get_pkmn_states(game.rival, 0)).flatten().tolist()
    
    flat_list = [aliveState] + player_team + rival_team
    
    return np.array(flat_list)
  
  def remember(self, state, action, reward, next_state, done):
    self.memory.append((state, action, reward, next_state, done))
    
  def train_long_memory(self):
    if len(self.memory) > BATCH_SIZE:
      mini_sample = random.sample(self.memory, BATCH_SIZE)
    else:
      mini_sample = self.memory
      
    states, actions, rewards, next_states, dones = zip(*mini_sample)
    
    self.trainer.train_step(states, actions, rewards, next_states, dones)
    
  def train_short_memory(self, state, action, reward, next_state, done):
    self.trainer.train_step(state, action, reward, next_state, done)
    
  def get_action(self, state):
    self.epsilon = 200 - self.n_games
    final_move = [0,0,0,0,0,0,0,0,0,0]
    
    if random.randint(0,240) < self.epsilon:
      move = random.randint(0,9)
      final_move[move] = 1
    else:
      state0 = torch.tensor(state, dtype=torch.float)
      
      prediction = self.model(state0)
      
      move = torch.argmax(prediction).item()
      
      final_move[move] = 1
      
    return final_move
  
def train():
  plot_scores = []
  plot_mean_scores = []
  
  total_score = 0
  total_reward = 0
  record = 0
  
  agent = Agent()
  game = BattleAI()
  
  while True:
    state_old = agent.get_state(game)
    act = agent.get_action(state_old)
    
    reward, done, score = game.playTurn(act)
    total_reward += reward
    
    state_new = agent.get_state(game)
    
    agent.train_short_memory(state_old, act, reward, state_new, done)
    
    agent.remember(state_old, act, reward, state_new, done)
    
    if done:
      game.reset()
      agent.n_games += 1
      agent.train_long_memory()
      
      if score > record:
        record = score
        agent.model.save()
        
      print("========")
      print("Game:", agent.n_games, end='  |  ')
      print("Score:", score, end='  |  ')
      print("Record:", record, end='  |  ')
      print("Total Reward:", total_reward)
        
      total_score += score
      total_reward = 0
      mean_score = total_score / agent.n_games
      plot_mean_scores.append(mean_score)
      plot_scores.append(score) 
      
      plot(plot_scores, plot_mean_scores)     
      
if __name__ == '__main__':
  train()
        
        
        
          