import pygame
from pygame import key
from pokeCenter import Move, Stats, Pokemon, Rival, Player
import random
import numpy as np
import sys

pygame.init()

screen = pygame.display.set_mode((1280,720), pygame.RESIZABLE)
pygame.display.set_caption("Game ON")

font = pygame.font.SysFont("Arial", 36)
clock = pygame.time.Clock()

screen.fill((30, 30, 30))

PkmnMoves = [
    # --- Normal ---
    Move(40,  0, 1, 35, 100),  # Tackle
    Move(40,  0, 1, 35, 100),  # Pound
    Move(40,  0, 1, 35, 100),  # Scratch
    Move(0,   0, 0, 40, 100),  # Growl
    Move(0,   0, 0, 20, 100),  # Swords Dance
    Move(0,   0, 0, 10, 100),  # Recover
    Move(0,   0, 0, 10, 100),  # Protect
    Move(40,  0, 1, 30, 100),  # Quick Attack
    Move(85,  0, 1, 15, 100),  # Body Slam
    Move(120, 0, 1, 15, 100),  # Double-Edge
    Move(70,  0, 1, 20, 100),  # Facade
    Move(150, 0, 2, 5,  90),   # Hyper Beam

    # --- Fire ---
    Move(40,  1, 2, 25, 100),  # Ember
    Move(90,  1, 2, 15, 100),  # Flamethrower
    Move(110, 1, 2, 5,  85),   # Fire Blast
    Move(0,   1, 0, 15, 85),   # Will-O-Wisp
    Move(60,  1, 1, 25, 100),  # Flame Wheel
    Move(75,  1, 1, 15, 100),  # Fire Punch
    Move(130, 1, 2, 5,  90),   # Overheat
    Move(120, 1, 1, 15, 100),  # Flare Blitz

    # --- Water ---
    Move(40,  2, 2, 25, 100),  # Water Gun
    Move(90,  2, 2, 15, 100),  # Surf
    Move(110, 2, 2, 5,  80),   # Hydro Pump
    Move(40,  2, 1, 20, 100),  # Aqua Jet
    Move(80,  2, 1, 15, 100),  # Waterfall
    Move(80,  2, 2, 15, 100),  # Scald
    Move(90,  2, 2, 10, 85),   # Muddy Water

    # --- Grass ---
    Move(45,  3, 1, 25, 100),  # Vine Whip
    Move(55,  3, 1, 25, 95),   # Razor Leaf
    Move(120, 3, 2, 10, 100),  # Solar Beam
    Move(75,  3, 2, 10, 100),  # Giga Drain
    Move(90,  3, 1, 15, 100),  # Leaf Blade
    Move(90,  3, 2, 10, 100),  # Energy Ball
    Move(80,  3, 1, 15, 100),  # Seed Bomb

    # --- Rock ---
    Move(50,  4, 1, 15, 90),   # Rock Throw
    Move(75,  4, 1, 10, 90),   # Rock Slide
    Move(0,   4, 0, 20, 100),  # Stealth Rock
    Move(60,  4, 1, 15, 95),   # Rock Tomb
    Move(80,  4, 2, 20, 100),  # Power Gem
    Move(100, 4, 1, 5,  80),   # Stone Edge
    Move(60,  4, 2, 5,  100),  # Ancient Power

    # --- Ground ---
    Move(100, 5, 1, 10, 100),  # Earthquake
    Move(80,  5, 1, 10, 100),  # Dig
    Move(55,  5, 2, 15, 95),   # Mud Shot
    Move(60,  5, 1, 20, 100),  # Bulldoze
    Move(90,  5, 2, 10, 100),  # Earth Power

    # --- Flying ---
    Move(40,  6, 2, 35, 100),  # Gust
    Move(60,  6, 1, 35, 100),  # Wing Attack
    Move(75,  6, 2, 15, 95),   # Air Slash
    Move(35,  6, 1, 35, 100),  # Peck
    Move(120, 6, 1, 15, 100),  # Brave Bird
    Move(110, 6, 2, 10, 70),   # Hurricane
    Move(60,  6, 1, 20, 100),  # Aerial Ace

    # --- Bug ---
    Move(60,  7, 1, 20, 100),  # Bug Bite
    Move(80,  7, 1, 15, 100),  # X-Scissor
    Move(50,  7, 2, 20, 100),  # Struggle Bug
    Move(120, 7, 1, 10, 85),   # Megahorn
    Move(80,  7, 1, 10, 100),  # Leech Life

    # --- Electric ---
    Move(40,  8, 2, 30, 100),  # Thunder Shock
    Move(90,  8, 2, 15, 100),  # Thunderbolt
    Move(110, 8, 2, 10, 70),   # Thunder
    Move(0,   8, 0, 20, 90),   # Thunder Wave
    Move(65,  8, 1, 20, 100),  # Spark
    Move(90,  8, 1, 15, 100),  # Wild Charge
    Move(80,  8, 2, 15, 100),  # Discharge

    # --- Steel ---
    Move(80,  9, 1, 15, 100),  # Iron Head
    Move(80,  9, 2, 10, 100),  # Flash Cannon
    Move(40,  9, 1, 30, 100),  # Bullet Punch
    Move(90,  9, 1, 10, 90),   # Meteor Mash
    Move(100, 9, 1, 15, 75),   # Iron Tail

    # --- Dark ---
    Move(60,  10, 1, 25, 100), # Bite
    Move(80,  10, 1, 15, 100), # Crunch
    Move(70,  10, 1, 5,  100), # Sucker Punch
    Move(80,  10, 2, 15, 100), # Dark Pulse
    Move(95,  10, 1, 15, 100), # Foul Play

    # --- Psychic ---
    Move(50,  11, 2, 25, 100), # Confusion
    Move(90,  11, 2, 10, 100), # Psychic
    Move(65,  11, 2, 20, 100), # Psybeam
    Move(80,  11, 1, 15, 90),  # Zen Headbutt
    Move(70,  11, 1, 20, 100), # Psycho Cut

    # --- Ghost ---
    Move(30,  12, 1, 30, 100), # Lick
    Move(80,  12, 2, 15, 100), # Shadow Ball
    Move(30,  12, 1, 15, 100), # Astonish
    Move(70,  12, 1, 15, 100), # Shadow Claw
    Move(90,  12, 1, 10, 100), # Phantom Force

    # --- Fighting ---
    Move(50,  13, 1, 25, 100), # Karate Chop
    Move(120, 13, 1, 5,  100), # Close Combat
    Move(75,  13, 1, 15, 100), # Brick Break
    Move(80,  13, 2, 20, 100), # Aura Sphere
    Move(120, 13, 2, 5,  70),  # Focus Blast

    # --- Poison ---
    Move(15,  14, 1, 35, 100), # Poison Sting
    Move(90,  14, 2, 10, 100), # Sludge Bomb
    Move(0,   14, 0, 10, 90),  # Toxic
    Move(40,  14, 2, 30, 100), # Acid
    Move(95,  14, 2, 10, 100), # Sludge Wave
    Move(80,  14, 1, 20, 100), # Poison Jab

    # --- Ice ---
    Move(40,  15, 1, 30, 100), # Ice Shard
    Move(90,  15, 2, 10, 100), # Ice Beam
    Move(25,  15, 1, 30, 100), # Icicle Spear
    Move(110, 15, 2, 5,  70),  # Blizzard
    Move(75,  15, 1, 15, 100), # Ice Punch

    # --- Fairy ---
    Move(40,  16, 2, 30, 100), # Fairy Wind
    Move(95,  16, 2, 15, 100), # Moonblast
    Move(50,  16, 2, 10, 100), # Draining Kiss
    Move(80,  16, 2, 10, 100), # Dazzling Gleam
    Move(90,  16, 1, 10, 90),  # Play Rough

    # --- Dragon ---
    Move(60,  17, 2, 20, 100), # Dragon Breath
    Move(80,  17, 1, 15, 100), # Dragon Claw
    Move(85,  17, 2, 10, 100), # Dragon Pulse
    Move(130, 17, 2, 5,  90),  # Draco Meteor
    Move(120, 17, 1, 10, 100), # Outrage
]

