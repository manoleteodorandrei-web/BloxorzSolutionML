def Move(alive, posture, command, matrix, coords):
    x, y = coords

    match posture:
        case "up":
            match command:
                case "W":

                    x -= 2
                    if (matrix[x][y] == "o"):
                        reset()
                        return (0, 0)
                    posture = "downNormala"
                    return (x, y)

                case "S":

                    x += 2
                    if (matrix[x][y] == "o"):
                        reset()
                        return(0, 0)
                    posture = "downNormala"
                    return (x, y)

                case "A":
                    y -= 2
                    if (matrix[x][y] == "o"):
                        reset()
                        return (0, 0)
                    posture = "downSegment"
                    return (x, y)

                case "D":
                    y += 2
                    if (matrix[x][y] == "o"):
                        reset()
                        return
                    posture = "downSegment"
                    return (x, y)

        case "downNormala":
            match command:

                case "W":
                    x -= 1
                    if (matrix[x][y] == "o"):
                        reset()
                        return
                    posture = "up"
                    return (x, y)

                case "S":
                    x += 1
                    if (matrix[x][y] == "o"):
                        reset()
                        return
                    posture = "up"
                    return (x, y)

                case "A":
                    y -= 1
                    x -= 1
                    if (matrix[x][y] == "o"):
                        reset()
                        return
                    posture = "downNormala"
                    return (x,y)

                case "D":
                    y += 1
                    x += 1
                    if (matrix[x][y] == "o"):
                        reset()
                        return
                    posture = "downNormala"
                    return (x, y)

        case 'downSegment':
                match command:
                    case "W":

                        x += 1
                        if (matrix[x][y] == "o"):
                            reset()
                            return
                        posture = "downSegment"
                        return (x, y)

                    case "S":

                        x -= 1
                        if (matrix[x][y] == "o"):
                            reset()
                            return
                        posture = "downSegment"
                        return (x, y)

                    case "A":
                        y -= 2
                        if (matrix[x][y] == "o"):
                            reset()
                            return
                        posture = "up"
                        return (x, y)
                    case "D":
                        y += 2
                        if (matrix[x][y] == "o"):
                            reset()
                            return
                        posture = "up"
                        return (x, y)

def reset(coords, alive):
    alive = True
    posture = "up"
    print("You Lose! Wrong!")
    return

def win(coords, matrix):
    if matrix[coords[0]][coords[1]] == 'G':
        print("You win")
        return 0
    else:
        return -1


def main():
    coords = (1, 1)
    alive = True
    posture = "up"

    matrix = [
    ['1', '1', '1', 'o', 'o', 'o', 'o', 'o', 'o', 'o'],
    ['1', '1', '1', '1', '1', '1', 'o', 'o', 'o', 'o'],
    ['1', '1', '1', '1', '1', '1', '1', '1', '1', 'o'],
    ['o', '1', '1', '1', '1', '1', '1', '1', '1', '1'],
    ['o', 'o', 'o', 'o', 'o', '1', '1', 'G', '1', '1'],
    ['o', 'o', 'o', 'o', 'o', 'o', '1', '1', '1', 'o']
]
    print("Start game I guess...\n")

    while True:
        command = input("Enter the command: ")

        if command == "q":
            print("Exiting the program...")
            break
        elif command == "W" or command == "A" or command == "S" or command == "D":
            coords = Move(alive, posture, command, matrix, coords)
            if win(coords, matrix) == 0:
                break 
main()
