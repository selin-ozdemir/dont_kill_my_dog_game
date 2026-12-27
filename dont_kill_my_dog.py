import time
import random
import os
import importlib.util
from pathlib import Path


class GameAccessor:
    """Safe interface for plugins to interact with game state."""

    def __init__(self, dog, game_state):
        self._dog = dog
        self._game = game_state

    # Read-only properties
    @property
    def dog_name(self):
        return self._dog.name

    @property
    def dog_breed(self):
        return self._dog.breed

    @property
    def energy(self):
        return self._dog.energy

    @property
    def fullness(self):
        return self._dog.fullness

    @property
    def hygiene(self):
        return self._dog.hygiene

    @property
    def is_alive(self):
        return self._dog.is_alive

    @property
    def turn(self):
        return self._game['turn']

    @property
    def score(self):
        return self._game['score']

    @property
    def last_action(self):
        return self._game.get('last_action')

    # Mutators (controlled)
    def modify_energy(self, delta):
        self._dog.energy = max(0, min(100, self._dog.energy + delta))

    def modify_fullness(self, delta):
        self._dog.fullness = max(0, min(100, self._dog.fullness + delta))

    def modify_hygiene(self, delta):
        self._dog.hygiene = max(0, min(100, self._dog.hygiene + delta))

    def add_score(self, points):
        self._game['score'] += points

    def print_message(self, msg):
        print(f"[Event] {msg}")


class PluginManager:
    """Loads and runs plugins from the plugins directory."""

    def __init__(self, plugin_dir=None):
        if plugin_dir is None:
            # Default to plugins/ next to this script
            plugin_dir = Path(__file__).parent / "plugins"
        self.plugin_dir = Path(plugin_dir)
        self.plugins = []

    def load_plugins(self):
        """Load all .py files from the plugins directory."""
        if not self.plugin_dir.exists():
            return

        for file in sorted(self.plugin_dir.glob("*.py")):
            if file.name.startswith("_"):
                continue
            try:
                spec = importlib.util.spec_from_file_location(file.stem, file)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)

                plugin_info = {
                    'name': getattr(module, 'PLUGIN_NAME', file.stem),
                    'module': module,
                    'hooks': {}
                }

                # Register available hooks
                for hook in ['on_turn_start', 'on_turn_end', 'on_action', 'run']:
                    if hasattr(module, hook):
                        plugin_info['hooks'][hook] = getattr(module, hook)

                if plugin_info['hooks']:
                    self.plugins.append(plugin_info)
                    print(f"  Loaded plugin: {plugin_info['name']}")
            except Exception as e:
                print(f"  Failed to load {file.name}: {e}")

    def run_hook(self, hook_name, accessor):
        """Run a specific hook on all plugins that have it."""
        for plugin in self.plugins:
            hook = plugin['hooks'].get(hook_name)
            if hook:
                try:
                    hook(accessor)
                except Exception as e:
                    print(f"[Plugin Error] {plugin['name']}: {e}")


class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
        self.energy = 80
        self.fullness = 70
        self.hygiene = 80
        self.is_alive = True

    def play(self):
        self.energy -= 15
        self.fullness -= 5
        print(f"{self.name} had fun playing! 🎾")

    def feed(self):
        self.fullness += 40
        if self.fullness > 100:
            self.fullness = 100
        self.energy += 10
        if self.energy > 100:
            self.energy = 100
        print(f"{self.name} enjoyed the meal! 🍖")
    
    def sleep(self):
        self.energy += 30
        if self.energy > 100:
            self.energy = 100
        print(f"{self.name} took a nice nap! 😴")
    
    def shower(self):
        self.hygiene = 100
        self.energy -= 10
        print(f"{self.name} is clean and fresh! 🚿")
    
    def update_stats(self, decay_multiplier):
        # Stats naturally decay over time
        self.energy -= 1 * decay_multiplier
        self.fullness -= 1 * decay_multiplier
        self.hygiene -= 0.5 * decay_multiplier

        # Check if dog dies
        if self.energy <= 0:
            self.is_alive = False
            print(f"\n💔 {self.name} died from exhaustion!")
        elif self.fullness <= 0:
            self.is_alive = False
            print(f"\n💔 {self.name} died from starvation!")
        elif self.hygiene <= 0:
            self.is_alive = False
            print(f"\n💔 {self.name} died from poor hygiene!")

    def show_stats(self):
        status = "ALIVE" if self.is_alive else "DEAD 💀"
        print(f"\n--- {self.name} ({self.breed}) - {status} ---")
        if self.is_alive:
            print(f"Energy:   {self.energy:.1f}/100 {'⚠️' if self.energy < 30 else ''}")
            print(f"Fullness: {self.fullness:.1f}/100 {'⚠️' if self.fullness < 30 else ''}")
            print(f"Hygiene:  {self.hygiene:.1f}/100 {'⚠️' if self.hygiene < 30 else ''}")


