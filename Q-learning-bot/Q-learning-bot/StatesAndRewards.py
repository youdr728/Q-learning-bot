from agents.basic_agent import *
import commandcenter as pycc
import hashlib
import math

class StatesAndRewards:

    def __init__(self, unit) -> None:
        self.unit = unit
    
    def get_state(self) -> str:
        return f"inRange: {self.get_range_state()} || health: {self.get_health_state()}"
        
    def get_in_range(self) -> int:
        if self.unit.has_target:
            unitPos = self.unit.position
            enemyPos = self.unit.target.position
            distance = math.sqrt((unitPos.x - enemyPos.x)**2 + (unitPos.y - enemyPos.y)**2)
            #return distance <= self.unit.unit_type.attack_range
            return distance
        #return False
        return -1.0
    
    def get_range_state(self) -> str:
        distance = self.get_in_range()
        attack_range = self.unit.unit_type.attack_range
        if distance == -1.0:
            return "NT" # no target assigned
        elif distance < 0.6 * attack_range:
            return "close"   # enemy too close
        elif distance <= attack_range:
            return "good"    # enemy in good attack range
        else:
            return "EooR" # enemy out of range
    
    def get_health_state(self) -> str:
        unit_max_health = self.unit.max_hit_points
        unit_health = self.unit.hit_points
        healthPrecent = unit_health/unit_max_health
        if healthPrecent < 0.3:
            return "low"
        elif healthPrecent < 0.7:
            return "medium"
        else:
            return "high"

    def reward(self) -> float:
        reward = 0.0
        if self.get_range_state() == "close":
            reward:float = -20.0
        elif self.get_range_state() == "good":
            reward:float = 5.0
        elif self.get_range_state() == "EooR":
            reward:float = -1000.0
        
        if self.get_health_state == "low":
            reward:float = reward - 10.0
        elif self.get_health_state == "medium":
            reward:float = reward + 2.0
        elif self.get_health_state == "high":
            reward:float = reward + 2.0
        return reward