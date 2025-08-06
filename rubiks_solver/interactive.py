import pygame
import sys
import random
import math
from pygame.math import Vector3
from cube import RubiksCube

# Initialize pygame
pygame.init()
WIDTH, HEIGHT = 1200, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rubik's Cube Simulator (2D/3D)")
clock = pygame.time.Clock()

# Color scheme
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BG_COLOR = (28, 28, 28)
HEADER_COLOR = (40, 40, 40)
TEXT_COLOR = WHITE
HIGHLIGHT_COLOR = (255, 213, 0)  # Yellow

COLORS = {
    'white': WHITE,
    'red': (255, 0, 0),
    'blue': (0, 0, 255),
    'green': (0, 255, 0),
    'orange': (255, 165, 0),
    'yellow': (255, 255, 0)
}

class Cube3D:
    def __init__(self, rubiks_cube):
        self.rubiks_cube = rubiks_cube
        self.cubies = self._create_cubies()
        self.angle_x = 0
        self.angle_y = 0
        self.camera_z = -8

    def _create_cubies(self):
        """Create 27 small cubes (3x3x3)"""
        cubies = []
        for x in (-1, 0, 1):
            for y in (-1, 0, 1):
                for z in (-1, 0, 1):
                    cubies.append({
                        'pos': Vector3(x, y, z),
                        'colors': self._get_face_colors(x, y, z)
                    })
        return cubies

    def _get_face_colors(self, x, y, z):
        """Determine colors for each face of a cubie"""
        colors = {}
        if x == 1: colors['right'] = self.rubiks_cube.faces['R'][1-y][1+z]
        if x == -1: colors['left'] = self.rubiks_cube.faces['L'][1-y][1+z]
        if y == 1: colors['top'] = self.rubiks_cube.faces['U'][1+z][1+x]
        if y == -1: colors['bottom'] = self.rubiks_cube.faces['D'][1+z][1+x]
        if z == 1: colors['front'] = self.rubiks_cube.faces['F'][1-y][1+x]
        if z == -1: colors['back'] = self.rubiks_cube.faces['B'][1-y][1-x]
        return colors

    def project(self, point, win_width, win_height):
        """3D to 2D projection with perspective"""
        factor = 400 / (self.camera_z - point.z)
        x = point.x * factor + win_width / 2
        y = -point.y * factor + win_height / 2
        return (x, y)

    def rotate_view(self, dx, dy):
        """Rotate the 3D view"""
        self.angle_x += dx
        self.angle_y += dy

    def draw(self, surface):
        """Draw all cubies in 3D"""
        for cubie in sorted(self.cubies, key=lambda c: -c['pos'].z):  # Basic Z-sorting
            self._draw_cubie(surface, cubie)

    def _draw_cubie(self, surface, cubie):
        """Draw a single 3D cubie"""
        # Apply rotations
        rotated = self._rotate_point(cubie['pos'])
        
        # Project to 2D
        center = self.project(rotated, surface.get_width(), surface.get_height())
        size = 25  # Visual size of each cubie
        
        # Draw each visible face
        for face, color_name in cubie['colors'].items():
            if color_name:
                self._draw_face(surface, face, center, size, COLORS[color_name])

    def _rotate_point(self, point):
        """Apply 3D rotations to a point"""
        # X-axis rotation
        y = point.y * math.cos(self.angle_x) - point.z * math.sin(self.angle_x)
        z = point.y * math.sin(self.angle_x) + point.z * math.cos(self.angle_x)
        # Y-axis rotation
        x = point.x * math.cos(self.angle_y) + z * math.sin(self.angle_y)
        z = -point.x * math.sin(self.angle_y) + z * math.cos(self.angle_y)
        return Vector3(x, y, z)

    def _draw_face(self, surface, face, center, size, color):
        """Draw one face of a cubie"""
        offsets = {
            'front': [(1,1), (1,-1), (-1,-1), (-1,1)],
            'back': [(-1,1), (-1,-1), (1,-1), (1,1)],
            'left': [(-1,1), (-1,-1), (1,-1), (1,1)],
            'right': [(1,1), (1,-1), (-1,-1), (-1,1)],
            'top': [(1,1), (1,-1), (-1,-1), (-1,1)],
            'bottom': [(1,1), (1,-1), (-1,-1), (-1,1)]
        }
        
        # Calculate face corners
        corners = []
        for dx, dy in offsets[face]:
            px = center[0] + dx * size
            py = center[1] + dy * size
            corners.append((px, py))
        
        # Draw the face
        if len(corners) >= 3:
            pygame.draw.polygon(surface, color, corners)
            pygame.draw.polygon(surface, BLACK, corners, 2)

