// Game Constants
const TILE_SIZE = 40;
const CANVAS_WIDTH = 800;
const CANVAS_HEIGHT = 600;

// Sprite paths
const SPRITES = {
    player: {
        down: 'sprites/player/player-down.png',
        up: 'sprites/player/player-up.png',
        left: 'sprites/player/player-left.png',
        right: 'sprites/player/player-right.png'
    },
    npc: {
        down: 'sprites/npc/npc-down.png',
        trainer: 'sprites/npc/trainer-down.png'
    },
    items: {
        pokeball: 'sprites/items/pokeball.png',
        potion: 'sprites/items/potion.png',
        berry: 'sprites/items/berry.png'
    },
    tiles: {
        grass: 'sprites/tiles/grass.png',
        dirtPath: 'sprites/tiles/dirt-path.png',
        water: 'sprites/tiles/water.png',
        tree: 'sprites/tiles/tree.png',
        houseFloor: 'sprites/tiles/house-floor.png',
        houseWall: 'sprites/tiles/house-wall.png',
        door: 'sprites/tiles/door.png',
        counter: 'sprites/tiles/counter.png',
        pc: 'sprites/tiles/pc.png',
        bookshelf: 'sprites/tiles/bookshelf.png',
        flower: 'sprites/tiles/flower.png',
        rock: 'sprites/tiles/rock.png',
        sand: 'sprites/tiles/sand.png',
        bridge: 'sprites/tiles/bridge.png'
    },
    pokemon: {}
};

// Initialize Pokemon sprites
const pokemonList = ['bulbasaur', 'charmander', 'squirtle', 'pikachu', 'jigglypuff', 
                     'geodude', 'magikarp', 'psyduck', 'machop', 'gastly'];
pokemonList.forEach(pokemon => {
    SPRITES.pokemon[pokemon] = {
        front: `sprites/pokemon/${pokemon}-front.png`,
        back: `sprites/pokemon/${pokemon}-back.png`
    };
});

// Pokemon data
const POKEMON_DATA = {
    bulbasaur: { name: 'Bulbasaur', hp: 45, maxHp: 45, attack: 49, defense: 49, speed: 45, moves: ['tackle', 'vine-whip'] },
    charmander: { name: 'Charmander', hp: 39, maxHp: 39, attack: 52, defense: 43, speed: 65, moves: ['scratch', 'ember'] },
    squirtle: { name: 'Squirtle', hp: 44, maxHp: 44, attack: 48, defense: 65, speed: 43, moves: ['tackle', 'scratch'] },
    pikachu: { name: 'Pikachu', hp: 35, maxHp: 35, attack: 55, defense: 40, speed: 90, moves: ['tackle', 'scratch'] },
    jigglypuff: { name: 'Jigglypuff', hp: 115, maxHp: 115, attack: 45, defense: 20, speed: 20, moves: ['tackle', 'scratch'] },
    geodude: { name: 'Geodude', hp: 40, maxHp: 40, attack: 80, defense: 100, speed: 20, moves: ['tackle', 'scratch'] },
    magikarp: { name: 'Magikarp', hp: 20, maxHp: 20, attack: 10, defense: 55, speed: 80, moves: ['tackle'] },
    psyduck: { name: 'Psyduck', hp: 50, maxHp: 50, attack: 52, defense: 48, speed: 55, moves: ['tackle', 'scratch'] },
    machop: { name: 'Machop', hp: 70, maxHp: 70, attack: 80, defense: 50, speed: 35, moves: ['tackle', 'scratch'] },
    gastly: { name: 'Gastly', hp: 30, maxHp: 30, attack: 35, defense: 30, speed: 80, moves: ['tackle', 'scratch'] }
};

// Move data
const MOVE_DATA = {
    tackle: { name: 'Tackle', power: 40, accuracy: 100 },
    scratch: { name: 'Scratch', power: 40, accuracy: 100 },
    ember: { name: 'Ember', power: 40, accuracy: 100 },
    'vine-whip': { name: 'Vine Whip', power: 45, accuracy: 100 }
};

