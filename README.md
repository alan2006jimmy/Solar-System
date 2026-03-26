# Solar System Simulation (Midpoint Circle Algorithm)

A Python program using Pygame to simulate our Solar System, satisfying all the requested requirements.

## Requirements Covered
1. **Algorithm Used:** `Midpoint Circle Algorithm`. 
   - A custom `draw_circle_midpoint` function is implemented to draw both empty circles (for orbits) and solid circles (for celestial bodies) explicitly using this algorithm without relying on Pygame's built-in `pygame.draw.circle`.
2. **Circle Drawing:** Both planets and their orbital paths are drawn purely using the midpoint circle algorithm described above.
3. **Animation:** The game runs at a smooth 60 FPS update loop. The planets continuously update their positions every frame using `math.cos` and `math.sin`.
4. **Scaling:** You can use the **Mouse Wheel** to zoom in and out of the solar system. This scales the sizes of the planets, their distances from the sun, and the rendering dynamically.
5. **Rotation:** 
   - **Orbital Rotation:** Planets and moons rotate around their respective parent bodies (e.g., Earth revolves around the Sun, Moon around Earth).
   - **Axial Rotation:** A marker line from the center of each body to its edge rotates dynamically to demonstrate the celestial body spinning on its own axis.

## Controls
- **Scroll Mouse Wheel:** Zoom In / Zoom Out (Scaling)
- **Left Click & Drag:** Pan around the solar system

## How to Run

> [!IMPORTANT]
> This is a **Python** project. Do **NOT** use `npm start` or any `npm` commands, as they are for Node.js projects and will fail.

### Option 1: VS Code (Recommended)
This project is configured for VS Code. To run:
1. Open the **Run and Debug** panel (`Ctrl+Shift+D`).
2. Select **"Run Solar System Simulation"**.
3. Press `F5`.

### Option 2: Command Line
Ensure you have Python installed, then install the Pygame-ce dependency:
```bash
pip install -r requirements.txt
```
Run the simulation:
```bash
python solar_system.py
```
