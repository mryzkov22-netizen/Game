import os
from PIL import Image, ImageDraw

# Create placeholder sprites with different colors for identification
sprite_dirs = {
    'player': [('player-down.png', '#3498db'), ('player-up.png', '#2980b9'), 
               ('player-left.png', '#1abc9c'), ('player-right.png', '#16a085')],
    'npc': [('npc-down.png', '#9b59b6'), ('trainer-down.png', '#8e44ad')],
    'items': [('pokeball.png', '#e74c3c'), ('potion.png', '#e91e63'), ('berry.png', '#ff5722')],
    'tiles': [('grass.png', '#2ecc71'), ('dirt-path.png', '#d4ac6e'), ('water.png', '#3498db'),
              ('tree.png', '#27ae60'), ('house-floor.png', '#d35400'), ('house-wall.png', '#f39c12'),
              ('door.png', '#8e44ad'), ('counter.png', '#95a5a6'), ('pc.png', '#34495e'),
              ('bookshelf.png', '#795548'), ('flower.png', '#ff69b4'), ('rock.png', '#7f8c8d'),
              ('sand.png', '#f1c40f'), ('bridge.png', '#a0522d')],
    'pokemon': [
        ('bulbasaur-front.png', '#4CAF50'), ('bulbasaur-back.png', '#45a049'),
        ('charmander-front.png', '#FF5722'), ('charmander-back.png', '#E64A19'),
        ('squirtle-front.png', '#2196F3'), ('squirtle-back.png', '#1976D2'),
        ('pikachu-front.png', '#FFEB3B'), ('pikachu-back.png', '#FDD835'),
        ('jigglypuff-front.png', '#FFC0CB'), ('jigglypuff-back.png', '#F48FB1'),
        ('geodude-front.png', '#795548'), ('geodude-back.png', '#6D4C41'),
        ('magikarp-front.png', '#FF5722'), ('magikarp-back.png', '#E64A19'),
        ('psyduck-front.png', '#FFEB3B'), ('psyduck-back.png', '#FDD835'),
        ('machop-front.png', '#9E9E9E'), ('machop-back.png', '#757575'),
        ('gastly-front.png', '#673AB7'), ('gastly-back.png', '#512DA8')
    ]
}

base_dir = '/workspace/sprites'

for category, files in sprite_dirs.items():
    dir_path = os.path.join(base_dir, category)
    os.makedirs(dir_path, exist_ok=True)
    
    for filename, color in files:
        # Create 32x32 or 64x64 sprite (pokemon are larger)
        size = 64 if category == 'pokemon' else 32
        img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Draw a simple shape based on category
        if category == 'player' or category == 'npc':
            # Draw a person-like shape
            draw.ellipse([size//4, size//4, 3*size//4, 3*size//4], fill=color + 'FF')
            draw.rectangle([size//3, size//2, 2*size//3, 3*size//4], fill='#000000FF')
        elif category == 'items':
            # Draw a circle for items
            draw.ellipse([size//6, size//6, 5*size//6, 5*size//6], fill=color + 'FF')
        elif category == 'tiles':
            # Fill the entire tile
            draw.rectangle([0, 0, size-1, size-1], fill=color + 'FF')
            # Add some texture
            for i in range(0, size, 8):
                draw.line([(i, 0), (i, size)], fill=(0, 0, 0, 50))
        elif category == 'pokemon':
            # Draw pokemon-like shape
            draw.ellipse([size//8, size//8, 7*size//8, 7*size//8], fill=color + 'FF')
            # Add eyes
            eye_color = '#000000FF'
            eye_size = size // 8
            draw.ellipse([size//4, size//3, size//4 + eye_size, size//3 + eye_size], fill=eye_color)
            draw.ellipse([5*size//8, size//3, 5*size//8 + eye_size, size//3 + eye_size], fill=eye_color)
        
        img.save(os.path.join(dir_path, filename))
        print(f"Created: {os.path.join(dir_path, filename)}")

print("All sprites created successfully!")