// Map tile types
const TILES = {
    GRASS: 0,
    DIRT_PATH: 1,
    WATER: 2,
    TREE: 3,
    HOUSE_FLOOR: 4,
    HOUSE_WALL: 5,
    DOOR: 6,
    COUNTER: 7,
    PC: 8,
    BOOKSHELF: 9,
    FLOWER: 10,
    ROCK: 11,
    SAND: 12,
    BRIDGE: 13
};

// Collision data (true = walkable)
const COLLISION = {
    [TILES.GRASS]: true,
    [TILES.DIRT_PATH]: true,
    [TILES.WATER]: false,
    [TILES.TREE]: false,
    [TILES.HOUSE_FLOOR]: true,
    [TILES.HOUSE_WALL]: false,
    [TILES.DOOR]: true,
    [TILES.COUNTER]: false,
    [TILES.PC]: false,
    [TILES.BOOKSHELF]: false,
    [TILES.FLOWER]: true,
    [TILES.ROCK]: false,
    [TILES.SAND]: true,
    [TILES.BRIDGE]: true
};

// Town map (20x15 tiles)
const TOWN_MAP = [
    [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3],
    [3, 10, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 10, 3],
    [3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 5, 5, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 5, 4, 4, 4, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 5, 4, 4, 4, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 5, 4, 4, 4, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 5, 5, 5, 6, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 10, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 10, 3],
    [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]
];

// Route map (20x15 tiles)
const ROUTE_MAP = [
    [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3],
    [3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 11, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 1, 1, 1, 1, 13, 13, 1, 1, 1, 1, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 11, 0, 0, 0, 11, 0, 0, 0, 11, 0, 0, 0, 11, 0, 0, 3],
    [3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3],
    [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]
];

// NPCs and Trainers
const TOWN_NPCS = [
    { x: 8, y: 6, type: 'npc', direction: 'down', dialog: ['Welcome to our town!', 'There are wild Pokemon on the route.'] },
    { x: 5, y: 4, type: 'npc', direction: 'down', dialog: ['The Pokemon Center is east of here.', 'Take care of your Pokemon!'] }
];

const ROUTE_TRAINERS = [
    { x: 10, y: 6, type: 'trainer', direction: 'up', pokemon: [{ species: 'pikachu', level: 5 }], dialog: ['Ready to battle!'], defeated: false },
    { x: 7, y: 10, type: 'trainer', direction: 'up', pokemon: [{ species: 'geodude', level: 5 }], dialog: ['My Geodude is strong!'], defeated: false }
];

// Game state
const gameState = {
    currentMap: 'town',
    player: {
        x: 10,
        y: 8,
        direction: 'down',
        moving: false,
        moveProgress: 0,
        targetX: null,
        targetY: null
    },
    pokemon: null,
    items: {
        potions: 5,
        berries: 3,
        pokeballs: 10
    },
    inBattle: false,
    showDialog: false,
    dialogText: '',
    gameStarted: false
};

// Canvas and context
const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');
canvas.width = CANVAS_WIDTH;
canvas.height = CANVAS_HEIGHT;

// Image cache
const images = {};

// Load all images
function loadImages() {
    const allSprites = [];
    
    // Player sprites
    Object.values(SPRITES.player).forEach(src => allSprites.push(src));
    
    // NPC sprites
    Object.values(SPRITES.npc).forEach(src => allSprites.push(src));
    
    // Item sprites
    Object.values(SPRITES.items).forEach(src => allSprites.push(src));
    
    // Tile sprites
    Object.values(SPRITES.tiles).forEach(src => allSprites.push(src));
    
    // Pokemon sprites
    Object.values(SPRITES.pokemon).forEach(p => {
        allSprites.push(p.front);
        allSprites.push(p.back);
    });
    
    let loaded = 0;
    allSprites.forEach(src => {
        const img = new Image();
        img.src = src;
        img.onload = () => {
            loaded++;
        };
        images[src] = img;
    });
}