def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')


def play_game():
    breeds = ['Border Collie', 'Bulldog', 'Husky', 'Poodle', 'Chihuahua']
    names = ['Max', 'Bella', 'Charlie', 'Luna', 'Cooper']

    print("=" * 50)
    print("🐕 DON'T KILL MY DOG - DAYCARE GAME 🐕")
    print("=" * 50)
    print("\nWelcome to your dog daycare!")
    print("Keep the dogs alive by managing their needs.\n")

    # Load plugins
    plugin_manager = PluginManager()
    print("Loading plugins...")
    plugin_manager.load_plugins()
    if not plugin_manager.plugins:
        print("  No plugins found.")
    print()

    # Create first dog
    dog = Dog(random.choice(names), random.choice(breeds))
    print(f"Your first customer drops off {dog.name} the {dog.breed}!")

    # Game state (shared with plugins via accessor)
    game_state = {
        'score': 0,
        'turn': 0,
        'last_action': None
    }

    while dog.is_alive:
        time.sleep(1)  # Wait 1 second between turns
        game_state['turn'] += 1

        # Create accessor for this turn
        accessor = GameAccessor(dog, game_state)

        # Plugin hook: on_turn_start (before stat decay)
        plugin_manager.run_hook('on_turn_start', accessor)

        # Update dog stats
        dog.update_stats(decay_multiplier=1.5)

        if not dog.is_alive:
            break

        # Plugin hook: run (general per-turn hook, after decay)
        plugin_manager.run_hook('run', accessor)

        # Show current status
        print("\n" + "=" * 50)
        dog.show_stats()
        print(f"\nScore: {game_state['score']} | Turns: {game_state['turn']}")

        # Show options
        print("\nWhat do you want to do?")
        print("1. Play with dog (-15 energy, -5 fullness)")
        print("2. Feed dog (+40 fullness, +10 energy, both capped at 100)")
        print("3. Let dog sleep (+30 energy)")
        print("4. Give dog a shower (+100 hygiene, -10 energy)")
        print("5. Do nothing (wait)")

        # Keep asking until we get a valid choice; invalid input doesn't cost a turn.
        while True:
            choice = input("\nEnter your choice (1-5): ")

            if choice == "1":
                dog.play()
                game_state['score'] += 5
                game_state['last_action'] = 'play'
                break
            elif choice == "2":
                dog.feed()
                game_state['score'] += 10
                game_state['last_action'] = 'feed'
                break
            elif choice == "3":
                dog.sleep()
                game_state['score'] += 5
                game_state['last_action'] = 'sleep'
                break
            elif choice == "4":
                dog.shower()
                game_state['score'] += 10
                game_state['last_action'] = 'shower'
                break
            elif choice == "5":
                print("You decided to wait...")
                game_state['last_action'] = 'wait'
                break
            else:
                print("Invalid choice! Try again.")

        # Plugin hook: on_action (after player takes action)
        if game_state['last_action']:
            plugin_manager.run_hook('on_action', accessor)

        # Plugin hook: on_turn_end
        plugin_manager.run_hook('on_turn_end', accessor)

    # Game over
    print("\n" + "=" * 50)
    print("💀 GAME OVER 💀")
    print(f"Final Score: {game_state['score']}")
    print(f"You survived {game_state['turn']} turns")
    print("=" * 50)


if __name__ == "__main__":
    play_game()