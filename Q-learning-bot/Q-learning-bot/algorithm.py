import json
import os
from StatesAndRewards import *
import math
import random
from commandcenter import Point2D
import timeit
import modules.py_unit as pyunit

class QLearning:
    TABLEFILE:str = "q-table.json" 

    def __init__(self, unit, learning_rate:float=0.1, discount_factor:float=0.9, epsilon:float=1.0):

        self.unit = unit
       # self.enemyUnits = enemy
        self.learning_rate = learning_rate
        self.discount_factor = discount_factor # small values makes it greedier
        self.epsilon = epsilon
        self.states_and_rewards = StatesAndRewards(unit)
        self.explore = True

        self.q_table:dict[str, float] = {} #self.load_table("q_table-values.json")
        self.n_table:dict[str, float] = {}
        #self.load_table("n_table-values.json")

        self.actionCounter:int = 0
        self.printCounter:int = 0
        self.previous_action = "attack"
        self.previous_state:str = ""
        self.REPEAT_ACTION_MAX:int = 30

        self.actionsList = ["attack", "move"]
        self.NUM_ACTIONS = len(self.actionsList)
        self.enemy_list = []
        self.enemy_dict = {"combat": [], "other": []}

        #self.prev_health_state = self.states_and_rewards.get_health_state()
        #self.prev_in_range_state = self.states_and_rewards.get_in_range()

        self.load_data(self.TABLEFILE)

    def update_enemies(self, enemy_list:set[pyunit.PyUnit]):
            self.enemy_id = []
            self.enemy_dict['combat'] = []
            self.enemy_dict['other'] = []
            for py_unit in enemy_list:
                if py_unit.unit.unit_type.is_combat_unit:
                    self.enemy_dict['combat'].append(py_unit.unit)
                    self.enemy_id.append(py_unit.unit.id)
                else:
                    self.enemy_dict['other'].append(py_unit.unit)

    # depending on the number of times a state-action pair has been tested
    # higher alpha for less tested pairs to learn faster
    # lower alpha for more tested pairs to stabilize learning
    def alpha(self, num_tested) -> float:
        alpha:float = self.learning_rate/(self.learning_rate + num_tested)
        return alpha
    
    def StateAction(self, state, action) -> str:
        return state + "/" + action
    
    def getMaxActionQValue(self, state:str):
        max_q_value = -math.inf
        q_value = None
	
        for action in self.actionsList:
           # if state+action in self.q_table:
            if self.StateAction(state, action) in self.q_table.keys():
                q_value = self.q_table[self.StateAction(state, action)]
            else:
                q_value = 0.0
            if not q_value == None and q_value > max_q_value:
                max_q_value = q_value

        if max_q_value == -math.inf:
            max_q_value = 0
               
        return max_q_value
    

    def selectAction(self, state:str):
        action:int = 0
        # Explore
        if self.explore and random.random() < self.epsilon:
            action = random.choice(self.actionsList)
            return action

        max_q_value = -math.inf
        for i in self.actionsList:
            # state-action pair for all actions
            #action_name = self.actionsList[i]
            test_pair:str = self.StateAction(state, i)
            q_value = 0.0
            if test_pair in self.q_table.keys():
                q_value = self.q_table[test_pair]
            
            if (q_value > max_q_value):
                max_q_value = q_value
                action = i
 
        return action
    
    def performAction(self, action_name:str):
        '''
        if isinstance(action_NUM, str) and action_NUM.isdigit():
            action_NUM = int(action_NUM)
        elif not isinstance(action_NUM, int):
            print(f"Error: action_NUM must be integer, got {type(action_NUM)}")
            return
        
        if action_NUM < 0 or action_NUM >= len(self.actionsList):
            print(f"Error: action_NUM {action_NUM} out of range [0, {len(self.actionsList)-1}]")
            return
        
        action = self.actionsList[action_NUM]
        '''
        if action_name == "attack":
            #self.attack_enemy(self.unit)
            self.unit.attack_unit(self.choose_combat_enemies())

        elif action_name == "move":
            self.move()

        else:
            print("no action performed")

    def choose_combat_enemies(self):
        if (not self.unit.target.unit_type.is_combat_unit) and self.enemy_dict['combat']:
            return self.enemy_dict['combat'][0]
        return self.unit.target
        
    def attack_enemy(self, unit):
        #change target
        '''
        unitPos = unit.position
        target_position = unit.target.position
        distance = math.sqrt((unitPos.x - target_position.x)**2 + (unitPos.y - target_position.y)**2)
        closest = distance
        closest_enemy:Unit = unit.target
        for enemy in self.enemyUnits:
            print("LOOPING ENEMIES")
            enemyPos = enemy.position
            distance = math.sqrt((unitPos.x - enemyPos.x)**2 + (unitPos.y - enemyPos.y)**2)
            if distance < closest:
                print("FOUND BETTER ENEMY")
                closest = distance
                closest_enemy = enemy
                '''
        unit.attack_unit(unit.target)

    def move(self):

        unitPos = self.unit.position
        unit_facing = self.unit.facing
        move_distance = self.unit.unit_type.attack_range/4
        new_x = unitPos.x - move_distance/math.cos(unit_facing)
        new_y = unitPos.y - move_distance/math.sin(unit_facing)
        self.unit.move(Point2D(new_x, new_y))

        '''
        enemyPos = self.unit.target.position
        dx = unitPos.x - enemyPos.x
        dy = unitPos.y - enemyPos.y
        distance = math.sqrt((unitPos.x - enemyPos.x)**2 + (unitPos.y - enemyPos.y)**2)

        if distance == 0:
            return (unitPos.x, unitPos.y)

        dx /= distance
        dy /= distance

        move_distance = unit.target.unit_type.attack_range + 3
        x_new = unitPos.x + dx * move_distance
        y_new = unitPos.y + dy * move_distance
        
        
        '''
	
    def learn(self, episode_number:int):

        start = timeit.timeit()
        #self.q_table:dict[str, float] = self.load_table("q_table-values.json")
        #self.n_table:dict[str, float] = self.load_table("n_table-values.json")

        new_state = self.states_and_rewards.get_state()
        
        self.actionCounter += 1
        if new_state == self.previous_state and self.actionCounter < self.REPEAT_ACTION_MAX:
            return
        
        previous_reward:float = self.states_and_rewards.reward()#self.prev_health_state, self.prev_in_range_state
        self.actionCounter = 0
        
        if self.previous_state:
            prev_stateaction = self.StateAction(self.previous_state, self.previous_action)
            #self.previous_state + "/" + str(self.previous_action)

            if not prev_stateaction in self.n_table.keys():
                self.n_table[prev_stateaction] = 0
            
            self.n_table[prev_stateaction] = self.n_table[prev_stateaction] + 1

            if not prev_stateaction in self.q_table.keys():
                self.q_table[prev_stateaction] = 0.0

            old_q = self.q_table[prev_stateaction] #for logging purposes

            newValue:float = self.q_table[prev_stateaction] + self.alpha(self.n_table[prev_stateaction]) * (previous_reward + self.discount_factor * self.getMaxActionQValue(new_state) - self.q_table[prev_stateaction])

            new_q = newValue #for logging purposes

            self.q_table[prev_stateaction] = newValue
            
            self.previous_action = self.selectAction(new_state)

            self.performAction(self.previous_action)
        
            self.save_data(self.TABLEFILE, prev_stateaction, newValue)

            q_change = abs(new_q - old_q)
            
            if episode_number % 5 == 0:
                log_q_change = f"Episode: {episode_number}: Explore: {self.explore} || Epsilon: {self.epsilon:.4f} || Q-change: {q_change:.4f}\n"

                with open("log-q-change-benchmark.txt", "a") as f:
                    f.write(log_q_change)


           # self.save_table("q_table-values.json", self.q_table)
           # self.save_table("n_table-values.json", self.n_table)
           # self.prev_health_state = self.states_and_rewards.get_health_state()
           # self.prev_in_range_state = self.states_and_rewards.get_in_range()
           # self.previous_action = self.actionsList[action]
    
        self.previous_state = new_state

        end = timeit.timeit()
        #print(f"Time taken for learn(): {end - start} seconds")

    def save_data(self, filename, state_action, value):
    # Update the q_table in memory
        if state_action and value is not None:
            self.q_table[state_action] = value
    
    # Save the entire q_table to file
        try:
            with open(filename, 'w') as file:
                # Convert to JSON format
                json.dump(self.q_table, file, indent=2)
           # print(f"Saved {len(self.q_table)} entries to {filename}")
        except Exception as e:
            print(f"Error saving to {filename}: {e}")

    def load_data(self, filename):
        try:
            with open(filename, 'r') as file:
                loaded_data = json.load(file)
                self.q_table.update(loaded_data)
            print(f"Loaded {len(loaded_data)} entries from {filename}")
            print("Q-table contents:", self.q_table)
        except FileNotFoundError:
            print(f"File {filename} not found, starting with empty q_table")
            self.q_table = {}
        except json.JSONDecodeError:
            print(f"File {filename} is corrupted or empty, starting with empty q_table")
            self.q_table = {}
        except Exception as e:
            print(f"Error loading {filename}: {e}")
            self.q_table = {}