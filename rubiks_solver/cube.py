from collections import Counter

class RubiksCube:
    def __init__(self):
        self.faces = {
            'U': [['white']*3 for _ in range(3)],  # Up
            'D': [['yellow']*3 for _ in range(3)], # Down
            'F': [['red']*3 for _ in range(3)],    # Front
            'B': [['orange']*3 for _ in range(3)], # Back
            'L': [['green']*3 for _ in range(3)],  # Left
            'R': [['blue']*3 for _ in range(3)]    # Right
        }
        self.move_history = []

    def rotate_face(self, face):
        """Rotate a face 90° clockwise and update adjacent edges"""
        # Rotate the face itself
        self.faces[face] = [list(row) for row in zip(*self.faces[face][::-1])]
        
        # Update adjacent edges
        if face == 'U':
            # Rotate top layer (affects F, R, B, L)
            temp = self.faces['F'][0].copy()
            self.faces['F'][0] = self.faces['R'][0]
            self.faces['R'][0] = self.faces['B'][0]
            self.faces['B'][0] = self.faces['L'][0]
            self.faces['L'][0] = temp
            
        elif face == 'D':
            # Rotate bottom layer (affects F, L, B, R)
            temp = self.faces['F'][2].copy()
            self.faces['F'][2] = self.faces['L'][2]
            self.faces['L'][2] = self.faces['B'][2]
            self.faces['B'][2] = self.faces['R'][2]
            self.faces['R'][2] = temp
            
        elif face == 'F':
            # Rotate front layer (affects U, R, D, L)
            temp = [row[2] for row in self.faces['U']]
            for i in range(3):
                self.faces['U'][i][2] = self.faces['L'][2-i][2]
                self.faces['L'][2-i][2] = self.faces['D'][i][0]
                self.faces['D'][i][0] = self.faces['R'][i][0]
                self.faces['R'][i][0] = temp[i]
                
        elif face == 'B':
            # Rotate back layer (affects U, L, D, R)
            temp = [row[0] for row in self.faces['U']]
            for i in range(3):
                self.faces['U'][i][0] = self.faces['R'][i][2]
                self.faces['R'][i][2] = self.faces['D'][2-i][2]
                self.faces['D'][2-i][2] = self.faces['L'][i][0]
                self.faces['L'][i][0] = temp[i]
                
        elif face == 'L':
            # Rotate left layer (affects U, F, D, B)
            temp = [row[0] for row in self.faces['U']]
            for i in range(3):
                self.faces['U'][i][0] = self.faces['B'][2-i][2]
                self.faces['B'][2-i][2] = self.faces['D'][i][0]
                self.faces['D'][i][0] = self.faces['F'][i][0]
                self.faces['F'][i][0] = temp[i]
                
        elif face == 'R':
            # Rotate right layer (affects U, B, D, F)
            temp = [row[2] for row in self.faces['U']]
            for i in range(3):
                self.faces['U'][i][2] = self.faces['F'][i][2]
                self.faces['F'][i][2] = self.faces['D'][i][2]
                self.faces['D'][i][2] = self.faces['B'][2-i][0]
                self.faces['B'][2-i][0] = temp[i]
        
        self.move_history.append(face)

    def apply_move(self, move):
        """Handle moves like U, F', R2"""
        face = move[0]
        turns = 1
        if len(move) > 1:
            if move[1] == "'": turns = 3  # Counter-clockwise
            elif move[1] == "2": turns = 2  # Double turn
        for _ in range(turns):
            self.rotate_face(face)

    def validate_colors(self):
        """Ensure all 6 colors are present exactly 9 times"""
        all_stickers = [color for face in self.faces.values() for row in face for color in row]
        assert Counter(all_stickers) == {
            'white':9, 'yellow':9, 
            'red':9, 'orange':9, 
            'green':9, 'blue':9
        }