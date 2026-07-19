from __future__ import annotations
import numpy as np
import random

"""
0 - Normal
1 - Fire
2 - Water
3 - Grass
4 - Rock
5 - Ground
6 - Flying
7 - Bug
8 - Electric
9 - Steel
10 - Dark
11 - Psychic
12 - Ghost
13 - Fighting
14 - Poison
15 - Ice
16 - Fairy
17 - Dragon
"""

type_chart = np.array(
    [
        [
            1.0,
            1.0,
            1.0,
            1.0,
            0.5,
            1.0,
            1.0,
            1.0,
            1.0,
            0.5,
            1.0,
            1.0,
            0.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
        ],  # 0: Normal
        [
            1.0,
            0.5,
            0.5,
            2.0,
            0.5,
            1.0,
            1.0,
            2.0,
            1.0,
            2.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            2.0,
            1.0,
            0.5,
        ],  # 1: Fire
        [
            1.0,
            2.0,
            0.5,
            0.5,
            2.0,
            2.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            0.5,
        ],  # 2: Water
        [
            1.0,
            0.5,
            2.0,
            0.5,
            2.0,
            2.0,
            0.5,
            0.5,
            1.0,
            0.5,
            1.0,
            1.0,
            1.0,
            1.0,
            0.5,
            1.0,
            1.0,
            0.5,
        ],  # 3: Grass
        [
            1.0,
            2.0,
            1.0,
            1.0,
            1.0,
            0.5,
            2.0,
            2.0,
            1.0,
            0.5,
            1.0,
            1.0,
            1.0,
            0.5,
            1.0,
            2.0,
            1.0,
            1.0,
        ],  # 4: Rock
        [
            1.0,
            2.0,
            1.0,
            0.5,
            2.0,
            1.0,
            0.0,
            0.5,
            2.0,
            2.0,
            1.0,
            1.0,
            1.0,
            1.0,
            2.0,
            1.0,
            1.0,
            1.0,
        ],  # 5: Ground
        [
            1.0,
            1.0,
            1.0,
            2.0,
            0.5,
            1.0,
            1.0,
            2.0,
            0.5,
            0.5,
            1.0,
            1.0,
            1.0,
            2.0,
            1.0,
            1.0,
            1.0,
            1.0,
        ],  # 6: Flying
        [
            1.0,
            0.5,
            1.0,
            2.0,
            1.0,
            1.0,
            0.5,
            1.0,
            1.0,
            0.5,
            2.0,
            2.0,
            0.5,
            0.5,
            0.5,
            1.0,
            0.5,
            1.0,
        ],  # 7: Bug
        [
            1.0,
            1.0,
            2.0,
            0.5,
            1.0,
            0.0,
            2.0,
            1.0,
            0.5,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            0.5,
        ],  # 8: Electric
        [
            1.0,
            0.5,
            0.5,
            1.0,
            2.0,
            1.0,
            1.0,
            1.0,
            0.5,
            0.5,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            2.0,
            2.0,
            1.0,
        ],  # 9: Steel
        [
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            0.5,
            2.0,
            2.0,
            0.5,
            1.0,
            1.0,
            0.5,
            1.0,
        ],  # 10: Dark
        [
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            0.5,
            0.0,
            0.5,
            1.0,
            2.0,
            2.0,
            1.0,
            1.0,
            1.0,
        ],  # 11: Psychic
        [
            0.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            0.5,
            2.0,
            2.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
        ],  # 12: Ghost
        [
            2.0,
            1.0,
            1.0,
            1.0,
            2.0,
            1.0,
            0.5,
            0.5,
            1.0,
            2.0,
            2.0,
            0.5,
            0.0,
            1.0,
            0.5,
            2.0,
            0.5,
            1.0,
        ],  # 13: Fighting
        [
            1.0,
            1.0,
            1.0,
            2.0,
            0.5,
            0.5,
            1.0,
            1.0,
            1.0,
            0.0,
            1.0,
            1.0,
            0.5,
            1.0,
            0.5,
            1.0,
            2.0,
            1.0,
        ],  # 14: Poison
        [
            1.0,
            0.5,
            0.5,
            2.0,
            1.0,
            2.0,
            2.0,
            1.0,
            1.0,
            0.5,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            0.5,
            1.0,
            2.0,
        ],  # 15: Ice
        [
            1.0,
            0.5,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            0.5,
            2.0,
            1.0,
            1.0,
            2.0,
            0.5,
            1.0,
            1.0,
            2.0,
        ],  # 16: Fairy
        [
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            0.5,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            1.0,
            0.0,
            2.0,
        ],  # 17: Dragon
    ]
)

