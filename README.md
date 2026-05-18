# Pokemon-Style 2D Adventure Game

A classic Pokemon-style RPG game built with Pygame featuring exploration, trainer battles, and multiple locations.

## Features

### Locations
- **Pallet Town**: Starting town with houses, NPCs, and items
- **Route 1**: Outdoor route with wild terrain, bridges, water, and trainers

### Gameplay Mechanics
- **Exploration**: Move around using arrow keys or WASD
- **Interaction**: Press SPACE to talk to NPCs and pick up items
- **Trainer Battles**: Challenge trainers to Pokemon battles
- **Battle System**: Turn-based combat with moves, items, and run options
- **Multiple Pokemon**: 10 different Pokemon species with unique stats and moves

### Battle System
- Select from 4 battle options: FIGHT, BAG, POKEMON, RUN
- Choose from your Pokemon's move set
- Use potions from your bag during battle
- Try to escape from wild encounters
- HP bars and damage calculations
- Critical hits

### Items
- Poke Balls
- Potions (heal 20 HP)
- Berries

## Controls

| Key | Action |
|-----|--------|
| Arrow Keys / WASD | Move player |
| SPACE | Interact with NPCs/items |
| ESC | Quit game / Back from battle menu |
| Z | Confirm in battle |

## Requirements

- Python 3.8+
- Pygame 2.5+
- Pillow 10.0+

## Installation

```bash
pip install -r requirements.txt
```

## Running the Game

```bash
python main.py
```

## Project Structure

```
/workspace
├── main.py              # Main game code
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── sprites/            # Game sprites
    ├── player/         # Player direction sprites (4)
    ├── npc/            # NPC and trainer sprites (2)
    ├── items/          # Item sprites (3)
    ├── tiles/          # Tile map sprites (14)
    └── pokemon/        # Pokemon front/back sprites (20)
```

## Pokemon Included

All 10 Pokemon have front and back sprites:
1. Bulbasaur (Grass)
2. Charmander (Fire)
3. Squirtle (Water) - Starter
4. Pikachu (Electric)
5. Jigglypuff (Normal/Fairy)
6. Geodude (Rock/Ground)
7. Magikarp (Water)
8. Psyduck (Water)
9. Machop (Fighting)
10. Gastly (Ghost/Poison)

## Tiles Used

14 different tile types for map creation:
- grass, dirt-path, water, tree
- house-floor, house-wall, door
- counter, pc, bookshelf
- flower, rock, sand, bridge

## Game Tips

1. Talk to Professor Oak in Pallet Town for hints
2. Collect items scattered around the map
3. Battle trainers to earn money
4. Use potions wisely during battles
5. Explore Route 1 to challenge more trainers
6. Your Pokemon will be fully healed after blacking out

Enjoy your Pokemon-style adventure!