// Get current map
function getCurrentMap() {
    return gameState.currentMap === 'town' ? TOWN_MAP : ROUTE_MAP;
}

// Get NPCs for current map
function getCurrentNPCs() {
    if (gameState.currentMap === 'town') {
        return TOWN_NPCS;
    } else {
        return ROUTE_TRAINERS.filter(t => !t.defeated);
    }
}

// Check collision with tiles
function canMove(x, y) {
    const map = getCurrentMap();
    if (y < 0 || y >= map.length || x < 0 || x >= map[0].length) {
        return false;
    }
    return COLLISION[map[y][x]];
}

// Check collision with NPCs
function collidesWithNPC(x, y) {
    const npcs = getCurrentNPCs();
    return npcs.some(npc => npc.x === x && npc.y === y);
}

// Draw tile
function drawTile(tileX, tileY, tileType) {
    let spriteKey;
    switch (tileType) {
        case TILES.GRASS: spriteKey = SPRITES.tiles.grass; break;
        case TILES.DIRT_PATH: spriteKey = SPRITES.tiles.dirtPath; break;
        case TILES.WATER: spriteKey = SPRITES.tiles.water; break;
        case TILES.TREE: spriteKey = SPRITES.tiles.tree; break;
        case TILES.HOUSE_FLOOR: spriteKey = SPRITES.tiles.houseFloor; break;
        case TILES.HOUSE_WALL: spriteKey = SPRITES.tiles.houseWall; break;
        case TILES.DOOR: spriteKey = SPRITES.tiles.door; break;
        case TILES.COUNTER: spriteKey = SPRITES.tiles.counter; break;
        case TILES.PC: spriteKey = SPRITES.tiles.pc; break;
        case TILES.BOOKSHELF: spriteKey = SPRITES.tiles.bookshelf; break;
        case TILES.FLOWER: spriteKey = SPRITES.tiles.flower; break;
        case TILES.ROCK: spriteKey = SPRITES.tiles.rock; break;
        case TILES.SAND: spriteKey = SPRITES.tiles.sand; break;
        case TILES.BRIDGE: spriteKey = SPRITES.tiles.bridge; break;
        default: spriteKey = SPRITES.tiles.grass;
    }
    
    const img = images[spriteKey];
    if (img) {
        ctx.drawImage(img, tileX * TILE_SIZE, tileY * TILE_SIZE, TILE_SIZE, TILE_SIZE);
    } else {
        // Fallback colors
        const colors = {
            [TILES.GRASS]: '#74c69d',
            [TILES.DIRT_PATH]: '#d4a574',
            [TILES.WATER]: '#4a90d9',
            [TILES.TREE]: '#2d5a27',
            [TILES.HOUSE_FLOOR]: '#d4a574',
            [TILES.HOUSE_WALL]: '#8b4513',
            [TILES.DOOR]: '#654321',
            [TILES.COUNTER]: '#a0522d',
            [TILES.PC]: '#708090',
            [TILES.BOOKSHELF]: '#8b4513',
            [TILES.FLOWER]: '#ffb6c1',
            [TILES.ROCK]: '#808080',
            [TILES.SAND]: '#f4e4bc',
            [TILES.BRIDGE]: '#cd853f'
        };
        ctx.fillStyle = colors[tileType] || '#74c69d';
        ctx.fillRect(tileX * TILE_SIZE, tileY * TILE_SIZE, TILE_SIZE, TILE_SIZE);
    }
}