class InteractiveCube:
    def __init__(self):
        self.cube = RubiksCube()
        self.cube3d = Cube3D(self.cube)
        self.view_3d = False
        self.face_size = 60
        self.x_offset = 200
        self.y_offset = 150
        
        # Fonts
        self.header_font = pygame.font.SysFont('Arial', 34, bold=True)
        self.controls_font = pygame.font.SysFont('Arial', 24)

    def draw_2d_face(self, face, x, y):
        """Draw a single face in 2D"""
        for row in range(3):
            for col in range(3):
                pygame.draw.rect(screen, COLORS[self.cube.faces[face][row][col]], 
                               (x + col*self.face_size, 
                                y + row*self.face_size,
                                self.face_size, self.face_size))
                pygame.draw.rect(screen, BLACK,
                               (x + col*self.face_size,
                                y + row*self.face_size,
                                self.face_size, self.face_size), 2)

    def draw_2d_cube(self):
        """Draw all six faces in 2D net format"""
        # Up face (top center)
        self.draw_2d_face('U', self.x_offset + self.face_size*4, self.y_offset)
        
        # Middle faces
        self.draw_2d_face('L', self.x_offset + self.face_size*1, self.y_offset + self.face_size*3)
        self.draw_2d_face('F', self.x_offset + self.face_size*4, self.y_offset + self.face_size*3)
        self.draw_2d_face('R', self.x_offset + self.face_size*7, self.y_offset + self.face_size*3)
        self.draw_2d_face('B', self.x_offset + self.face_size*10, self.y_offset + self.face_size*3)
        
        # Down face
        self.draw_2d_face('D', self.x_offset + self.face_size*4, self.y_offset + self.face_size*6)

    def draw_header(self):
        """Draw move counter and controls"""
        pygame.draw.rect(screen, HEADER_COLOR, (0, 0, WIDTH, 100))
        
        # Current moves
        moves_text = f"Moves: {' '.join(self.cube.move_history[-8:])}"
        text = self.header_font.render(moves_text, True, TEXT_COLOR)
        text_rect = text.get_rect(center=(WIDTH//2, 40))
        screen.blit(text, text_rect)
        
        # Total moves
        count_text = f"Total moves: {len(self.cube.move_history)}"
        count = self.header_font.render(count_text, True, TEXT_COLOR)
        count_rect = count.get_rect(center=(WIDTH//2, 75))
        screen.blit(count, count_rect)

    def draw_controls(self):
        """Draw control instructions"""
        controls_2d = [
            ("0", "Reset Cube"),
            ("L/R/U/D/F/B", "Rotate Faces"),
            ("S", "Scramble"),
            ("V", "Toggle 3D View"),
            ("Q", "Quit")
        ]
        
        controls_3d = [
            ("Arrow Keys", "Rotate View"),
            ("0", "Reset Cube"),
            ("V", "Toggle 2D View"),
            ("Q", "Quit")
        ]
        
        controls = controls_3d if self.view_3d else controls_2d
        y_pos = HEIGHT - 100
        
        for keys, desc in controls:
            keys_text = self.controls_font.render(keys, True, HIGHLIGHT_COLOR)
            desc_text = self.controls_font.render(desc, True, WHITE)
            screen.blit(keys_text, (50, y_pos))
            screen.blit(desc_text, (200, y_pos))
            y_pos += 30

    def handle_input(self):
        """Process keyboard inputs"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    return False
                elif event.key == pygame.K_0:  # Reset
                    self.cube = RubiksCube()
                    self.cube3d = Cube3D(self.cube)
                elif event.key == pygame.K_v:  # Toggle view
                    self.view_3d = not self.view_3d
                elif event.key == pygame.K_s:  # Scramble
                    self.scramble()
                elif event.key in [pygame.K_l, pygame.K_r, pygame.K_u, 
                                  pygame.K_d, pygame.K_f, pygame.K_b]:
                    moves = {
                        pygame.K_l: "L",
                        pygame.K_r: "R",
                        pygame.K_u: "U",
                        pygame.K_d: "D",
                        pygame.K_f: "F",
                        pygame.K_b: "B"
                    }
                    move = moves[event.key]
                    self.cube.apply_move(move)
                    self.cube3d = Cube3D(self.cube)  # Update 3D model
        
        # Continuous rotation in 3D view
        if self.view_3d:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]: self.cube3d.rotate_view(0, -0.02)
            if keys[pygame.K_RIGHT]: self.cube3d.rotate_view(0, 0.02)
            if keys[pygame.K_UP]: self.cube3d.rotate_view(-0.02, 0)
            if keys[pygame.K_DOWN]: self.cube3d.rotate_view(0.02, 0)
        
        return True

    def scramble(self, moves=20):
        """Randomize the cube"""
        move_options = ['L', 'R', 'U', 'D', 'F', 'B', "L'", "R'", "U'", "D'", "F'", "B'", "L2", "R2", "U2", "D2", "F2", "B2"]
        for _ in range(moves):
            move = random.choice(move_options)
            self.cube.apply_move(move)
        self.cube3d = Cube3D(self.cube)  # Refresh 3D model

    def draw_frame(self):
        """Update the display"""
        screen.fill(BG_COLOR)
        
        if self.view_3d:
            self.cube3d.draw(screen)
        else:
            self.draw_2d_cube()
        
        self.draw_header()
        self.draw_controls()
        pygame.display.flip()

    def run(self):
        """Main game loop"""
        running = True
        while running:
            running = self.handle_input()
            self.draw_frame()
            clock.tick(60)

if __name__ == "__main__":
    app = InteractiveCube()
    app.run()
    pygame.quit()
    sys.exit()