import pygame
import math
import sys

# Initialize Pygame
pygame.init()

# Setup Display
WIDTH, HEIGHT = 900, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Solar System Simulation - Midpoint Circle Algorithm")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
GREY = (150, 150, 150)
DARK_GREY = (80, 80, 80)
ORANGE = (255, 165, 0)
BLUE = (100, 149, 237)
RED = (188, 39, 50)
BROWN = (139, 69, 19)
GOLD = (218, 165, 32)
ORBIT_COLOR = (40, 40, 40)

def draw_circle_midpoint(surface, color, center, radius, solid=False):
    """
    Implementation of the Midpoint Circle Algorithm to draw either a solid or outline circle.
    """
    x0, y0 = int(center[0]), int(center[1])
    radius = int(radius)
    if radius <= 0:
        return
        
    x = radius
    y = 0
    p = 1 - radius

    def draw_points(_x, _y):
        surface.set_at((x0 + _x, y0 + _y), color)
        surface.set_at((x0 + _y, y0 + _x), color)
        surface.set_at((x0 - _y, y0 + _x), color)
        surface.set_at((x0 - _x, y0 + _y), color)
        surface.set_at((x0 - _x, y0 - _y), color)
        surface.set_at((x0 - _y, y0 - _x), color)
        surface.set_at((x0 + _y, y0 - _x), color)
        surface.set_at((x0 + _x, y0 - _y), color)

    def draw_lines(_x, _y):
        # Draw horizontal lines between points to fill the circle
        pygame.draw.line(surface, color, (x0 - _x, y0 + _y), (x0 + _x, y0 + _y))
        pygame.draw.line(surface, color, (x0 - _x, y0 - _y), (x0 + _x, y0 - _y))
        pygame.draw.line(surface, color, (x0 - _y, y0 + _x), (x0 + _y, y0 + _x))
        pygame.draw.line(surface, color, (x0 - _y, y0 - _x), (x0 + _y, y0 - _x))

    draw_func = draw_lines if solid else draw_points

    draw_func(x, y)
    while x > y:
        y += 1
        if p <= 0:
            p = p + 2 * y + 1
        else:
            x -= 1
            p = p + 2 * y - 2 * x + 1
        if x < y:
            break
        draw_func(x, y)

class CelestialBody:
    def __init__(self, name, color, radius, distance, orbit_speed, rotation_speed):
        self.name = name
        self.color = color
        self.radius = radius                 # Size of the body
        self.distance = distance             # Distance from parent
        self.orbit_speed = orbit_speed       # Speed of revolution
        self.rotation_speed = rotation_speed # Speed of axial rotation
        self.orbit_angle = 0
        self.rotation_angle = 0
        self.children = []                   # Moons or orbiting bodies
        
    def add_child(self, child):
        self.children.append(child)
        
    def update(self):
        # Update angles for animation
        self.orbit_angle += self.orbit_speed
        self.rotation_angle += self.rotation_speed
        for child in self.children:
            child.update()
            
    def draw(self, surface, parent_x, parent_y, scale_factor):
        # Apply scaling
        scaled_dist = self.distance * scale_factor
        scaled_radius = max(2, int(self.radius * scale_factor))
        
        # Calculate orbital position
        x = parent_x + scaled_dist * math.cos(self.orbit_angle)
        y = parent_y + scaled_dist * math.sin(self.orbit_angle)

        # Draw orbit line using Midpoint algorithm
        if scaled_dist > 0:
            draw_circle_midpoint(surface, ORBIT_COLOR, (parent_x, parent_y), scaled_dist, solid=False)
            
        # Draw solid circle for the celestial body
        draw_circle_midpoint(surface, self.color, (x, y), scaled_radius, solid=True)
        
        # Draw rotation line to visually indicate axial rotation
        end_x = x + scaled_radius * math.cos(self.rotation_angle)
        end_y = y + scaled_radius * math.sin(self.rotation_angle)
        pygame.draw.line(surface, DARK_GREY, (x, y), (end_x, end_y), max(1, int(2 * scale_factor)))
        
        # Draw children recursively
        for child in self.children:
            child.draw(surface, x, y, scale_factor)

def main():
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 16)
    
    # Create Sun and Planets (name, color, radius, distance, orbit speed, rotation speed)
    sun = CelestialBody("Sun", YELLOW, 30, 0, 0, 0.02)
    
    mercury = CelestialBody("Mercury", GREY, 4, 60, 0.05, 0.02)
    venus = CelestialBody("Venus", ORANGE, 7, 100, 0.03, -0.01)
    earth = CelestialBody("Earth", BLUE, 8, 150, 0.02, 0.2)
    mars = CelestialBody("Mars", RED, 6, 200, 0.015, 0.02)
    jupiter = CelestialBody("Jupiter", BROWN, 18, 300, 0.008, 0.12)
    saturn = CelestialBody("Saturn", GOLD, 15, 410, 0.005, 0.1)
    
    # Add moons
    moon = CelestialBody("Moon", GREY, 2, 20, 0.08, 0.08)
    earth.add_child(moon)
    
    phobos = CelestialBody("Phobos", GREY, 1.5, 14, 0.09, 0)
    deimos = CelestialBody("Deimos", GREY, 1.2, 22, 0.06, 0)
    mars.add_child(phobos)
    mars.add_child(deimos)
    
    io = CelestialBody("Io", YELLOW, 2, 25, 0.1, 0)
    europa = CelestialBody("Europa", WHITE, 2, 35, 0.07, 0)
    jupiter.add_child(io)
    jupiter.add_child(europa)
    
    # Assembly
    sun.add_child(mercury)
    sun.add_child(venus)
    sun.add_child(earth)
    sun.add_child(mars)
    sun.add_child(jupiter)
    sun.add_child(saturn)

    scale_factor = 1.0
    center_offset_x = WIDTH // 2
    center_offset_y = HEIGHT // 2
    is_panning = False
    last_mouse_pos = (0, 0)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            # Handle Zooming (Scaling)
            elif event.type == pygame.MOUSEWHEEL:
                if event.y > 0:
                    scale_factor = min(scale_factor * 1.1, 5.0)
                elif event.y < 0:
                    scale_factor = max(scale_factor / 1.1, 0.1)
                    
            # Handle Panning (Translation)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: # Left click
                    is_panning = True
                    last_mouse_pos = event.pos
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    is_panning = False
            elif event.type == pygame.MOUSEMOTION:
                if is_panning:
                    dx = event.pos[0] - last_mouse_pos[0]
                    dy = event.pos[1] - last_mouse_pos[1]
                    center_offset_x += dx
                    center_offset_y += dy
                    last_mouse_pos = event.pos

        screen.fill(BLACK)
        
        # Update angles and draw the system recursively
        sun.update()
        sun.draw(screen, center_offset_x, center_offset_y, scale_factor)

        # Draw UI Overlay
        controls_text = font.render("Scroll to Zoom (Scaling) | Click and Drag to Pan | Planets & Moons automatically revolve (Rotation)", True, WHITE)
        screen.blit(controls_text, (10, 10))
        zoom_text = font.render(f"Zoom Level: {scale_factor:.2f}x", True, WHITE)
        screen.blit(zoom_text, (10, 35))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