// Draw player
function drawPlayer() {
    const { x, y, direction } = gameState.player;
    let spriteKey;
    
    switch (direction) {
        case 'down': spriteKey = SPRITES.player.down; break;
        case 'up': spriteKey = SPRITES.player.up; break;
        case 'left': spriteKey = SPRITES.player.left; break;
        case 'right': spriteKey = SPRITES.player.right; break;
        default: spriteKey = SPRITES.player.down;
    }
    
    const img = images[spriteKey];
    const drawX = x * TILE_SIZE;
    const drawY = y * TILE_SIZE;
    
    if (img) {
        ctx.drawImage(img, drawX, drawY, TILE_SIZE, TILE_SIZE);
    } else {
        ctx.fillStyle = '#ff6b6b';
        ctx.fillRect(drawX + 5, drawY + 5, TILE_SIZE - 10, TILE_SIZE - 10);
    }
}

// Draw NPCs
function drawNPCs() {
    const npcs = getCurrentNPCs();
    npcs.forEach(npc => {
        const spriteKey = npc.type === 'trainer' ? SPRITES.npc.trainer : SPRITES.npc.down;
        const img = images[spriteKey];
        
        if (img) {
            ctx.drawImage(img, npc.x * TILE_SIZE, npc.y * TILE_SIZE, TILE_SIZE, TILE_SIZE);
        } else {
            ctx.fillStyle = npc.type === 'trainer' ? '#4169e1' : '#9370db';
            ctx.fillRect(npc.x * TILE_SIZE + 5, npc.y * TILE_SIZE + 5, TILE_SIZE - 10, TILE_SIZE - 10);
        }
    });
}

// Main render function
function render() {
    const map = getCurrentMap();
    
    // Clear canvas
    ctx.clearRect(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT);
    
    // Draw map
    for (let y = 0; y < map.length; y++) {
        for (let x = 0; x < map[y].length; x++) {
            drawTile(x, y, map[y][x]);
        }
    }
    
    // Draw NPCs
    drawNPCs();
    
    // Draw player
    drawPlayer();
    
    // Draw dialog if showing
    if (gameState.showDialog) {
        document.getElementById('dialog-box').classList.remove('hidden');
        document.getElementById('dialog-text').textContent = gameState.dialogText;
    } else {
        document.getElementById('dialog-box').classList.add('hidden');
    }
}

// Move player
function movePlayer(direction) {
    if (gameState.player.moving || gameState.inBattle) return;
    
    gameState.player.direction = direction;
    
    let newX = gameState.player.x;
    let newY = gameState.player.y;
    
    switch (direction) {
        case 'up': newY--; break;
        case 'down': newY++; break;
        case 'left': newX--; break;
        case 'right': newX++; break;
    }
    
    // Check map boundaries
    const map = getCurrentMap();
    if (newY < 0 || newY >= map.length || newX < 0 || newX >= map[0].length) {
        return;
    }
    
    // Check tile collision
    if (!canMove(newX, newY)) {
        return;
    }
    
    // Check NPC collision
    if (collidesWithNPC(newX, newY)) {
        interactWithNPC(newX, newY);
        return;
    }
    
    // Check for map transition
    if (gameState.currentMap === 'town' && newX === 10 && newY === 13) {
        gameState.currentMap = 'route';
        gameState.player.x = 10;
        gameState.player.y = 8;
        gameState.player.direction = 'down';
        showDialog('Entered Route 1!');
        return;
    }
    
    if (gameState.currentMap === 'route' && newX === 10 && newY === 1) {
        gameState.currentMap = 'town';
        gameState.player.x = 10;
        gameState.player.y = 12;
        gameState.player.direction = 'up';
        showDialog('Back in Town!');
        return;
    }
    
    // Start movement
    gameState.player.moving = true;
    gameState.player.targetX = newX;
    gameState.player.targetY = newY;
    gameState.player.moveProgress = 0;
}