class Move:
  def __init__(
    self,
    power: int = 0,
    type: int = 0,
    kind: int = 0, # whether it's physical (1), special (2) or status (0)
    pp: int = 0, # power points
    accuracy: int = 100    
  ):
    self.power = power
    self.type = type
    self.kind = kind
    self.pp = pp  
    self.accuracy = accuracy
  
  def use(self):
    if self.pp > 0:
      self.pp -= 1
      return True
    
    return False

class Stats:
  def __init__(
    self,
    hp: int = 0,
    attack: int = 0,
    defense: int = 0,
    sp_attack: int = 0,
    sp_defense: int = 0,
    speed: int = 0
  ):
    self.hp = hp
    self.attack = attack
    self.defense = defense
    self.sp_attack = sp_attack
    self.sp_defense = sp_defense
    self.speed = speed
    
  def modify(self):
    pass
  
class Status:
  def __init__(self):
    self.burn = False
    self.frozen = False
    self.sleep = False
    self.poison = False
    self.confused = False
    self.paralysis = False
    
  def statusCheck(self, statusTurns = 0):
    if self.burn:
      return 0

    if self.frozen:
      if statusTurns == 0:
        return -1
      
      return 1

    if self.sleep:
      if statusTurns == 0:
        return -2
      return 2
    
    if self.poison:
      return 3
    
    if self.confused:
      rng = random.randint(1,4)
      if rng == 1:
        return 4
      return -4
    
    if self.paralysis:
      rng = random.randint(1,3)
      if rng == 1:
        return 4
      return -4
      

class Pokemon:
  def __init__(
    self, 
    type1: str, 
    type2: str | None = None,
    moves: list[Move] | None = None, 
    stats: Stats | None = None, 
    id: int = -1
  ):
    self.type1 = type1
    self.type2 = type2
    
    self.alive = True
    
    if moves is not None:
      self.moves = moves
    else:
      self.moves = []
      
    if stats is not None:
      self.stats = stats
    else:
      self.stats = Stats()
    
    self.hp = stats.hp
      
    self.id = id
    
  def WeakTo(self, opp: Pokemon):
    if self.type2 is not None:
      type_eff1 = np.prod(type_chart[opp.type1, [self.type1, self.type2]])
    else:
      type_eff1 = np.prod(type_chart[opp.type1, [self.type1]])
      
    if opp.type2 is not None:
      if self.type2 is not None:
        type_eff2 = np.prod(type_chart[opp.type2, [self.type1, self.type2]])
      else:
        type_eff2 = np.prod(type_chart[opp.type2, [self.type1]])
    else:
      type_eff2 = 1
    
    if type_eff1 == 1 and type_eff2 == 1:
      return 1.9
    return type_eff1 + type_eff2
      
      