stat_lower_bound = 30
stat_upper_bound = 150

"""
Reward system:
For defeating one pkmn - 10 points
For defeating the rival - 50 points
For every alive pokemon - 5 points
Reward += damage dealt * some modifier (maybe)
"""

class BattleAI:
  
  def __init__(
    self
  ):
    screen = pygame.display.set_mode((1280,720), pygame.RESIZABLE)
    pygame.display.set_caption("Game ON")
    self.clock = pygame.time.Clock()
    self.reset()
    
  def createPkmn(self):
    type1 = random.randint(0,17)
    type2 = random.randint(0,17)
    
    moves = []
    for i in range(4):
      move = PkmnMoves[random.randint(0, len(PkmnMoves) - 1)]
      moves.append(move)
    
    s = np.random.randint(stat_lower_bound, stat_upper_bound, size=6)
    stats = Stats(s[0], s[1], s[2], s[3], s[4], s[5])
    
    if type1 == type2:
      return Pokemon(type1, None, moves, stats)
    else:
      return Pokemon(type1, type2, moves, stats)
  
  def reset(self):
    self.turns = 0
    team = []
    myTeam = []
    self.damageDealt = 0
    self.logs = []
    self.score = 0
    for i in range(6):
      team.append(self.createPkmn())
      myTeam.append(self.createPkmn())
      
    healCount = random.randint(1, 4)
    rival = Rival(team, healCount)
    self.rival = rival
    
    player = Player(myTeam, healCount, rival)
    self.player = player
    
  def update_ui(self, logs):
    screen.fill((30, 30, 30))
    startX = 50
    startY = 50
    for message in logs:
      text_surface = font.render(message, True, (255, 255, 255))
      screen.blit(text_surface, (startX, startY))
      startY += 40
    pygame.display.flip()
    clock.tick(60)
    
  def playTurn(self, act):
    self.turns += 1
    self.logs.append(f"--- Turn {self.turns} ---")
    
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
        quit()
    
    reward = 0
    done = False
    playerTurn = True
    rivalTurn = True
    
    if self.player.num_mons == 0 or self.rival.num_mons == 0:
      self.logs.append("GAME OVER")
      if self.rival.num_mons == 0:
        self.logs.append("RIVAL DEFEATED")
        reward += 50
      done = True
      self.score += self.damageDealt // 1000
      reward += self.damageDealt // 1000
      reward += self.player.num_mons * 3
      self.score += self.player.num_mons * 0.5
      self.update_ui(self.logs)
      return reward, done, self.score
    
    playerAction = self.player.actionStatus(act)
    
    if playerAction == 2 or playerAction == 0:
      if playerAction == 2:
        self.logs.append("Player switched mon")
      else:
        self.logs.append("Player used heal")
        
      self.player.action(act)
      playerTurn = False
    
    rivalAction = self.rival.action(self.player.team[0])
    
    if rivalAction == -1:
      self.logs.append("Rival did something else than attacking")
      rivalTurn = False
    
    if not playerTurn and not rivalTurn:
      return reward, done, self.score
    
    if self.player.team[0].stats.speed > self.rival.team[0].stats.speed:
      if playerTurn:
        dmg = self.player.action(act)
        self.damageDealt += dmg
        self.rival.team[0].hp -= dmg
        
        self.logs.append(f"Player's Pokemon dealt {dmg}")
        
        
        if self.rival.team[0].hp <= 0:
          self.logs.append("Rival's Pokemon fainted")
          reward += 10
          self.score += 1
          rivalTurn = False
          self.rival.team[0].alive = False
          self.rival.num_mons -= 1
          self.rival.switchMon(self.rival.num_mons - 1)
          
      if rivalTurn:
        self.player.team[0].hp -= rivalAction
        self.logs.append(f"Rival's Pokemon dealt {rivalAction}")
        

        if self.player.team[0].hp <= 0:
          self.logs.append("PLayer's Pokemon fainted")
          self.player.team[0].alive = False
          self.player.num_mons -= 1
          self.player.switchMon(self.player.num_mons - 1)
          
    else:
      if rivalTurn:
        self.player.team[0].hp -= rivalAction
        self.logs.append(f"Rival's Pokemon dealt {rivalAction}")

        if self.player.team[0].hp <= 0:
          self.logs.append("PLayer's Pokemon fainted")
          playerTurn = False
          self.player.team[0].alive = False
          self.player.num_mons -= 1
          self.player.switchMon(self.player.num_mons - 1)
      
      if playerTurn:
        dmg = self.player.action(act)
        self.rival.team[0].hp -= dmg
        
        self.logs.append(f"Player's Pokemon dealt {dmg}")
        
        if self.rival.team[0].hp <= 0:
          self.logs.append("Rival's Pokemon fainted")
          reward += 10
          self.score += 1
          self.rival.team[0].alive = False
          self.rival.num_mons -= 1
          self.rival.switchMon(self.rival.num_mons - 1)
    
    return reward, done, self.score
        