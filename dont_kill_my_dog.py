import time
import random
import os

class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
        self.energy = 80
        self.hunger = 30
        self.hygiene = 80
        self.is_alive = True
    
    def play(self):
        self.energy -= 15
        self.hunger += 5
        print(f"{self.name} had fun playing! 🎾")
    
    def feed(self):
        self.hunger -= 40
        if self.hunger < 0:
            self.hunger = 0
        self.energy += 10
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
        self.hunger += 1 * decay_multiplier
        self.hygiene -= 0.5 * decay_multiplier
        
        # Check if dog dies
        if self.energy <= 0:
            self.is_alive = False
            print(f"\n💔 {self.name} died from exhaustion!")
        elif self.hunger >= 100:
            self.is_alive = False
            print(f"\n💔 {self.name} died from starvation!")
        elif self.hygiene <= 0:
            self.is_alive = False
            print(f"\n💔 {self.name} died from poor hygiene!")
    
    def show_stats(self):
        status = "ALIVE" if self.is_alive else "DEAD 💀"
        print(f"\n--- {self.name} ({self.breed}) - {status} ---")
        if self.is_alive:
            print(f"Energy:  {self.energy:.1f}/100 {'⚠️' if self.energy < 30 else ''}")
            print(f"Hunger:  {self.hunger:.1f}/100 {'⚠️' if self.hunger > 70 else ''}")
            print(f"Hygiene: {self.hygiene:.1f}/100 {'⚠️' if self.hygiene < 30 else ''}")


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
    
    # Create first dog
    dog = Dog(random.choice(names), random.choice(breeds))
    print(f"Your first customer drops off {dog.name} the {dog.breed}!")
    
    score = 0
    turns = 0
    
    while dog.is_alive:
        time.sleep(1)  # Wait 1 second between turns
        turns += 1
        
        # Update dog stats
        dog.update_stats(decay_multiplier=1.5)
        
        if not dog.is_alive:
            break
        
        # Show current status
        print("\n" + "=" * 50)
        dog.show_stats()
        print(f"\nScore: {score} | Turns: {turns}")
        
        # Show options
        print("\nWhat do you want to do?")
        print("1. Play with dog (-15 energy, +5 hunger)")
        print("2. Feed dog (-40 hunger, +10 energy)")
        print("3. Let dog sleep (+30 energy)")
        print("4. Give dog a shower (+100 hygiene, -10 energy)")
        print("5. Do nothing (wait)")
        
        choice = input("\nEnter your choice (1-5): ")
        
        if choice == "1":
            dog.play()
            score += 5
        elif choice == "2":
            dog.feed()
            score += 10
        elif choice == "3":
            dog.sleep()
            score += 5
        elif choice == "4":
            dog.shower()
            score += 10
        elif choice == "5":
            print("You decided to wait...")
        else:
            print("Invalid choice! Try again.")
            continue
    
    # Game over
    print("\n" + "=" * 50)
    print("💀 GAME OVER 💀")
    print(f"Final Score: {score}")
    print(f"You survived {turns} turns")
    print("=" * 50)


if __name__ == "__main__":
    play_game()