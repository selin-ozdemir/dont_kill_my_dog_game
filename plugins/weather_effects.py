"""
Weather Effects Plugin
Simulates weather changes that affect the dog's stats.
Weather changes every 5 turns and affects stats accordingly.
"""
import random

PLUGIN_NAME = "Weather Effects"

# Module-level state
_current_weather = None
_weather_set_on_turn = 0


def _get_weather(turn):
    """Change weather every 5 turns."""
    global _current_weather, _weather_set_on_turn

    if _current_weather is None or (turn - _weather_set_on_turn) >= 5:
        _current_weather = random.choice(['sunny', 'rainy', 'hot', 'cold'])
        _weather_set_on_turn = turn
        return _current_weather, True  # weather changed
    return _current_weather, False


def on_turn_start(accessor):
    """Apply weather effects at the start of each turn."""
    weather, changed = _get_weather(accessor.turn)

    if changed:
        weather_icons = {
            'sunny': '☀️',
            'rainy': '🌧️',
            'hot': '🔥',
            'cold': '❄️'
        }
        accessor.print_message(f"{weather_icons[weather]} Weather changed to {weather}!")

    # Apply weather effects
    if weather == 'hot':
        # Hot weather burns through fullness (thirst/hunger) faster, loses energy
        accessor.modify_fullness(-2)
        accessor.modify_energy(-2)
    elif weather == 'cold':
        # Cold weather uses more energy to stay warm
        accessor.modify_energy(-3)
    elif weather == 'rainy':
        # Rain makes dog dirty
        accessor.modify_hygiene(-5)
    elif weather == 'sunny':
        # Nice weather gives a small energy boost
        accessor.modify_energy(1)
