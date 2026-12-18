def Move(alive, posture, command, coords, matrix)
    match posture:
        case 'up':
            match command:
                case 'W':
                    coords[0] -= 2
                    if (matrix[coords[0]][coords[1]] == "o")
                        reset()
                        return
                    posture = "downNormala"
                case 'S':
                    coords[0] += 2
                    if (matrix[coords[0]][coords[1]] == "o")
                        alive = False
                    posture = "downNormala"
                case 'A':
                    coords[1] -= 2
                    if (matrix[coords[0]][coords[1]] == "o")
                        alive = False
                    posture = "downSegment"
                case 'D':
                    coords[1] += 2
                    if (matrix[coords[0]][coords[1]] == "o")
                        reset()
                        return
                    posture = "downSegment"
        case 'downNormala':
            match command:
                case 'W':
                    coords[0] -= 1
                    if (matrix[coords[0]][coords[1]] == "o")
                        reset()
                        return
                    posture = "up"
                case 'S':
                    coords[0] += 1
                    if (matrix[coords[0]][coords[1]] == "o")
                        reset()
                        return
                    posture = "up"
                case 'A':
                    coords[1] -= 1
                    coords[0] -= 1
                    if (matrix[coords[0]][coords[1]] == "o")
                        reset()
                        return
                    posture = "downNormala"
                case 'D':
                    coords[1] += 1
                    coords[0] += 0
                    if (matrix[coords[0]][coords[1]] == "o")
                        reset()
                        return
                    posture = "downNormala"
        case 'downSegment':
                match command:
                case 'W':
                    coords[0] += 1
                    if (matrix[coords[0]][coords[1]] == "o")
                        reset()
                        return
                    posture = "downSegment"
                case 'S':
                    coords[0] -= 1
                    if (matrix[coords[0]][coords[1]] == "o")
                        reset()
                        return
                    posture = "downSegment"
                case 'A':
                    coords[1] -= 2
                    if (matrix[coords[0]][coords[1]] == "o")
                        reset()
                        return
                    posture = "up"
                case 'D':
                    coords[1] += 2
                    if (matrix[coords[0]][coords[1]] == "o")
                        reset()
                        return
                    posture = "up"

def reset(coords, alive)
    alive = True
    coords = (0, 0)
    posture = "up"
    printf("You Lose! Wrong!")
    return

def win()
    printf("You win")

def main():
    int coords = (1, 1)

    matrix = [
    ['1', '1', '1', 'o', 'o', 'o', 'o', 'o', 'o', 'o'],
    ['1', '1', '1', '1', '1', '1', 'o', 'o', 'o', 'o'],
    ['1', '1', '1', '1', '1', '1', '1', '1', '1', 'o'],
    ['o', '1', '1', '1', '1', '1', '1', '1', '1', '1'],
    ['o', 'o', 'o', 'o', 'o', '1', '1', 'G', '1', '1'],
    ['o', 'o', 'o', 'o', 'o', 'o', '1', '1', '1', 'o']


]