// Interact with NPC
function interactWithNPC(x, y) {
    const npcs = getCurrentNPCs();
    const npc = npcs.find(n => n.x === x && n.y === y);
    
    if (npc) {
        if (npc.type === 'trainer' && !npc.defeated) {
            startBattle(npc);
        } else {
            showDialog(npc.dialog[Math.floor(Math.random() * npc.dialog.length)]);
        }
    }
}

// Show dialog
function showDialog(text) {
    gameState.showDialog = true;
    gameState.dialogText = text;
    render();
    
    setTimeout(() => {
        gameState.showDialog = false;
        gameState.dialogText = '';
        render();
    }, 2000);
}

// Battle system
let currentBattle = null;

function startBattle(trainer) {
    gameState.inBattle = true;
    
    const enemySpecies = trainer.pokemon[0].species;
    const enemyPokemonData = { ...POKEMON_DATA[enemySpecies] };
    enemyPokemonData.level = trainer.pokemon[0].level;
    enemyPokemonData.maxHp = enemyPokemonData.hp;
    enemyPokemonData.species = enemySpecies;
    
    currentBattle = {
        trainer: trainer,
        enemyPokemon: enemyPokemonData,
        turn: 'player',
        battleLog: []
    };
    
    // Show battle UI
    document.getElementById('battle-ui').classList.remove('hidden');
    document.getElementById('start-screen').classList.add('hidden');
    
    // Set up battle display
    updateBattleDisplay();
    
    showDialog(`Trainer wants to battle! Wild ${enemyPokemonData.name} appeared!`);
}

function updateBattleDisplay() {
    if (!currentBattle) return;
    
    const { enemyPokemon } = currentBattle;
    const playerPokemon = gameState.pokemon;
    
    // Get species from pokemon data (name is capitalized, species is lowercase)
    const getSpeciesFromName = (name) => {
        return Object.keys(POKEMON_DATA).find(key => 
            POKEMON_DATA[key].name.toLowerCase() === name.toLowerCase()
        );
    };
    
    // Enemy
    document.getElementById('enemy-name').textContent = `${enemyPokemon.name} Lv.${enemyPokemon.level}`;
    const enemySpecies = enemyPokemon.species || getSpeciesFromName(enemyPokemon.name);
    document.getElementById('enemy-sprite').src = SPRITES.pokemon[enemySpecies]?.front || SPRITES.pokemon.bulbasaur.front;
    
    const enemyHpPercent = (enemyPokemon.hp / enemyPokemon.maxHp) * 100;
    document.getElementById('enemy-hp-fill').style.width = `${Math.max(0, enemyHpPercent)}%`;
    
    // Player
    document.getElementById('player-name').textContent = `${playerPokemon.name} Lv.${playerPokemon.level}`;
    const playerSpecies = playerPokemon.species || getSpeciesFromName(playerPokemon.name);
    document.getElementById('player-sprite').src = SPRITES.pokemon[playerSpecies]?.back || SPRITES.pokemon.bulbasaur.back;
    
    const playerHpPercent = (playerPokemon.hp / playerPokemon.maxHp) * 100;
    document.getElementById('player-hp-fill').style.width = `${Math.max(0, playerHpPercent)}%`;
}

function battleAction(action) {
    if (!currentBattle || currentBattle.turn !== 'player') return;
    
    if (action === 'fight') {
        document.getElementById('battle-options').classList.add('hidden');
        document.getElementById('fight-options').classList.remove('hidden');
    } else if (action === 'bag') {
        document.getElementById('battle-options').classList.add('hidden');
        document.getElementById('bag-options').classList.remove('hidden');
    } else if (action === 'run') {
        tryRunFromBattle();
    } else if (action === 'back') {
        document.getElementById('battle-options').classList.remove('hidden');
        document.getElementById('fight-options').classList.add('hidden');
        document.getElementById('bag-options').classList.add('hidden');
    }
}

