import time
from PIL import ImageGrab
import pyautogui

# --- Screen Coordinates Setup ---
# Note: You can adjust these coordinate boundaries based on your screen resolution
SENSOR_BOX = (300, 420, 360, 450)  # (Left, Top, Right, Bottom) sensor zone
CACTUS_COLOR_THRESHOLD = 100       # Dark pixel detection threshold

def trigger_jump():
    pyautogui.press('space')
    print("🦘 Obstacle detected! Jumping...")

def run_bot():
    print("🦖 Dino Bot initialized. Open the game window now!")
    print("Starting in 3 seconds... Click inside the game window!")
    time.sleep(3)
    
    # Trigger initial jump to start the game loop
    pyautogui.press('space')
    
    while True:
        # 1. Capture the specific bounding box region in front of the Dino
        screenshot = ImageGrab.grab(bbox=SENSOR_BOX)
        gray_image = screenshot.convert('L')  # Convert to Grayscale
        pixels = gray_image.load()
        
        # 2. Scan the box width and height matrices for dark cactus pixels
        obstacle_detected = False
        for x in range(gray_image.width):
            for y in range(gray_image.height):
                if pixels[x, y] < CACTUS_COLOR_THRESHOLD:
                    obstacle_detected = True
                    break
            if obstacle_detected:
                break
                
        # 3. Fire jump execution if an asset breaks the boundary lines
        if obstacle_detected:                   
            trigger_jump()
            # Give a brief delay to prevent multi-triggering on a single cactus
            time.sleep(0.18)

if __name__ == "__main__":
    try:
        run_bot()
    except KeyboardInterrupt:       
        print("\n🛑 Dino Bot shut down cleanly via terminal.")   
