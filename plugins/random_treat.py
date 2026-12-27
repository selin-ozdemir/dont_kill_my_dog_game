"""
Random Treat Plugin
Occasionally the dog finds a treat, boosting fullness and giving bonus points.
"""
import random

PLUGIN_NAME = "Random Treat"


def run(accessor):
    """10% chance each turn to find a treat."""
    if random.random() < 0.10:
        accessor.modify_fullness(15)
        accessor.add_score(5)
        accessor.print_message(f"🍬 {accessor.dog_name} found a treat! Fullness +15, +5 score")
