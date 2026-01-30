from run_sc2 import run_sc2
from agents.basic_agent import BasicAgent
from _config import MAPS
import sys

sys.path.append(".")  # Needed to find library if running from terminal
from commandcenter import Race

if __name__ == "__main__":
    max_episodes = 5

    for episode in range(max_episodes):
        print(f"Starting episode {episode + 1} of {max_episodes}")
        bot1 = BasicAgent()
        bot1.episode_number = episode + 1
        run_sc2(
            bot1,
            race1=Race.Terran,
            maps=MAPS,
            real_time=False)
        
        print(f"Episode {episode + 1} ended")
