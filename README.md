# 🚀 Asteroids Game

A classic arcade-style Asteroids game built with Python and Pygame. Navigate through space, destroy asteroids, and survive as long as possible!

## ✨ Features

- **Smooth Controls**: Responsive ship movement and rotation
- **Dynamic Asteroids**: Asteroids split into smaller pieces when shot
- **Collision Detection**: Realistic circular collision system
- **Continuous Spawning**: New asteroids appear to keep the challenge alive
- **Event Logging**: Built-in game state and event tracking

## 🎮 How to Play

### Controls
- **↑ Arrow Key**: Thrust forward
- **← → Arrow Keys**: Rotate ship left/right  
- **Spacebar**: Shoot

### Objective
- Destroy asteroids by shooting them
- Large asteroids split into smaller ones
- Avoid colliding with asteroids
- Survive as long as possible!

## 🛠️ Installation & Setup

### Prerequisites
```bash
uv pip install pygame
```

### Running the Game
```bash
uv run main.py
```

## 📁 Project Structure

```
Asteroids/
├── main.py           # Game entry point and main loop
├── player.py         # Player ship class and controls
├── asteroid.py       # Asteroid objects and behavior
├── asteroidfield.py  # Asteroid spawning system
├── shot.py           # Projectile mechanics
├── circleshape.py    # Base collision detection
├── constants.py      # Game configuration
└── logger.py         # Event and state logging
```

## ⚙️ Game Configuration

Key settings in `constants.py`:
- **Screen Size**: 1280x720
- **Ship Speed**: 200 units/second
- **Asteroid Spawn Rate**: Every 0.8 seconds
- **Shot Cooldown**: 0.3 seconds

## 🎯 Technical Details

- **Engine**: Pygame
- **Collision System**: Circle-based detection
- **Architecture**: Object-oriented with sprite groups
- **Logging**: Comprehensive game state tracking

---

*Built as part of Third Year coursework at MWU*