function useMove(moveName) {
    if (!currentBattle || currentBattle.turn !== 'player') return;
    
    const playerPokemon = gameState.pokemon;
    const enemyPokemon = currentBattle.enemyPokemon;
    const move = MOVE_DATA[moveName];
    
    if (!move) return;
    
    // Calculate damage
    const damage = Math.floor(((2 * playerPokemon.level / 5 + 2) * move.power * playerPokemon.attack / enemyPokemon.defense) / 50 + 2);
    
    // Apply damage
    enemyPokemon.hp = Math.max(0, enemyPokemon.hp - damage);
    
    document.getElementById('battle-text').textContent = `${playerPokemon.name} used ${move.name}! Dealt ${damage} damage!`;
    updateBattleDisplay();
    
    // Check if enemy fainted
    if (enemyPokemon.hp <= 0) {
        setTimeout(() => {
            endBattle(true);
        }, 1000);
        return;
    }
    
    // Enemy turn
    currentBattle.turn = 'enemy';
    setTimeout(() => enemyTurn(), 1500);
    
    document.getElementById('fight-options').classList.add('hidden');
    document.getElementById('battle-options').classList.remove('hidden');
}

function enemyTurn() {
    if (!currentBattle) return;
    
    const playerPokemon = gameState.pokemon;
    const enemyPokemon = currentBattle.enemyPokemon;
    
    // Enemy uses a random move
    const moves = enemyPokemon.moves || ['tackle'];
    const moveName = moves[Math.floor(Math.random() * moves.length)];
    const move = MOVE_DATA[moveName] || MOVE_DATA.tackle;
    
    // Calculate damage
    const damage = Math.floor(((2 * enemyPokemon.level / 5 + 2) * move.power * enemyPokemon.attack / playerPokemon.defense) / 50 + 2);
    
    // Apply damage
    playerPokemon.hp = Math.max(0, playerPokemon.hp - damage);
    
    document.getElementById('battle-text').textContent = `Enemy ${enemyPokemon.name} used ${move.name}! Dealt ${damage} damage!`;
    updateBattleDisplay();
    
    // Check if player Pokemon fainted
    if (playerPokemon.hp <= 0) {
        setTimeout(() => {
            endBattle(false);
        }, 1000);
        return;
    }
    
    currentBattle.turn = 'player';
}

function tryRunFromBattle() {
    if (!currentBattle) return;
    
    // 50% chance to escape
    if (Math.random() < 0.5) {
        document.getElementById('battle-text').textContent = 'Got away safely!';
        setTimeout(() => {
            endBattle(null);
        }, 1000);
    } else {
        document.getElementById('battle-text').textContent = "Can't escape!";
        currentBattle.turn = 'enemy';
        setTimeout(() => enemyTurn(), 1500);
    }
}

function useItem(item) {
    if (!currentBattle || currentBattle.turn !== 'player') return;
    
    const playerPokemon = gameState.pokemon;
    
    if (item === 'potion' && gameState.items.potions > 0) {
        gameState.items.potions--;
        playerPokemon.hp = Math.min(playerPokemon.maxHp, playerPokemon.hp + 20);
        document.getElementById('battle-text').textContent = `Used Potion! Recovered 20 HP.`;
        updateBattleDisplay();
        
        currentBattle.turn = 'enemy';
        setTimeout(() => enemyTurn(), 1500);
    } else if (item === 'berry' && gameState.items.berries > 0) {
        gameState.items.berries--;
        playerPokemon.hp = Math.min(playerPokemon.maxHp, playerPokemon.hp + 10);
        document.getElementById('battle-text').textContent = `Used Berry! Recovered 10 HP.`;
        updateBattleDisplay();
        
        currentBattle.turn = 'enemy';
        setTimeout(() => enemyTurn(), 1500);
    } else {
        document.getElementById('battle-text').textContent = "You don't have that item!";
    }
    
    document.getElementById('bag-options').classList.add('hidden');
    document.getElementById('battle-options').classList.remove('hidden');
}

