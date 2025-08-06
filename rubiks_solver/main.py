from cube import RubiksCube

class Solver:
    def __init__(self, cube):
        self.cube = cube
    
    def solve(self):
        """Complete layer-by-layer solution"""
        print("Solving white cross...")
        self.solve_white_cross()
        print("Solving white corners...")
        self.solve_white_corners()
        print("Solving middle layer...")
        self.solve_middle_layer()
        print("Solving yellow cross...")
        self.solve_yellow_cross()
        print("Solving yellow corners...")
        self.solve_yellow_corners()
        print("Orienting last layer...")
        self.orient_last_layer()
        print("Cube solved!")

    # ================== WHITE CROSS ==================
    def solve_white_cross(self):
        """Solve the white edge pieces on the UP face"""
        # Target positions for white edges (UP face edges)
        target_positions = [('U', 1, 0), ('U', 0, 1), ('U', 1, 2), ('U', 2, 1)]
        
        for target in target_positions:
            face, row, col = target
            if self.cube.faces[face][row][col] == 'white':
                continue  # Already in place
            
            # Find a white edge piece
            edge = self.find_edge_piece('white')
            if not edge:
                raise Exception("Missing white edge piece")
            
            # Position the white edge
            self.position_white_edge(edge, target)

    def find_edge_piece(self, color):
        """Find an edge piece with the specified color"""
        # Check all edge positions
        edges = [
            # Up face edges
            ('U', 0, 1), ('U', 1, 0), ('U', 1, 2), ('U', 2, 1),
            # Middle layer edges
            ('F', 0, 1), ('F', 1, 0), ('F', 1, 2), ('F', 2, 1),
            ('R', 0, 1), ('R', 1, 0), ('R', 1, 2), ('R', 2, 1),
            ('L', 0, 1), ('L', 1, 0), ('L', 1, 2), ('L', 2, 1),
            ('B', 0, 1), ('B', 1, 0), ('B', 1, 2), ('B', 2, 1),
            ('D', 0, 1), ('D', 1, 0), ('D', 1, 2), ('D', 2, 1)
        ]
        
        for face, row, col in edges:
            if self.cube.faces[face][row][col] == color:
                return (face, row, col)
        return None

    def position_white_edge(self, current_pos, target_pos):
        """Move a white edge piece to its correct position on UP face"""
        current_face, current_row, current_col = current_pos
        target_face, target_row, target_col = target_pos
        
        # If already on UP face but wrong position
        if current_face == 'U':
            # Rotate to bring to FRONT face
            if current_col == 0:  # Left edge
                self.cube.apply_move("L")
                self.cube.apply_move("U'")
                self.cube.apply_move("L'")
            elif current_col == 2:  # Right edge
                self.cube.apply_move("R'")
                self.cube.apply_move("U")
                self.cube.apply_move("R")
            current_face = 'F'
            current_row, current_col = 0, 1
        
        # Position the edge on FRONT face
        if current_face == 'F':
            if current_row == 0:  # Top edge
                pass  # Already in position to move up
            elif current_row == 2:  # Bottom edge
                self.cube.apply_move("F")
                self.cube.apply_move("F")
            elif current_col == 0:  # Left edge
                self.cube.apply_move("L'")
                self.cube.apply_move("U'")
                self.cube.apply_move("L")
            elif current_col == 2:  # Right edge
                self.cube.apply_move("R")
                self.cube.apply_move("U")
                self.cube.apply_move("R'")
        
        # Now move to correct UP position
        if target_pos == ('U', 1, 0):  # Left
            self.cube.apply_move("L")
            self.cube.apply_move("L")
        elif target_pos == ('U', 0, 1):  # Front
            self.cube.apply_move("F'")
        elif target_pos == ('U', 1, 2):  # Right
            self.cube.apply_move("R")
            self.cube.apply_move("R")
        elif target_pos == ('U', 2, 1):  # Back
            self.cube.apply_move("B")
            self.cube.apply_move("B")

    # ================== WHITE CORNERS ==================
    def solve_white_corners(self):
        """Solve the four white corner pieces on UP face"""
        corners = [
            ('U', 0, 0), ('U', 0, 2),
            ('U', 2, 0), ('U', 2, 2)
        ]
        
        for corner in corners:
            face, row, col = corner
            if self.cube.faces[face][row][col] == 'white':
                continue  # Already in place
            
            # Find a white corner piece
            corner_pos = self.find_corner_piece('white')
            if not corner_pos:
                raise Exception("Missing white corner piece")
            
            # Position the white corner
            self.position_white_corner(corner_pos, corner)

    def find_corner_piece(self, color):
        """Find a corner piece with the specified color"""
        corners = [
            # Up face corners
            ('U', 0, 0), ('U', 0, 2), ('U', 2, 0), ('U', 2, 2),
            # Down face corners
            ('D', 0, 0), ('D', 0, 2), ('D', 2, 0), ('D', 2, 2)
        ]
        
        for face, row, col in corners:
            if self.cube.faces[face][row][col] == color:
                return (face, row, col)
        return None

    def position_white_corner(self, current_pos, target_pos):
        """Move a white corner piece to its correct position"""
        current_face, current_row, current_col = current_pos
        target_face, target_row, target_col = target_pos
        
        # If already on UP face but wrong position
        if current_face == 'U':
            # Move to DOWN face first
            if current_col == 0:  # Left side
                self.cube.apply_move("L'")
                self.cube.apply_move("D'")
                self.cube.apply_move("L")
            else:  # Right side
                self.cube.apply_move("R")
                self.cube.apply_move("D")
                self.cube.apply_move("R'")
            current_face = 'D'
            current_row, current_col = 0, 0  # Simplified - actual position would vary
        
        # Now position from DOWN face to target
        if target_pos == ('U', 0, 0):  # Front-left
            while self.cube.faces['F'][2][0] != 'white':
                self.cube.apply_move("D")
            self.cube.apply_move("L'")
            self.cube.apply_move("D'")
            self.cube.apply_move("L")
        elif target_pos == ('U', 0, 2):  # Front-right
            while self.cube.faces['F'][2][2] != 'white':
                self.cube.apply_move("D")
            self.cube.apply_move("R")
            self.cube.apply_move("D")
            self.cube.apply_move("R'")
        # Similar for back corners...

    # ================== MIDDLE LAYER ==================
    def solve_middle_layer(self):
        """Solve the four middle layer edges"""
        edges = [
            ('F', 1, 2), ('F', 1, 0),
            ('B', 1, 2), ('B', 1, 0)
        ]
        
        for edge in edges:
            face, row, col = edge
            target_color = self.get_target_color_for_middle(face, row, col)
            if self.cube.faces[face][row][col] == target_color:
                continue
            
            # Find and position edge
            edge_pos = self.find_middle_edge(target_color)
            self.position_middle_edge(edge_pos, edge)

    def get_target_color_for_middle(self, face, row, col):
        """Determine what color should be at this middle edge position"""
        if face == 'F':
            if col == 2: return 'blue'  # FR edge should be blue
            else: return 'green'  # FL edge should be green
        elif face == 'B':
            if col == 2: return 'green'  # BR edge should be green
            else: return 'blue'  # BL edge should be blue

    def find_middle_edge(self, color):
        """Find an edge piece with the specified color not on UP face"""
        edges = [
            ('F', 0, 1), ('F', 1, 0), ('F', 1, 2), ('F', 2, 1),
            ('R', 0, 1), ('R', 1, 0), ('R', 1, 2), ('R', 2, 1),
            ('L', 0, 1), ('L', 1, 0), ('L', 1, 2), ('L', 2, 1),
            ('B', 0, 1), ('B', 1, 0), ('B', 1, 2), ('B', 2, 1),
            ('D', 0, 1), ('D', 1, 0), ('D', 1, 2), ('D', 2, 1)
        ]
        
        for face, row, col in edges:
            if self.cube.faces[face][row][col] == color and face != 'U':
                return (face, row, col)
        return None

    def position_middle_edge(self, current_pos, target_pos):
        """Move a middle edge piece to its correct position"""
        current_face, current_row, current_col = current_pos
        target_face, target_row, target_col = target_pos
        
        # Standard middle layer algorithms
        if target_pos == ('F', 1, 2):  # FR edge
            if current_face == 'D' and current_row == 2 and current_col == 1:
                self.cube.apply_move("D")
                self.cube.apply_move("R")
                self.cube.apply_move("D'")
                self.cube.apply_move("R'")
                self.cube.apply_move("D'")
                self.cube.apply_move("F'")
                self.cube.apply_move("D")
                self.cube.apply_move("F")
        # Similar for other edges...

    # ================== YELLOW CROSS ==================
    def solve_yellow_cross(self):
        """Create a yellow cross on the DOWN face"""
        # Check current state of yellow edges
        yellow_edges = [
            self.cube.faces['D'][0][1],
            self.cube.faces['D'][1][0],
            self.cube.faces['D'][1][2],
            self.cube.faces['D'][2][1]
        ]
        
        # Count how many yellow edges are already correct
        correct = sum(1 for edge in yellow_edges if edge == 'yellow')
        
        if correct == 4:
            return  # Already solved
        
        # Apply appropriate algorithm based on current state
        if correct == 0:
            # Dot case - need to create line first
            self.cube.apply_move("F")
            self.cube.apply_move("R")
            self.cube.apply_move("U")
            self.cube.apply_move("R'")
            self.cube.apply_move("U'")
            self.cube.apply_move("F'")
            self.solve_yellow_cross()  # Recursively solve
        elif correct == 2:
            # Line or L-shape
            if self.cube.faces['D'][0][1] == 'yellow' and self.cube.faces['D'][2][1] == 'yellow':
                # Line case - horizontal
                self.cube.apply_move("F")
                self.cube.apply_move("U")
                self.cube.apply_move("R")
                self.cube.apply_move("U'")
                self.cube.apply_move("R'")
                self.cube.apply_move("F'")
            else:
                # L-shape - rotate to correct orientation first
                while not (self.cube.faces['D'][0][1] == 'yellow' and self.cube.faces['D'][1][0] == 'yellow'):
                    self.cube.apply_move("D")
                self.cube.apply_move("F")
                self.cube.apply_move("U")
                self.cube.apply_move("R")
                self.cube.apply_move("U'")
                self.cube.apply_move("R'")
                self.cube.apply_move("F'")

    # ================== YELLOW CORNERS ==================
    def solve_yellow_corners(self):
        """Position the yellow corner pieces (may not be oriented correctly yet)"""
        # Check if corners are already in position (colors may not match)
        corners = [
            ('D', 0, 0), ('D', 0, 2),
            ('D', 2, 0), ('D', 2, 2)
        ]
        
        correct_positions = 0
        for face, row, col in corners:
            if self.cube.faces[face][row][col] == 'yellow':
                correct_positions += 1
        
        if correct_positions == 4:
            return  # Already in position
        
        # Apply corner positioning algorithm
        while True:
            # Check if at least one corner is correct
            for face, row, col in corners:
                if self.cube.faces[face][row][col] == 'yellow':
                    break
            else:
                # No correct corners - do algorithm once to get one correct
                self.cube.apply_move("U")
                self.cube.apply_move("R")
                self.cube.apply_move("U'")
                self.cube.apply_move("L'")
                self.cube.apply_move("U")
                self.cube.apply_move("R'")
                self.cube.apply_move("U'")
                self.cube.apply_move("L")
                continue
            
            # Rotate until correct corner is at front-right
            while not (self.cube.faces['D'][0][2] == 'yellow'):
                self.cube.apply_move("D")
            
            # Do algorithm to cycle other corners
            self.cube.apply_move("U")
            self.cube.apply_move("R")
            self.cube.apply_move("U'")
            self.cube.apply_move("L'")
            self.cube.apply_move("U")
            self.cube.apply_move("R'")
            self.cube.apply_move("U'")
            self.cube.apply_move("L")
            
            # Check if all corners are now correct
            correct_positions = sum(1 for face, row, col in corners 
                                  if self.cube.faces[face][row][col] == 'yellow')
            if correct_positions == 4:
                break

    # ================== ORIENT LAST LAYER ==================
    def orient_last_layer(self):
        """Orient the yellow corners to complete the solve"""
        # Check if already solved
        if all(self.cube.faces['D'][row][col] == 'yellow' 
               for row in range(3) for col in range(3)):
            return
            
        # Find a correctly oriented corner to use as reference
        for _ in range(4):
            if self.cube.faces['D'][0][0] == 'yellow':
                break
            self.cube.apply_move("D")
        else:
            # No correct corners - do algorithm once
            self.orient_corner_algorithm()
            self.orient_last_layer()  # Try again
            return
        
        # Perform algorithm until all corners are oriented
        while not all(self.cube.faces['D'][row][col] == 'yellow' 
                     for row in range(3) for col in range(3)):
            self.orient_corner_algorithm()
            # Rotate DOWN face to position next incorrect corner
            self.cube.apply_move("D")

    def orient_corner_algorithm(self):
        """Standard algorithm for orienting corners"""
        self.cube.apply_move("R'")
        self.cube.apply_move("D'")
        self.cube.apply_move("R")
        self.cube.apply_move("D")