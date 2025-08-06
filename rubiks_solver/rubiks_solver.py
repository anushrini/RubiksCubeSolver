# rubiks_solver.py
import copy
import random

# Cube colors: W = white, Y = yellow, G = green, B = blue, O = orange, R = red
def init_cube():
    return {
        'U': ['W'] * 9,
        'D': ['Y'] * 9,
        'F': ['G'] * 9,
        'B': ['B'] * 9,
        'L': ['O'] * 9,
        'R': ['R'] * 9
    }

def rotate_face_cw(face):
    return [face[6], face[3], face[0],
            face[7], face[4], face[1],
            face[8], face[5], face[2]]

def rotate_face_ccw(face):
    return [face[2], face[5], face[8],
            face[1], face[4], face[7],
            face[0], face[3], face[6]]

# Cube Move Functions
def move_U(cube):
    cube['U'] = rotate_face_cw(cube['U'])
    F, R, B, L = cube['F'], cube['R'], cube['B'], cube['L']
    F[0:3], R[0:3], B[0:3], L[0:3] = R[0:3], B[0:3], L[0:3], F[0:3]

def move_D(cube):
    cube['D'] = rotate_face_cw(cube['D'])
    F, R, B, L = cube['F'], cube['R'], cube['B'], cube['L']
    F[6:9], R[6:9], B[6:9], L[6:9] = L[6:9], F[6:9], R[6:9], B[6:9]

def move_F(cube):
    cube['F'] = rotate_face_cw(cube['F'])
    U, R, D, L = cube['U'], cube['R'], cube['D'], cube['L']
    temp = [U[6], U[7], U[8]]
    U[6], U[7], U[8] = L[8], L[5], L[2]
    L[2], L[5], L[8] = D[2], D[1], D[0]
    D[0], D[1], D[2] = R[6], R[3], R[0]
    R[0], R[3], R[6] = temp

def move_B(cube):
    cube['B'] = rotate_face_cw(cube['B'])
    U, R, D, L = cube['U'], cube['R'], cube['D'], cube['L']
    temp = [U[0], U[1], U[2]]
    U[0], U[1], U[2] = R[2], R[5], R[8]
    R[2], R[5], R[8] = D[8], D[7], D[6]
    D[6], D[7], D[8] = L[6], L[3], L[0]
    L[0], L[3], L[6] = temp

def move_L(cube):
    cube['L'] = rotate_face_cw(cube['L'])
    U, F, D, B = cube['U'], cube['F'], cube['D'], cube['B']
    temp = [U[0], U[3], U[6]]
    U[0], U[3], U[6] = B[8], B[5], B[2]
    B[2], B[5], B[8] = D[0], D[3], D[6]
    D[0], D[3], D[6] = F[0], F[3], F[6]
    F[0], F[3], F[6] = temp

def move_R(cube):
    cube['R'] = rotate_face_cw(cube['R'])
    U, F, D, B = cube['U'], cube['F'], cube['D'], cube['B']
    temp = [U[2], U[5], U[8]]
    U[2], U[5], U[8] = F[2], F[5], F[8]
    F[2], F[5], F[8] = D[2], D[5], D[8]
    D[2], D[5], D[8] = B[6], B[3], B[0]
    B[0], B[3], B[6] = temp

def scramble(cube, steps=10):
    moves = [move_U, move_D, move_F, move_B, move_L, move_R]
    move_names = ['U', 'D', 'F', 'B', 'L', 'R']
    sequence = []
    for _ in range(steps):
        idx = random.randint(0, 5)
        moves[idx](cube)
        sequence.append(move_names[idx])
    return sequence

def print_face(face):
    return f"{face[0:3]}\n{face[3:6]}\n{face[6:9]}"

def print_cube(cube):
    print("Cube State:")
    for face in ['U', 'F', 'R', 'B', 'L', 'D']:
        print(f"{face}:\n{print_face(cube[face])}\n")

def simple_solver(scramble_seq):
    reverse_map = {'U': "U'", 'D': "D'", 'F': "F'", 'B': "B'", 'L': "L'", 'R': "R'"}
    return [reverse_map[m] for m in reversed(scramble_seq)]

# Main Demo
if __name__ == "__main__":
    cube = init_cube()
    print("Initial Cube:")
    print_cube(cube)

    scramble_seq = scramble(cube, 10)
    print(f"Scrambled with moves: {' '.join(scramble_seq)}\n")
    print_cube(cube)

    solution = simple_solver(scramble_seq)
    print(f"Reversing to solve: {' '.join(solution)}")