class Rival:
  def __init__(
    self,
    team: list[Pokemon],
    heals: int = 0
  ):
    self.team = team[:6]
    self.num_mons = len(team)
    self.turnCost = 1
    self.heals = heals
    self.healEffect = 100
    self.healThreshold = 0.2
    
  def damage(self, move: Move, mon: Pokemon, opp: Pokemon):
    stabMod = 1
    if opp.type2 is not None:
      oppTypes = [opp.type1, opp.type2]
    else:
      oppTypes = [opp.type1]
    type_eff = np.prod(type_chart[move.type, oppTypes])
    
    if move.type == mon.type1 or (mon.type2 is not None and move.type == mon.type2):
      stabMod = 1.5
      
    att = mon.stats.attack
    df = opp.stats.defense
    if move.kind == 2:
      att = mon.stats.sp_attack
      df = opp.stats.sp_defense
      
    dmg = (((22 * att * move.power / df) / 50) + 2) * stabMod * type_eff
    
    return dmg
    
  def attack(self, opp: Pokemon, mon_id: int = 0):
    mon = self.team[mon_id]
    idx = 0
    maxDmg = 0
    for move_idx in range(4):
      move = mon.moves[move_idx]
      if move.pp == 0:
        continue
      dmg = self.damage(move=move, mon=mon, opp=opp)
      
      if dmg > maxDmg:
        idx = move_idx
        maxDmg = dmg
        
    # if mon.moves[idx].use():
    #   return maxDmg
    # else:
    #   return 0
    return maxDmg
    
  def getPoints(self, opp: Pokemon, mon_id:int = 0):
    points = 0
    points += self.attack(opp, mon_id) / 50
    
    mon = self.team[mon_id]
    
    if mon_id != 0:
      points -= self.turnCost
      
    if mon.WeakTo(opp) > 2:
      points -= mon.WeakTo(opp)
    
    points += mon.stats.hp // 100
    
    return points
  
  def switchMon(self, mon_id):
    if not self.team[mon_id].alive:
      return
    self.team[0], self.team[mon_id] = self.team[mon_id], self.team[0]
  
  def heal(self):
    if self.heals <= 0:
      return
    
    self.team[0].hp += self.healEffect
    
    if self.team[0].hp > self.team[0].stats.hp:
      self.team[0].hp = self.team[0].stats.hp
    
    self.heals -= 1
    
  def action(self, opp: Pokemon):
    currentMonPoints = self.getPoints(opp)
    points = []
    switch_id = 0
    max_pt = currentMonPoints
    for mon_id in range(1, self.num_mons):
      pt = self.getPoints(opp, mon_id)
      points.append(pt)
      if pt > max_pt:
        switch_id = mon_id
        max_pt = pt
    
    if switch_id != 0:
      self.switchMon(switch_id)
      return -1

    if self.heals > 0 and self.team[0].hp <= self.healThreshold * self.team[0].stats.hp:
      self.heal()
      return -1
    else:
      return self.attack(opp)
    
class Player:
  def __init__(
    self,
    team: list[Pokemon],
    heals: int = 0,
    rival: Rival = Rival([])
  ):
    self.team = team[:6]
    self.num_mons = len(team)
    self.turnCost = 1
    self.heals = heals
    self.healEffect = 100
    self.rival = rival
    
  def damage(self, move: Move, mon: Pokemon, opp: Pokemon):
    stabMod = 1
    if opp.type2 is not None:
      oppTypes = [opp.type1, opp.type2]
    else:
      oppTypes = [opp.type1]
      
    type_eff = np.prod(type_chart[move.type, oppTypes])
    
    if move.type == mon.type1 or (mon.type2 is not None and move.type == mon.type2):
      stabMod = 1.5
      
    att = mon.stats.attack
    df = opp.stats.defense
    if move.kind == 2:
      att = mon.stats.sp_attack
      df = opp.stats.sp_defense
      
    dmg = (((22 * att * move.power / df) / 50) + 2) * stabMod * type_eff
    
    return dmg
    
  def attack(self, move: int):
    return self.damage(self.team[0].moves[move], self.team[0], self.rival.team[0])
  
  def heal(self):
    if self.heals <= 0:
      return
    
    self.team[0].hp += self.healEffect
    
    if self.team[0].hp > self.team[0].stats.hp:
      self.team[0].hp = self.team[0].stats.hp
    
    self.heals -= 1
  
  def switchMon(self, mon_id):
    if not self.team[mon_id].alive:
      return
    self.team[0], self.team[mon_id] = self.team[mon_id], self.team[0]
    
  def get_state(self):
    return self.team[0], self.heals, self.rival
  
  def actionStatus(self, act):
    if act[0] == 1:
      return 0
      
    for i in range(1,5):
      if act[i] == 1:
        return 1
      
    for i in range(5, 10):
      if act[i] == 1:
        return 2
    
  def action(self, act):
    if act[0] == 1:
      self.heal()
      return 0
      
    for i in range(1,5):
      if act[i] == 1:
        return self.attack(i - 1)
      
    for i in range(5, 10):
      if act[i] == 1:
        self.switchMon(i - 4)
        return 2