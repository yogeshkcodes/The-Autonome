import os
import requests
import random
import uuid
import time
from dotenv import load_dotenv

load_dotenv()

HF_TOKEN = os.getenv("HUGGINGFACE_API_KEY")
API_URL = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"
HEADERS = {"Authorization": f"Bearer {HF_TOKEN}"}

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "../dashboard/public/art")
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

DATASET_DIR = os.path.join(os.path.dirname(__file__), "../dashboard/public/art/dataset/cyberpunk")

def _generate_local_svg(title, filename):
    """Creates a procedural Cyberpunk SVG if API fails."""
    colors = ["#ff00ff", "#00ffff", "#00ff00", "#ffff00", "#ff0000"]
    bg_color = "#050505"
    
    # Generate random shapes
    shapes = ""
    for _ in range(20):
        c = random.choice(colors)
        x = random.randint(0, 500)
        y = random.randint(0, 500)
        w = random.randint(10, 200)
        h = random.randint(10, 200)
        op = random.random() * 0.5
        shapes += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" opacity="{op}" />'
        
    # Glitch Lines
    for _ in range(10):
        y = random.randint(0, 500)
        c = random.choice(colors)
        shapes += f'<line x1="0" y1="{y}" x2="500" y2="{y}" stroke="{c}" stroke-width="{random.randint(1,5)}" opacity="0.7" />'

    svg_content = f"""
    <svg width="500" height="500" xmlns="http://www.w3.org/2000/svg">
      <rect width="100%" height="100%" fill="{bg_color}" />
      {shapes}
      <text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle" font-family="monospace" font-size="24" fill="#fff" font-weight="bold" letter-spacing="4">{title.upper()}</text>
      <text x="50%" y="55%" dominant-baseline="middle" text-anchor="middle" font-family="monospace" font-size="12" fill="#fff" opacity="0.5">AUTONOME_ASSET_{random.randint(1000,9999)}</text>
    </svg>
    """
    
    filepath = os.path.join(OUTPUT_DIR, filename)
    with open(filepath, "w") as f:
        f.write(svg_content)
    
    return f"/art/{filename}"

def generate_cyberpunk_art(title):
    """
    Instead of generating new art, we pick a random asset from the local dataset.
    This simulates using a 'Kaggle Dataset' as requested by the user.
    """
    try:
        if not os.path.exists(DATASET_DIR):
            print(f"⚠ DATASET MISSING: {DATASET_DIR}")
            return "/art/placeholder.svg"
            
        assets = [f for f in os.listdir(DATASET_DIR) if f.endswith(('.jpg', '.png', '.jpeg'))]
        
        if not assets:
            print("⚠ DATASET EMPTY")
            return "/art/placeholder.svg"
            
        # Pick Random Asset
        chosen = random.choice(assets)
        print(f"🎨 ASSET RETRIEVED: {chosen}")
        # Fix: Ensure URL matches the physical path in public/
        return f"/art/dataset/cyberpunk/{chosen}"

    except Exception as e:
        print(f"🎨 ERROR: {e}")
        return "/art/placeholder.svg"

def generate_loot_art(item_name):
    """Specific generator for Heist Loot."""
    # Similar flow but prompt specific for items
    return generate_cyberpunk_art(f"item icon, {item_name}, isometric, glowing border")

if __name__ == "__main__":
    # Test
    print(generate_cyberpunk_art("Offline_Test"))
