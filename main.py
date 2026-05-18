#!/usr/bin/env python3
"""
Pokemon-style 2D Game
Features: Multiple locations (town, route), Pokemon battles with trainers
"""

import pygame
import sys
import random
from enum import Enum
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Tuple

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
TILE_SIZE = 32
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)
DARK_BLUE = (20, 30, 80)
LIGHT_BLUE = (100, 150, 200)


class Direction(Enum):
    UP = 0
    DOWN = 1
    LEFT = 2
    RIGHT = 3


class GameState(Enum):
    EXPLORING = 0
    BATTLE = 1
    DIALOGUE = 2
    MENU = 3


@dataclass
class Pokemon:
    name: str
    level: int
    max_hp: int
    current_hp: int
    attack: int
    defense: int
    speed: int
    moves: List[str] = field(default_factory=list)
    front_sprite: Optional[pygame.Surface] = None
    back_sprite: Optional[pygame.Surface] = None
    
    def is_fainted(self) -> bool:
        return self.current_hp <= 0
    
    def take_damage(self, damage: int) -> int:
        actual_damage = max(1, damage - self.defense // 4)
        self.current_hp = max(0, self.current_hp - actual_damage)
        return actual_damage
    
    def heal(self, amount: int):
        self.current_hp = min(self.max_hp, self.current_hp + amount)


@dataclass
class Trainer:
    name: str
    pokemon: List[Pokemon]
    sprite: Optional[pygame.Surface] = None
    defeated: bool = False
    reward: int = 0


@dataclass
class NPC:
    x: int
    y: int
    sprite: Optional[pygame.Surface] = None
    dialogue: List[str] = field(default_factory=list)
    trainer: Optional[Trainer] = None
    direction: Direction = Direction.DOWN


@dataclass
class Item:
    name: str
    item_type: str  # 'pokeball', 'potion', 'berry'
    quantity: int = 1
    sprite: Optional[pygame.Surface] = None


class PokemonDatabase:
    """Database of all Pokemon stats and moves"""
    
    POKEMON_DATA = {
        'bulbasaur': {'hp': 45, 'attack': 49, 'defense': 49, 'speed': 45, 
                      'moves': ['Tackle', 'Vine Whip', 'Razor Leaf']},
        'charmander': {'hp': 39, 'attack': 52, 'defense': 43, 'speed': 65,
                       'moves': ['Scratch', 'Ember', 'Flamethrower']},
        'squirtle': {'hp': 44, 'attack': 48, 'defense': 65, 'speed': 43,
                     'moves': ['Tackle', 'Water Gun', 'Bubble Beam']},
        'pikachu': {'hp': 35, 'attack': 55, 'defense': 40, 'speed': 90,
                    'moves': ['Quick Attack', 'Thunder Shock', 'Thunderbolt']},
        'jigglypuff': {'hp': 115, 'attack': 45, 'defense': 20, 'speed': 20,
                       'moves': ['Pound', 'Sing', 'Body Slam']},
        'geodude': {'hp': 40, 'attack': 80, 'defense': 100, 'speed': 20,
                    'moves': ['Tackle', 'Rock Throw', 'Earthquake']},
        'magikarp': {'hp': 20, 'attack': 10, 'defense': 55, 'speed': 80,
                     'moves': ['Splash', 'Tackle']},
        'psyduck': {'hp': 50, 'attack': 52, 'defense': 48, 'speed': 55,
                    'moves': ['Scratch', 'Confusion', 'Psychic']},
        'machop': {'hp': 70, 'attack': 80, 'defense': 50, 'speed': 35,
                   'moves': ['Low Kick', 'Karate Chop', 'Submission']},
        'gastly': {'hp': 30, 'attack': 35, 'defense': 30, 'speed': 80,
                   'moves': ['Lick', 'Shadow Ball', 'Sludge Bomb']}
    }
    
    @classmethod
    def create_pokemon(cls, name: str, level: int = 5) -> Pokemon:
        data = cls.POKEMON_DATA.get(name.lower(), cls.POKEMON_DATA['bulbasaur'])
        hp = data['hp'] + level * 2
        return Pokemon(
            name=name.capitalize(),
            level=level,
            max_hp=hp,
            current_hp=hp,
            attack=data['attack'] + level,
            defense=data['defense'] + level,
            speed=data['speed'],
            moves=data['moves'].copy()
        )


class SpriteManager:
    """Manages loading and caching of sprites"""
    
    def __init__(self):
        self.sprites: Dict[str, pygame.Surface] = {}
        self.base_path = 'sprites'
        
    def load_sprite(self, category: str, filename: str) -> Optional[pygame.Surface]:
        key = f"{category}/{filename}"
        if key in self.sprites:
            return self.sprites[key]
        
        try:
            path = f"{self.base_path}/{category}/{filename}"
            sprite = pygame.image.load(path).convert_alpha()
            self.sprites[key] = sprite
            return sprite
        except Exception as e:
            print(f"Warning: Could not load sprite {path}: {e}")
            return None
    
    def get_player_sprite(self, direction: Direction) -> Optional[pygame.Surface]:
        mapping = {
            Direction.UP: 'player-up.png',
            Direction.DOWN: 'player-down.png',
            Direction.LEFT: 'player-left.png',
            Direction.RIGHT: 'player-right.png'
        }
        return self.load_sprite('player', mapping[direction])
    
    def get_pokemon_front(self, name: str) -> Optional[pygame.Surface]:
        return self.load_sprite('pokemon', f"{name.lower()}-front.png")
    
    def get_pokemon_back(self, name: str) -> Optional[pygame.Surface]:
        return self.load_sprite('pokemon', f"{name.lower()}-back.png")


class TileMap:
    """Represents a location's tile map"""
    
    def __init__(self, width: int, height: int, default_tile: str = 'grass'):
        self.width = width
        self.height = height
        self.tiles: List[List[str]] = [[default_tile for _ in range(width)] for _ in range(height)]
        self.collidable_tiles = {'water', 'tree', 'rock', 'house-wall', 'counter', 'pc', 'bookshelf'}
        
    def set_tile(self, x: int, y: int, tile: str):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.tiles[y][x] = tile
    
    def get_tile(self, x: int, y: int) -> str:
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.tiles[y][x]
        return 'water'  # Out of bounds is like water (impassable)
    
    def is_collidable(self, x: int, y: int) -> bool:
        tile = self.get_tile(x, y)
        return tile in self.collidable_tiles


class Location:
    """Represents a game location (town, route, etc.)"""
    
    def __init__(self, name: str, width: int, height: int):
        self.name = name
        self.map = TileMap(width, height)
        self.npcs: List[NPC] = []
        self.items: List[Tuple[int, int, Item]] = []  # x, y, item
        self.connections: Dict[Direction, str] = {}  # direction -> next location
        
    def add_npc(self, npc: NPC):
        self.npcs.append(npc)
        
    def add_item(self, x: int, y: int, item: Item):
        self.items.append((x, y, item))
        
    def set_connection(self, direction: Direction, location_name: str):
        self.connections[direction] = location_name


class BattleSystem:
    """Handles Pokemon battle mechanics"""
    
    def __init__(self, player_party: List[Pokemon], enemy_trainer: Trainer):
        self.player_party = player_party
        self.enemy_trainer = enemy_trainer
        self.current_player_pokemon: Optional[Pokemon] = None
        self.current_enemy_pokemon: Optional[Pokemon] = None
        self.battle_log: List[str] = []
        self.turn = 'player'  # 'player' or 'enemy'
        self.battle_state = 'choice'  # 'choice', 'action', 'animating', 'ended'
        self.selected_move_index = 0
        self.menu_selection = 0  # For fight/run menu
        
        # Find first non-fainted pokemon
        self._find_next_player_pokemon()
        self._find_next_enemy_pokemon()
        
        if self.current_player_pokemon:
            self.battle_log.append(f"Go! {self.current_player_pokemon.name}!")
        if self.current_enemy_pokemon:
            self.battle_log.append(f"Enemy sent out {self.current_enemy_pokemon.name}!")
    
    def _find_next_player_pokemon(self):
        for pokemon in self.player_party:
            if not pokemon.is_fainted():
                self.current_player_pokemon = pokemon
                return
        self.current_player_pokemon = None
    
    def _find_next_enemy_pokemon(self):
        for pokemon in self.enemy_trainer.pokemon:
            if not pokemon.is_fainted():
                self.current_enemy_pokemon = pokemon
                return
        self.current_enemy_pokemon = None
    
    def calculate_damage(self, attacker: Pokemon, defender: Pokemon, move: str) -> int:
        base_power = 40
        if 'Whip' in move or 'Leaf' in move:
            base_power = 45
        elif 'Ember' in move or 'Flame' in move:
            base_power = 40
        elif 'Gun' in move or 'Bubble' in move:
            base_power = 40
        elif 'Thunder' in move or 'Shock' in move:
            base_power = 40
        elif 'Rock' in move or 'Earth' in move:
            base_power = 50
        elif 'Psychic' in move or 'Confusion' in move:
            base_power = 50
        elif 'Karate' in move or 'Kick' in move:
            base_power = 50
        elif 'Shadow' in move or 'Lick' in move:
            base_power = 45
        elif 'Body' in move or 'Slam' in move:
            base_power = 45
        elif 'Pound' in move:
            base_power = 40
        elif 'Scratch' in move or 'Tackle' in move:
            base_power = 35
        elif 'Quick' in move:
            base_power = 40
        
        # Simple damage formula
        damage = base_power * (attacker.attack / defender.defense) * (attacker.level / defender.level)
        damage = max(1, int(damage))
        
        # Critical hit chance
        if random.random() < 0.1:
            damage = int(damage * 1.5)
            return damage, True
        
        return damage, False
    
    def execute_player_move(self, move_index: int) -> Tuple[str, bool]:
        if not self.current_player_pokemon or not self.current_enemy_pokemon:
            return "", False
        
        move = self.current_player_pokemon.moves[move_index % len(self.current_player_pokemon.moves)]
        damage, critical = self.calculate_damage(
            self.current_player_pokemon, 
            self.current_enemy_pokemon, 
            move
        )
        
        actual_damage = self.current_enemy_pokemon.take_damage(damage)
        
        result = f"{self.current_player_pokemon.name} used {move}!"
        if critical:
            result += " Critical hit!"
        result += f" Dealt {actual_damage} damage."
        
        self.battle_log.append(result)
        
        if self.current_enemy_pokemon.is_fainted():
            self.battle_log.append(f"Enemy {self.current_enemy_pokemon.name} fainted!")
            self._find_next_enemy_pokemon()
            if not self.current_enemy_pokemon:
                self.battle_state = 'ended'
                return result, True  # Battle won
        
        self.battle_state = 'animating'
        return result, False
    
    def execute_enemy_turn(self) -> str:
        if not self.current_enemy_pokemon or not self.current_player_pokemon:
            return ""
        
        move = random.choice(self.current_enemy_pokemon.moves)
        damage, critical = self.calculate_damage(
            self.current_enemy_pokemon,
            self.current_player_pokemon,
            move
        )
        
        actual_damage = self.current_player_pokemon.take_damage(damage)
        
        result = f"Enemy {self.current_enemy_pokemon.name} used {move}!"
        if critical:
            result += " Critical hit!"
        result += f" Dealt {actual_damage} damage."
        
        self.battle_log.append(result)
        
        if self.current_player_pokemon.is_fainted():
            self.battle_log.append(f"{self.current_player_pokemon.name} fainted!")
            self._find_next_player_pokemon()
            if not self.current_player_pokemon:
                self.battle_state = 'ended'
                return result, True  # Battle lost
        
        return result, False
    
    def use_potion(self, potion_count: int) -> Tuple[str, bool]:
        if potion_count <= 0 or not self.current_player_pokemon:
            return "No potions left!", False
        
        heal_amount = 20
        old_hp = self.current_player_pokemon.current_hp
        self.current_player_pokemon.heal(heal_amount)
        healed = self.current_player_pokemon.current_hp - old_hp
        
        self.battle_log.append(f"Used Potion! Healed {healed} HP.")
        self.battle_state = 'animating'
        return f"Used Potion! Healed {healed} HP.", False
    
    def try_run(self) -> Tuple[str, bool]:
        if random.random() < 0.5:
            self.battle_state = 'ended'
            return "Got away safely!", True
        else:
            self.battle_log.append("Can't escape!")
            return "Can't escape!", False
    
    def is_player_victorious(self) -> bool:
        return (self.current_enemy_pokemon is None and 
                any(not p.is_fainted() for p in self.player_party))
    
    def is_player_defeated(self) -> bool:
        return all(p.is_fainted() for p in self.player_party)


class Game:
    """Main game class"""
    
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Pokemon-Style Adventure")
        self.clock = pygame.time.Clock()
        self.sprite_manager = SpriteManager()
        
        # Game state
        self.state = GameState.EXPLORING
        self.current_location: Optional[Location] = None
        self.locations: Dict[str, Location] = {}
        
        # Player
        self.player_x = 5
        self.player_y = 5
        self.player_direction = Direction.DOWN
        self.player_moving = False
        self.move_progress = 0
        self.move_target = None
        
        # Player's Pokemon party
        self.player_party: List[Pokemon] = []
        self.player_items: List[Item] = []
        self.money = 500
        
        # Battle
        self.current_battle: Optional[BattleSystem] = None
        self.battle_background: Optional[pygame.Surface] = None
        
        # Dialogue
        self.dialogue_lines: List[str] = []
        self.current_dialogue_index = 0
        
        # Font
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        # Setup game
        self.setup_locations()
        self.setup_player()
        
    def setup_locations(self):
        """Create town and route locations"""
        
        # Create Town
        town = Location("Pallet Town", 20, 15)
        
        # Set up town tiles
        for y in range(town.map.height):
            for x in range(town.map.width):
                town.map.set_tile(x, y, 'grass')
        
        # Add paths
        for x in range(8, 12, 2):
            for y in range(town.map.height):
                town.map.set_tile(x, y, 'dirt-path')
        
        # Add houses
        house_positions = [(2, 3), (15, 3), (2, 10)]
        for hx, hy in house_positions:
            # House floor
            for dy in range(3):
                for dx in range(4):
                    town.map.set_tile(hx + dx, hy + dy, 'house-floor')
            # House walls
            for dx in range(4):
                town.map.set_tile(hx + dx, hy, 'house-wall')
                town.map.set_tile(hx + dx, hy + 2, 'house-wall')
            for dy in range(3):
                town.map.set_tile(hx, hy + dy, 'house-wall')
                town.map.set_tile(hx + 3, hy + dy, 'house-wall')
            # Door
            town.map.set_tile(hx + 1, hy + 2, 'door')
            # Interior furniture
            town.map.set_tile(hx + 2, hy + 1, 'pc')
            town.map.set_tile(hx + 3, hy + 1, 'bookshelf')
        
        # Add flowers
        flower_positions = [(1, 1), (18, 1), (1, 13), (18, 13), (5, 7), (14, 7)]
        for fx, fy in flower_positions:
            town.map.set_tile(fx, fy, 'flower')
        
        # Add trees
        tree_positions = [(0, 0), (19, 0), (0, 14), (19, 14), (6, 0), (13, 0)]
        for tx, ty in tree_positions:
            town.map.set_tile(tx, ty, 'tree')
        
        # Add NPCs
        professor = NPC(8, 5, dialogue=[
            "Welcome to Pallet Town!",
            "I'm Professor Oak, the Pokemon researcher.",
            "Be careful on the routes - wild Pokemon and trainers await!",
            "Press SPACE to interact with people and objects."
        ])
        professor.sprite = self.sprite_manager.load_sprite('npc', 'npc-down.png')
        town.add_npc(professor)
        
        # Add trainer NPC
        rival = NPC(10, 10, dialogue=["Let's battle!"])
        rival.sprite = self.sprite_manager.load_sprite('npc', 'trainer-down.png')
        rival.trainer = Trainer(
            name="Rival",
            pokemon=[
                PokemonDatabase.create_pokemon('charmander', 7),
                PokemonDatabase.create_pokemon('pikachu', 6)
            ],
            reward=100
        )
        town.add_npc(rival)
        
        # Add items
        potion_item = Item('Potion', 'potion', 1)
        potion_item.sprite = self.sprite_manager.load_sprite('items', 'potion.png')
        town.add_item(17, 2, potion_item)
        
        pokeball_item = Item('Poke Ball', 'pokeball', 1)
        pokeball_item.sprite = self.sprite_manager.load_sprite('items', 'pokeball.png')
        town.add_item(1, 12, pokeball_item)
        
        # Connection to route
        town.set_connection(Direction.UP, "Route 1")
        
        self.locations["Pallet Town"] = town
        
        # Create Route 1
        route = Location("Route 1", 25, 20)
        
        # Set up route tiles
        for y in range(route.map.height):
            for x in range(route.map.width):
                route.map.set_tile(x, y, 'grass')
        
        # Add dirt path
        for y in range(route.map.height):
            route.map.set_tile(12, y, 'dirt-path')
            if y > 5:
                route.map.set_tile(11, y, 'dirt-path')
                route.map.set_tile(13, y, 'dirt-path')
        
        # Add bridge
        for x in range(10, 15):
            route.map.set_tile(x, 10, 'bridge')
        
        # Add water
        for y in range(5, 10):
            for x in range(5, 10):
                route.map.set_tile(x, y, 'water')
        
        # Add rocks
        rock_positions = [(3, 3), (20, 3), (3, 15), (20, 15), (8, 17), (16, 17)]
        for rx, ry in rock_positions:
            route.map.set_tile(rx, ry, 'rock')
        
        # Add trees along edges
        for x in range(0, route.map.width, 3):
            route.map.set_tile(x, 0, 'tree')
            route.map.set_tile(x, route.map.height - 1, 'tree')
        for y in range(0, route.map.height, 3):
            route.map.set_tile(0, y, 'tree')
            route.map.set_tile(route.map.width - 1, y, 'tree')
        
        # Add sand patches
        for i in range(5):
            sx, sy = random.randint(1, route.map.width - 2), random.randint(1, route.map.height - 2)
            route.map.set_tile(sx, sy, 'sand')
        
        # Add trainers on route
        trainer1 = NPC(8, 5, dialogue=["I challenge you to a battle!"])
        trainer1.sprite = self.sprite_manager.load_sprite('npc', 'trainer-down.png')
        trainer1.trainer = Trainer(
            name="Bug Catcher",
            pokemon=[
                PokemonDatabase.create_pokemon('bulbasaur', 5),
                PokemonDatabase.create_pokemon('caterpie', 4)
            ],
            reward=50
        )
        route.add_npc(trainer1)
        
        trainer2 = NPC(16, 12, dialogue=["My Pokemon are the strongest!"])
        trainer2.sprite = self.sprite_manager.load_sprite('npc', 'trainer-down.png')
        trainer2.trainer = Trainer(
            name="Lass",
            pokemon=[
                PokemonDatabase.create_pokemon('jigglypuff', 6),
                PokemonDatabase.create_pokemon('psyduck', 5)
            ],
            reward=60
        )
        route.add_npc(trainer2)
        
        trainer3 = NPC(14, 17, dialogue=["You shall not pass without a battle!"])
        trainer3.sprite = self.sprite_manager.load_sprite('npc', 'trainer-down.png')
        trainer3.trainer = Trainer(
            name="Hiker",
            pokemon=[
                PokemonDatabase.create_pokemon('geodude', 7),
                PokemonDatabase.create_pokemon('machop', 6)
            ],
            reward=70
        )
        route.add_npc(trainer3)
        
        # Add items on route
        berry_item = Item('Berry', 'berry', 1)
        berry_item.sprite = self.sprite_manager.load_sprite('items', 'berry.png')
        route.add_item(2, 8, berry_item)
        
        pokeball2 = Item('Poke Ball', 'pokeball', 1)
        pokeball2.sprite = self.sprite_manager.load_sprite('items', 'pokeball.png')
        route.add_item(22, 16, pokeball2)
        
        # Connection back to town
        route.set_connection(Direction.DOWN, "Pallet Town")
        
        self.locations["Route 1"] = route
        
        # Start in town
        self.current_location = town
    
    def setup_player(self):
        """Initialize player's Pokemon party"""
        # Give player a starter Pokemon
        starter = PokemonDatabase.create_pokemon('squirtle', 5)
        starter.front_sprite = self.sprite_manager.get_pokemon_front('squirtle')
        starter.back_sprite = self.sprite_manager.get_pokemon_back('squirtle')
        self.player_party.append(starter)
        
        # Add another Pokemon
        pikachu = PokemonDatabase.create_pokemon('pikachu', 5)
        pikachu.front_sprite = self.sprite_manager.get_pokemon_front('pikachu')
        pikachu.back_sprite = self.sprite_manager.get_pokemon_back('pikachu')
        self.player_party.append(pikachu)
        
        # Give some items
        potion = Item('Potion', 'potion', 5)
        potion.sprite = self.sprite_manager.load_sprite('items', 'potion.png')
        self.player_items.append(potion)
        
        pokeball = Item('Poke Ball', 'pokeball', 10)
        pokeball.sprite = self.sprite_manager.load_sprite('items', 'pokeball.png')
        self.player_items.append(pokeball)
    
    def handle_input(self):
        """Handle player input"""
        keys = pygame.key.get_pressed()
        
        if self.state == GameState.EXPLORING:
            if not self.player_moving:
                new_x, new_y = self.player_x, self.player_y
                
                if keys[pygame.K_UP] or keys[pygame.K_w]:
                    self.player_direction = Direction.UP
                    new_y -= 1
                elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
                    self.player_direction = Direction.DOWN
                    new_y += 1
                elif keys[pygame.K_LEFT] or keys[pygame.K_a]:
                    self.player_direction = Direction.LEFT
                    new_x -= 1
                elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                    self.player_direction = Direction.RIGHT
                    new_x += 1
                elif keys[pygame.K_SPACE]:
                    self.interact()
                    return
                
                if new_x != self.player_x or new_y != self.player_y:
                    if not self.current_location.map.is_collidable(new_x, new_y):
                        self.move_target = (new_x, new_y)
                        self.player_moving = True
                        self.move_progress = 0
            
            # Check for location transitions
            if self.current_location:
                connections = self.current_location.connections
                if self.player_direction == Direction.UP and Direction.UP in connections:
                    if self.player_y == 0:
                        self.transition_to_location(connections[Direction.UP], Direction.DOWN)
                elif self.player_direction == Direction.DOWN and Direction.DOWN in connections:
                    if self.player_y == self.current_location.map.height - 1:
                        self.transition_to_location(connections[Direction.DOWN], Direction.UP)
        
        elif self.state == GameState.BATTLE:
            self.handle_battle_input()
        
        elif self.state == GameState.DIALOGUE:
            if pygame.key.get_pressed()[pygame.K_SPACE]:
                self.advance_dialogue()
    
    def handle_battle_input(self):
        """Handle input during battle"""
        if not self.current_battle:
            return
        
        if self.current_battle.battle_state == 'choice':
            keys = pygame.key.get_pressed()
            
            if keys[pygame.K_UP] or keys[pygame.K_w]:
                self.current_battle.menu_selection = max(0, self.current_battle.menu_selection - 1)
            elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
                self.current_battle.menu_selection = min(3, self.current_battle.menu_selection + 1)
            elif keys[pygame.K_SPACE] or keys[pygame.K_z]:
                if self.current_battle.menu_selection == 0:  # Fight
                    self.current_battle.battle_state = 'action'
                    self.current_battle.selected_move_index = 0
                elif self.current_battle.menu_selection == 1:  # Bag
                    self.use_item_from_bag()
                elif self.current_battle.menu_selection == 3:  # Run
                    result, escaped = self.current_battle.try_run()
                    self.current_battle.battle_log.append(result)
                    if escaped:
                        self.end_battle(False)
        
        elif self.current_battle.battle_state == 'action':
            keys = pygame.key.get_pressed()
            moves = self.current_battle.current_player_pokemon.moves
            
            if keys[pygame.K_UP] or keys[pygame.K_w]:
                self.current_battle.selected_move_index = max(0, self.current_battle.selected_move_index - 1)
            elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
                self.current_battle.selected_move_index = min(len(moves) - 1, self.current_battle.selected_move_index + 1)
            elif keys[pygame.K_SPACE] or keys[pygame.K_z] or keys[pygame.K_ESCAPE]:
                if keys[pygame.K_ESCAPE]:
                    self.current_battle.battle_state = 'choice'
                else:
                    result, won = self.current_battle.execute_player_move(self.current_battle.selected_move_index)
                    self.current_battle.battle_log.append(result)
                    if won:
                        self.end_battle(True)
                    else:
                        self.current_battle.battle_state = 'animating'
    
    def use_item_from_bag(self):
        """Use an item from the bag during battle"""
        for i, item in enumerate(self.player_items):
            if item.item_type == 'potion' and item.quantity > 0:
                result, _ = self.current_battle.use_potion(item.quantity)
                self.current_battle.battle_log.append(result)
                item.quantity -= 1
                if item.quantity <= 0:
                    self.player_items.remove(item)
                self.current_battle.battle_state = 'animating'
                return
        self.current_battle.battle_log.append("No usable items!")
    
    def interact(self):
        """Interact with NPCs or items"""
        if not self.current_location:
            return
        
        # Calculate interaction position based on direction
        interact_x, interact_y = self.player_x, self.player_y
        if self.player_direction == Direction.UP:
            interact_y -= 1
        elif self.player_direction == Direction.DOWN:
            interact_y += 1
        elif self.player_direction == Direction.LEFT:
            interact_x -= 1
        elif self.player_direction == Direction.RIGHT:
            interact_x += 1
        
        # Check for NPCs
        for npc in self.current_location.npcs:
            if npc.x == interact_x and npc.y == interact_y:
                if npc.trainer and not npc.trainer.defeated:
                    # Start battle with trainer
                    self.start_battle(npc.trainer)
                elif npc.dialogue:
                    self.show_dialogue(npc.dialogue)
                return
        
        # Check for items
        for i, (item_x, item_y, item) in enumerate(self.current_location.items):
            if item_x == interact_x and item_y == interact_y:
                self.player_items.append(item)
                self.show_dialogue([f"Found {item.name}!"])
                self.current_location.items.pop(i)
                return
    
    def start_battle(self, trainer: Trainer):
        """Start a battle with a trainer"""
        self.state = GameState.BATTLE
        self.current_battle = BattleSystem(self.player_party.copy(), trainer)
        
        # Load sprites for Pokemon
        for pokemon in self.current_battle.player_party:
            pokemon.front_sprite = self.sprite_manager.get_pokemon_front(pokemon.name.lower())
            pokemon.back_sprite = self.sprite_manager.get_pokemon_back(pokemon.name.lower())
        
        for pokemon in self.current_battle.enemy_trainer.pokemon:
            pokemon.front_sprite = self.sprite_manager.get_pokemon_front(pokemon.name.lower())
    
    def end_battle(self, player_won: bool):
        """End the current battle"""
        if player_won and self.current_battle:
            # Award money
            self.money += self.current_battle.enemy_trainer.reward
            self.current_battle.battle_log.append(f"You won ${self.current_battle.enemy_trainer.reward}!")
            
            # Mark trainer as defeated
            if self.current_location:
                for npc in self.current_location.npcs:
                    if npc.trainer == self.current_battle.enemy_trainer:
                        npc.trainer.defeated = True
                        break
        
        self.current_battle = None
        self.state = GameState.EXPLORING
    
    def show_dialogue(self, lines: List[str]):
        """Show dialogue to the player"""
        self.dialogue_lines = lines
        self.current_dialogue_index = 0
        self.state = GameState.DIALOGUE
    
    def advance_dialogue(self):
        """Advance to the next dialogue line"""
        self.current_dialogue_index += 1
        if self.current_dialogue_index >= len(self.dialogue_lines):
            self.state = GameState.EXPLORING
            self.dialogue_lines = []
            self.current_dialogue_index = 0
    
    def transition_to_location(self, location_name: str, entry_direction: Direction):
        """Transition to a different location"""
        if location_name in self.locations:
            self.current_location = self.locations[location_name]
            
            # Set player position based on entry direction
            if entry_direction == Direction.UP:
                self.player_y = self.current_location.map.height - 2
                self.player_x = self.current_location.map.width // 2
            elif entry_direction == Direction.DOWN:
                self.player_y = 1
                self.player_x = self.current_location.map.width // 2
            
            self.player_direction = entry_direction
    
    def update(self):
        """Update game state"""
        if self.state == GameState.EXPLORING:
            # Update player movement
            if self.player_moving and self.move_target:
                self.move_progress += 0.2
                if self.move_progress >= 1.0:
                    self.player_x, self.player_y = self.move_target
                    self.player_moving = False
                    self.move_target = None
                    self.move_progress = 0
        
        elif self.state == GameState.BATTLE:
            if self.current_battle and self.current_battle.battle_state == 'animating':
                # Enemy turn after delay
                if len(self.current_battle.battle_log) > 0:
                    result, lost = self.current_battle.execute_enemy_turn()
                    if lost:
                        self.current_battle.battle_log.append("You blacked out...")
                        # Heal Pokemon and return to last center
                        for pokemon in self.player_party:
                            pokemon.current_hp = pokemon.max_hp
                        self.end_battle(False)
                    else:
                        self.current_battle.battle_state = 'choice'
    
    def render(self):
        """Render the game"""
        self.screen.fill(BLACK)
        
        if self.state == GameState.EXPLORING:
            self.render_exploration()
        elif self.state == GameState.BATTLE:
            self.render_battle()
        elif self.state == GameState.DIALOGUE:
            self.render_exploration()
            self.render_dialogue()
        
        pygame.display.flip()
    
    def render_exploration(self):
        """Render the exploration view"""
        if not self.current_location:
            return
        
        # Calculate camera offset to center player
        camera_x = self.player_x * TILE_SIZE - SCREEN_WIDTH // 2
        camera_y = self.player_y * TILE_SIZE - SCREEN_HEIGHT // 2
        
        # Render tiles
        for y in range(self.current_location.map.height):
            for x in range(self.current_location.map.width):
                tile = self.current_location.map.get_tile(x, y)
                tile_sprite = self.sprite_manager.load_sprite('tiles', f"{tile}.png")
                
                screen_x = x * TILE_SIZE - camera_x
                screen_y = y * TILE_SIZE - camera_y
                
                if tile_sprite:
                    self.screen.blit(tile_sprite, (screen_x, screen_y))
                else:
                    # Fallback colored rectangle
                    color = GREEN if tile == 'grass' else BROWN if tile == 'dirt-path' else BLUE
                    pygame.draw.rect(self.screen, color, (screen_x, screen_y, TILE_SIZE, TILE_SIZE))
        
        # Render items
        for item_x, item_y, item in self.current_location.items:
            screen_x = item_x * TILE_SIZE - camera_x
            screen_y = item_y * TILE_SIZE - camera_y
            if item.sprite:
                self.screen.blit(item.sprite, (screen_x, screen_y))
            else:
                pygame.draw.circle(self.screen, YELLOW, (screen_x + TILE_SIZE//2, screen_y + TILE_SIZE//2), 8)
        
        # Render NPCs
        for npc in self.current_location.npcs:
            screen_x = npc.x * TILE_SIZE - camera_x
            screen_y = npc.y * TILE_SIZE - camera_y
            if npc.sprite:
                self.screen.blit(npc.sprite, (screen_x, screen_y))
            else:
                pygame.draw.rect(self.screen, PURPLE, (screen_x, screen_y, TILE_SIZE, TILE_SIZE))
        
        # Render player
        player_sprite = self.sprite_manager.get_player_sprite(self.player_direction)
        player_x = self.player_x * TILE_SIZE - camera_x
        player_y = self.player_y * TILE_SIZE - camera_y
        
        if player_sprite:
            self.screen.blit(player_sprite, (player_x, player_y))
        else:
            pygame.draw.rect(self.screen, RED, (player_x, player_y, TILE_SIZE, TILE_SIZE))
        
        # Render UI
        self.render_ui()
    
    def render_battle(self):
        """Render the battle scene"""
        if not self.current_battle:
            return
        
        # Battle background
        self.screen.fill(LIGHT_BLUE)
        
        # Draw ground
        pygame.draw.rect(self.screen, GREEN, (0, SCREEN_HEIGHT // 2, SCREEN_WIDTH, SCREEN_HEIGHT // 2))
        
        # Draw enemy trainer area
        pygame.draw.rect(self.screen, DARK_BLUE, (SCREEN_WIDTH // 2, 50, SCREEN_WIDTH // 2 - 100, 150))
        
        # Draw player area
        pygame.draw.rect(self.screen, (50, 100, 50), (50, SCREEN_HEIGHT - 200, SCREEN_WIDTH // 2, 150))
        
        # Render enemy Pokemon
        enemy_pokemon = self.current_battle.current_enemy_pokemon
        if enemy_pokemon:
            if enemy_pokemon.front_sprite:
                self.screen.blit(enemy_pokemon.front_sprite, (SCREEN_WIDTH - 200, 80))
            else:
                pygame.draw.circle(self.screen, RED, (SCREEN_WIDTH - 150, 150), 40)
            
            # Enemy info box
            pygame.draw.rect(self.screen, WHITE, (SCREEN_WIDTH // 2 + 20, 30, 250, 80))
            pygame.draw.rect(self.screen, BLACK, (SCREEN_WIDTH // 2 + 20, 30, 250, 80), 2)
            
            name_text = self.small_font.render(f"{enemy_pokemon.name} Lv.{enemy_pokemon.level}", True, BLACK)
            self.screen.blit(name_text, (SCREEN_WIDTH // 2 + 30, 40))
            
            hp_text = self.small_font.render(f"HP: {enemy_pokemon.current_hp}/{enemy_pokemon.max_hp}", True, BLACK)
            self.screen.blit(hp_text, (SCREEN_WIDTH // 2 + 30, 60))
            
            # HP bar
            hp_ratio = enemy_pokemon.current_hp / enemy_pokemon.max_hp
            hp_bar_width = int(200 * hp_ratio)
            pygame.draw.rect(self.screen, RED, (SCREEN_WIDTH // 2 + 30, 75, 200, 10))
            pygame.draw.rect(self.screen, GREEN, (SCREEN_WIDTH // 2 + 30, 75, hp_bar_width, 10))
        
        # Render player Pokemon (back sprite)
        player_pokemon = self.current_battle.current_player_pokemon
        if player_pokemon:
            if player_pokemon.back_sprite:
                self.screen.blit(player_pokemon.back_sprite, (150, SCREEN_HEIGHT - 180))
            else:
                pygame.draw.circle(self.screen, BLUE, (200, SCREEN_HEIGHT - 120), 40)
            
            # Player info box
            pygame.draw.rect(self.screen, WHITE, (20, SCREEN_HEIGHT - 120, 280, 100))
            pygame.draw.rect(self.screen, BLACK, (20, SCREEN_HEIGHT - 120, 280, 100), 2)
            
            name_text = self.small_font.render(f"{player_pokemon.name} Lv.{player_pokemon.level}", True, BLACK)
            self.screen.blit(name_text, (30, SCREEN_HEIGHT - 110))
            
            hp_text = self.small_font.render(f"HP: {player_pokemon.current_hp}/{player_pokemon.max_hp}", True, BLACK)
            self.screen.blit(hp_text, (30, SCREEN_HEIGHT - 90))
            
            # HP bar
            hp_ratio = player_pokemon.current_hp / player_pokemon.max_hp
            hp_bar_width = int(200 * hp_ratio)
            pygame.draw.rect(self.screen, RED, (30, SCREEN_HEIGHT - 70, 200, 10))
            pygame.draw.rect(self.screen, GREEN, (30, SCREEN_HEIGHT - 70, hp_bar_width, 10))
            
            exp_text = self.small_font.render(f"EXP: {player_pokemon.level * 10}/100", True, BLACK)
            self.screen.blit(exp_text, (30, SCREEN_HEIGHT - 50))
        
        # Render battle menu
        self.render_battle_menu()
        
        # Render battle log
        self.render_battle_log()
    
    def render_battle_menu(self):
        """Render the battle menu"""
        if not self.current_battle:
            return
        
        menu_x = SCREEN_WIDTH - 300
        menu_y = SCREEN_HEIGHT - 150
        
        # Menu background
        pygame.draw.rect(self.screen, WHITE, (menu_x, menu_y, 280, 130))
        pygame.draw.rect(self.screen, BLACK, (menu_x, menu_y, 280, 130), 2)
        
        if self.current_battle.battle_state == 'choice':
            options = ['FIGHT', 'BAG', 'POKEMON', 'RUN']
            for i, option in enumerate(options):
                color = RED if i == self.current_battle.menu_selection else BLACK
                text = self.font.render(option, True, color)
                self.screen.blit(text, (menu_x + 20, menu_y + 20 + i * 30))
                
                # Selection arrow
                if i == self.current_battle.menu_selection:
                    arrow = self.font.render('>', True, RED)
                    self.screen.blit(arrow, (menu_x - 10, menu_y + 20 + i * 30))
        
        elif self.current_battle.battle_state == 'action':
            # Show moves
            moves = self.current_battle.current_player_pokemon.moves
            for i, move in enumerate(moves):
                color = RED if i == self.current_battle.selected_move_index else BLACK
                text = self.small_font.render(move, True, color)
                self.screen.blit(text, (menu_x + 20, menu_y + 20 + i * 30))
                
                if i == self.current_battle.selected_move_index:
                    arrow = self.small_font.render('>', True, RED)
                    self.screen.blit(arrow, (menu_x - 10, menu_y + 20 + i * 30))
            
            back_text = self.small_font.render('ESC - Back', True, GRAY)
            self.screen.blit(back_text, (menu_x + 20, menu_y + 100))
    
    def render_battle_log(self):
        """Render the battle message log"""
        if not self.current_battle:
            return
        
        log_x = 20
        log_y = SCREEN_HEIGHT - 150
        
        # Log background
        pygame.draw.rect(self.screen, WHITE, (log_x, log_y, SCREEN_WIDTH - 340, 130))
        pygame.draw.rect(self.screen, BLACK, (log_x, log_y, SCREEN_WIDTH - 340, 130), 2)
        
        # Show last 3 messages
        recent_logs = self.current_battle.battle_log[-3:]
        for i, message in enumerate(recent_logs):
            text = self.small_font.render(message[:50], True, BLACK)
            self.screen.blit(text, (log_x + 10, log_y + 10 + i * 35))
    
    def render_dialogue(self):
        """Render dialogue box"""
        if not self.dialogue_lines or self.current_dialogue_index >= len(self.dialogue_lines):
            return
        
        # Dialogue box
        box_height = 100
        box_y = SCREEN_HEIGHT - box_height - 20
        pygame.draw.rect(self.screen, WHITE, (20, box_y, SCREEN_WIDTH - 40, box_height))
        pygame.draw.rect(self.screen, BLACK, (20, box_y, SCREEN_WIDTH - 40, box_height), 3)
        
        # Dialogue text
        dialogue = self.dialogue_lines[self.current_dialogue_index]
        words = dialogue.split()
        lines = []
        current_line = ""
        
        for word in words:
            test_line = current_line + " " + word if current_line else word
            if self.font.size(test_line)[0] < SCREEN_WIDTH - 60:
                current_line = test_line
            else:
                lines.append(current_line)
                current_line = word
        lines.append(current_line)
        
        for i, line in enumerate(lines[:3]):
            text = self.font.render(line, True, BLACK)
            self.screen.blit(text, (40, box_y + 15 + i * 30))
        
        # Continue indicator
        if self.current_dialogue_index < len(self.dialogue_lines) - 1:
            continue_text = self.small_font.render("Press SPACE to continue...", True, GRAY)
            self.screen.blit(continue_text, (SCREEN_WIDTH - 200, box_y + box_height - 30))
    
    def render_ui(self):
        """Render the game UI"""
        # Top bar with money
        pygame.draw.rect(self.screen, DARK_BLUE, (0, 0, SCREEN_WIDTH, 40))
        money_text = self.small_font.render(f"${self.money}", True, WHITE)
        self.screen.blit(money_text, (SCREEN_WIDTH - 80, 10))
        
        # Pokemon count
        active_pokemon = sum(1 for p in self.player_party if not p.is_fainted())
        pokemon_text = self.small_font.render(f"Pokemon: {active_pokemon}/{len(self.player_party)}", True, WHITE)
        self.screen.blit(pokemon_text, (10, 10))
        
        # Location name
        if self.current_location:
            loc_text = self.small_font.render(self.current_location.name, True, WHITE)
            self.screen.blit(loc_text, (SCREEN_WIDTH // 2 - 50, 10))
        
        # Controls hint
        controls_text = self.small_font.render("Arrow Keys/WASD: Move | SPACE: Interact", True, WHITE)
        self.screen.blit(controls_text, (SCREEN_WIDTH // 2 - 120, 380))
    
    def run(self):
        """Main game loop"""
        running = True
        
        while running:
            self.clock.tick(FPS)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        if self.state == GameState.BATTLE:
                            # Can't escape from battle with ESC
                            pass
                        else:
                            running = False
            
            self.handle_input()
            self.update()
            self.render()
        
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()
