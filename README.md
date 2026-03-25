 **Python Car Dodger**

A high-speed, 2D top-down driving game built with Python and Pygame. This project focuses on object-oriented game design, utilizing separate modules for road scrolling, player movement, and obstacle management.
 **Project Structure**

The game is built with a modular architecture to keep the main loop clean:

    mygame.py: The central hub. Manages the game loop, event handling, and coordinate updates.

    player.py: Handles player input and car positioning.

    obstacle.py: Manages the spawning and downward movement of enemy cars/objects.

    road.py: Controls the vertical scrolling background to create the illusion of speed.

    functions.py: Contains UI rendering functions like print_Cur_Time and print_Score.

🎮 Game Mechanics

    Linear Movement: Obstacles move at a constant or scaling speed relative to the road.

    Time Tracking: Uses time.time() to calculate survival duration in seconds, rounded to two decimal places.

    Procedural Spawning: Obstacles are instantiated and added to a list based on length checks (e.g., if len(obstacles) == 0).

    Blit Layering: Uses a specific draw order (Background → Road → Obstacles → Player → UI) to ensure proper visual depth.

🚀 Setup & Execution

    Install Dependencies:
    Bash

    pip install pygame

    Run the Game:
    Bash

    python mygame.py

 **Controls**

    Mouse/touchPad: Steer the blue car left and right.

 **Future Roadmap**

    Collision Detection: Implement pygame.Rect.colliderect to trigger a "Game Over" state.

    Difficulty Scaling: Increase the speed variable over time to challenge the player.

    Asset Variety: Add different car models and road textures.


  **Note**

  this game originally made for experimenting with modular Architecture and getting a good training for it