function endBattle(playerWon) {
    document.getElementById('battle-ui').classList.add('hidden');
    
    if (playerWon) {
        currentBattle.trainer.defeated = true;
        showDialog(`You won! Trainer was defeated!`);
    } else if (playerWon === false) {
        // Player lost - heal Pokemon and respawn
        gameState.pokemon.hp = gameState.pokemon.maxHp;
        gameState.player.x = 10;
        gameState.player.y = 8;
        gameState.currentMap = 'town';
        showDialog('Your Pokemon fainted! You rushed to the Pokemon Center...');
    } else {
        // Ran away
        showDialog('You ran away from battle!');
    }
    
    currentBattle = null;
    gameState.inBattle = false;
    render();
}

// Choose starter Pokemon
function chooseStarter(species) {
    const baseData = POKEMON_DATA[species];
    gameState.pokemon = {
        ...baseData,
        species: species,
        level: 5
    };
    
    document.getElementById('start-screen').classList.add('hidden');
    gameState.gameStarted = true;
    
    showDialog(`You chose ${baseData.name}! Let's go on an adventure!`);
    render();
}

// Input handling
document.addEventListener('keydown', (e) => {
    if (!gameState.gameStarted) return;
    
    if (gameState.inBattle) return;
    
    switch (e.key) {
        case 'ArrowUp':
        case 'w':
        case 'W':
            movePlayer('up');
            break;
        case 'ArrowDown':
        case 's':
        case 'S':
            movePlayer('down');
            break;
        case 'ArrowLeft':
        case 'a':
        case 'A':
            movePlayer('left');
            break;
        case 'ArrowRight':
        case 'd':
        case 'D':
            movePlayer('right');
            break;
    }
});

// Battle button handlers
document.getElementById('btn-fight').addEventListener('click', () => battleAction('fight'));
document.getElementById('btn-bag').addEventListener('click', () => battleAction('bag'));
document.getElementById('btn-run').addEventListener('click', () => battleAction('run'));

document.querySelectorAll('.move-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        useMove(btn.dataset.move);
    });
});

document.getElementById('btn-use-potion').addEventListener('click', () => useItem('potion'));
document.getElementById('btn-use-berry').addEventListener('click', () => useItem('berry'));
document.getElementById('btn-back').addEventListener('click', () => battleAction('back'));

// Starter selection
document.querySelectorAll('#starter-selection button').forEach(btn => {
    btn.addEventListener('click', () => {
        chooseStarter(btn.dataset.pokemon);
    });
});

// Animation loop
function animate() {
    if (gameState.player.moving && !gameState.inBattle) {
        gameState.player.moveProgress += 0.1;
        
        if (gameState.player.moveProgress >= 1) {
            gameState.player.x = gameState.player.targetX;
            gameState.player.y = gameState.player.targetY;
            gameState.player.moving = false;
            gameState.player.moveProgress = 0;
            gameState.player.targetX = null;
            gameState.player.targetY = null;
            
            // Random encounter on route
            if (gameState.currentMap === 'route' && Math.random() < 0.15) {
                const wildPokemon = pokemonList.filter(p => p !== 'bulbasaur' && p !== 'charmander' && p !== 'squirtle');
                const randomSpecies = wildPokemon[Math.floor(Math.random() * wildPokemon.length)];
                const wildData = { ...POKEMON_DATA[randomSpecies], level: Math.floor(Math.random() * 3) + 3, species: randomSpecies };
                
                currentBattle = {
                    trainer: null,
                    enemyPokemon: wildData,
                    turn: 'player',
                    battleLog: []
                };
                
                gameState.inBattle = true;
                document.getElementById('battle-ui').classList.remove('hidden');
                updateBattleDisplay();
                showDialog(`Wild ${wildData.name} appeared!`);
            }
        }
    }
    
    render();
    requestAnimationFrame(animate);
}

// Initialize game
loadImages();
animate();
