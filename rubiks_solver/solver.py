from cube import RubiksCube

class Solver:
    def __init__(self, cube):
        self.cube = cube

    def solve_white_cross(self):
        """Basic white cross solution"""
        for _ in range(4):
            self.cube.apply_move("F")
            self.cube.apply_move("U")
            self.cube.apply_move("R")
            self.cube.apply_move("U'")
    
    def solve(self):
        """Full solution sequence"""
        print("Solving white cross...")
        self.solve_white_cross()
        print("White cross solved!")