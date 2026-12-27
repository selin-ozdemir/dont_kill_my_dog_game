# Don't Kill My Dog Game 🐕

A turn-based terminal game where you run a one-dog daycare. Keep your dog's energy, fullness, and hygiene from hitting zero — let any of them run out and the dog dies.

## 🎯 Overview

Each turn, a dog's stats quietly decay. You pick one action — play, feed, sleep, shower, or wait — and then the turn ends, plugins fire, and the stats tick down again. Survive as many turns as possible and rack up points before something finally does the dog in.

## ✨ Features

- **Three vital stats**: Energy, Fullness, and Hygiene, each tracked 0-100
- **Turn-based loop**: one action per turn, with automatic stat decay between turns
- **Low-stat warnings**: a ⚠️ appears next to any stat below 30
- **Forgiving input**: typing an invalid menu choice just reprompts you — it doesn't cost a turn
- **Plugin system**: drop a `.py` file in `plugins/` to hook into the game loop and add new effects
- **Built-in plugins**: Random Treat (a surprise fullness boost) and Weather Effects (weather that helps or hurts your dog)
- **Scoring**: every action except waiting earns points, on top of whatever plugins award

## 🐶 The Dog

Each game randomly assigns your dog a name (Max, Bella, Charlie, Luna, or Cooper) and a breed (Border Collie, Bulldog, Husky, Poodle, or Chihuahua). The breed and name are just flavor — every dog starts with the same stats and plays by the same rules:

| Stat | Starting Value | Meaning |
|------|----------------|---------|
| Energy | 80/100 | Hits 0 → dies of exhaustion |
| Fullness | 70/100 | Hits 0 → dies of starvation |
| Hygiene | 80/100 | Hits 0 → dies of poor hygiene |

## 🛠️ Technologies Used

- **Python 3.x**: Core game logic, no external dependencies
- **Object-Oriented Programming**: `Dog`, `GameAccessor`, and `PluginManager` classes
- **Plugin architecture**: plugins are loaded dynamically from the `plugins/` folder at startup
- **Terminal UI**: simple text-based menu and status display

## 🚀 Installation & Setup

### Prerequisites
- Python 3.7 or higher

### Steps

1. Clone the repository:
```bash
git clone https://github.com/selin-ozdemir/dont_kill_my_dog_game.git
cd dont_kill_my_dog_game
```

2. Run the game:
```bash
python dont_kill_my_dog.py
```

## 🎮 How to Play

Each turn, the game shows your dog's current stats and a menu:

```
1. Play with dog (-15 energy, -5 fullness)
2. Feed dog (+40 fullness, +10 energy, both capped at 100)
3. Let dog sleep (+30 energy)
4. Give dog a shower (+100 hygiene, -10 energy)
5. Do nothing (wait)
```

Enter a number from 1-5 to choose an action. Entering anything else just prints "Invalid choice! Try again." and asks again — it does not advance the turn or decay your stats.

## 💡 Game Mechanics

### Turn Order
Each turn:
1. Plugins get a chance to run at `on_turn_start` (e.g. weather effects)
2. Stats decay automatically
3. Plugins get a chance to run their general `run` hook (e.g. random treats)
4. Current stats and the menu are shown
5. You pick an action; plugins run their `on_action` hook afterward
6. Plugins run their `on_turn_end` hook, and the next turn begins

### Decay Rates (per turn, with a 1.5x decay multiplier)
- Energy: -1.5
- Fullness: -1.5
- Hygiene: -0.75

### Low-Stat Warning
A ⚠️ appears next to Energy, Fullness, or Hygiene whenever it drops below 30.

### Death Conditions
- **Exhaustion**: Energy reaches 0
- **Starvation**: Fullness reaches 0
- **Poor hygiene**: Hygiene reaches 0

### Scoring
- Play: +5 points
- Feed: +10 points
- Sleep: +5 points
- Shower: +10 points
- Wait: +0 points
- Plugins can award bonus points on top of this (e.g. Random Treat awards +5)

## 🔌 Plugin System

Plugins are plain `.py` files dropped into `plugins/`. Any file that defines one or more of the following functions gets loaded automatically at startup and called at the matching point in the turn:

- `on_turn_start(accessor)` — before stat decay
- `run(accessor)` — after stat decay, before the menu is shown
- `on_action(accessor)` — after the player's chosen action resolves
- `on_turn_end(accessor)` — at the very end of the turn

Plugins interact with the game only through the `accessor` object, which exposes read-only properties (`dog_name`, `dog_breed`, `energy`, `fullness`, `hygiene`, `is_alive`, `turn`, `score`, `last_action`) and a small set of safe mutators (`modify_energy`, `modify_fullness`, `modify_hygiene`, `add_score`, `print_message`).

### Built-in Plugins
- **Random Treat** (`plugins/random_treat.py`): 10% chance each turn the dog finds a treat, giving +15 fullness and +5 score
- **Weather Effects** (`plugins/weather_effects.py`): weather changes every 5 turns between sunny, rainy, hot, and cold, each nudging energy, fullness, or hygiene up or down

## 🎓 Educational Value

This project demonstrates:
- **Object-Oriented Design**: `Dog`, `GameAccessor`, and `PluginManager` with clear responsibilities
- **Plugin Architecture**: dynamic module loading via `importlib`, with a controlled accessor interface
- **Game Loop Architecture**: turn-based game mechanics with ordered lifecycle hooks
- **State Management**: stat decay, capping, and death conditions
- **User Input Handling**: input validation that doesn't penalize the player for mistakes

## 🔮 Future Enhancements

- [ ] Support multiple dogs at once
- [ ] Add GUI with pygame or tkinter
- [ ] Breed-specific stat behavior (currently breed is cosmetic only)
- [ ] Add special events (vet visits, adoption days)
- [ ] Save/load game functionality
- [ ] Achievements and leaderboards
- [ ] Sound effects and animations

## 🧪 Code Structure

```python
class Dog:
    - name: str
    - breed: str
    - energy: float
    - fullness: float
    - hygiene: float
    - is_alive: bool

    - play()
    - feed()
    - sleep()
    - shower()
    - update_stats(decay_multiplier)
    - show_stats()

class GameAccessor:
    # Safe read/write interface plugins use to interact with the Dog and game state

class PluginManager:
    - load_plugins()
    - run_hook(hook_name, accessor)
```

## 🎨 Customization

Easy to modify:
- Adjust starting stats, decay rates, or action effects directly in `dont_kill_my_dog.py`
- Add a new `.py` file to `plugins/` with any of the four hook functions to add new behavior
- Change the decay multiplier passed to `update_stats()` to adjust overall difficulty

## 🤝 Contributing

Contributions welcome! Ideas:
- New plugins
- Multiple dogs / difficulty modes
- UI improvements
- Balance adjustments

## 👩‍💻 Author

**Selin Ozdemir**
- GitHub: [@selin-ozdemir](https://github.com/selin-ozdemir)
- Email: somqh@umsystem.edu

## 🙏 Acknowledgments

Inspired by management simulation games like Overcooked and Papers, Please.

## 📄 License

This project is open source and available under the MIT License.

---

*Warning: No actual dogs were harmed in the making of this game... but many virtual ones were. RIP. 🐕*
