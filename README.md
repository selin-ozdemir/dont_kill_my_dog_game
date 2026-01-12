# Don't Kill My Dog Game 🐕

A challenging dog daycare management simulation game where you must balance the needs of multiple dogs with different breeds, personalities, and requirements. Poor care leads to fatal consequences - can you keep all the dogs alive and happy?

## 🎯 Overview

You run a dog daycare with limited resources and time. Each dog has unique needs based on their breed, and you must manage feeding, exercise, attention, and rest for all dogs simultaneously. The game tests your multitasking abilities and resource management skills in a high-stakes environment.

## ✨ Features

- **Multiple Dog Breeds**: Each breed has different requirements (exercise, food, attention)
- **Real-Time Management**: Simultaneous needs tracking for all dogs
- **Consequence System**: Neglect leads to unhappy dogs... or worse
- **Resource Management**: Balance limited time and resources
- **Breed-Specific Behavior**: Different breeds have different temperaments and needs
- **Challenge Modes**: Difficulty increases with more dogs and tighter time constraints

## 🐶 Dog Breeds & Their Needs

| Breed | Energy Level | Food Need | Attention Need | Special Trait |
|-------|--------------|-----------|----------------|---------------|
| Border Collie | Very High | Medium | High | Needs constant mental stimulation |
| Bulldog | Low | High | Medium | Overheats easily, needs rest |
| Golden Retriever | High | High | Very High | Social butterfly, hates being alone |
| Chihuahua | Medium | Low | Very High | Anxious, needs constant reassurance |
| Husky | Very High | High | Medium | Escape artist, needs secure area |

## 🛠️ Technologies Used

- **Python 3.x**: Core game logic
- **Object-Oriented Programming**: Dog and Daycare classes
- **Game Loop Architecture**: Real-time state management
- **Terminal UI**: Text-based interface (can be adapted for GUI)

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
python game.py
```

## 🎮 How to Play

1. **Start**: Choose difficulty (number of dogs)
2. **Manage**: Monitor each dog's status bars:
   - 🍖 Hunger
   - 💪 Energy
   - ❤️ Happiness
   - 😴 Tiredness
3. **Action**: Choose actions each turn:
   - Feed a dog
   - Play with a dog
   - Let a dog rest
   - Exercise a dog
4. **Survive**: Keep all dogs alive and happy until closing time!

### Commands
```
feed [dog_name]     - Give food to a dog
play [dog_name]     - Play with a dog (increases happiness)
exercise [dog_name] - Take dog for walk (decreases energy)
rest [dog_name]     - Let dog nap (restores energy)
status              - Check all dogs' current status
help                - Show available commands
```

## 💡 Game Mechanics

### Need Decay Rates
- Hunger increases every turn
- Energy decreases with activity
- Happiness drops when ignored
- Tiredness builds up over time

### Critical States
- **Starving**: Hunger > 80% - Dog becomes aggressive
- **Exhausted**: Energy < 20% - Dog can't play
- **Depressed**: Happiness < 30% - Dog refuses food
- **Dead**: Any stat reaches critical threshold too long

### Scoring
Points earned based on:
- Dogs kept alive
- Average happiness level
- Efficiency (actions per turn)
- Bonus for all dogs surviving

## 🎓 Educational Value

This project demonstrates:
- **Object-Oriented Design**: Dog and Daycare classes with inheritance
- **State Management**: Tracking multiple entities with changing states
- **Game Loop Architecture**: Turn-based game mechanics
- **Algorithm Design**: Priority queue for managing multiple tasks
- **User Input Handling**: Command parsing and validation

## 🔮 Future Enhancements

- [ ] Add GUI with pygame or tkinter
- [ ] Include dog personalities (friendly, shy, aggressive)
- [ ] Add special events (vet visits, adoption days)
- [ ] Multiplayer mode (compete with friends)
- [ ] Unlock system for new breeds
- [ ] Save/load game functionality
- [ ] Achievements and leaderboards
- [ ] Sound effects and animations

## 🧪 Code Structure

```python
class Dog:
    - breed: str
    - hunger: int
    - energy: int
    - happiness: int
    - is_alive: bool
    
    - update_needs()
    - feed()
    - play()
    - exercise()
    - rest()

class Daycare:
    - dogs: List[Dog]
    - time: int
    - score: int
    
    - add_dog()
    - process_turn()
    - check_game_over()
```

## 🎨 Customization

Easy to modify:
- Adjust breed characteristics in `breeds.py`
- Change difficulty by modifying decay rates
- Add new dog breeds with unique traits
- Create custom scenarios and challenges

## 🤝 Contributing

Contributions welcome! Ideas:
- New dog breeds
- Additional game modes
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
