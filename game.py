def reset():
    print("You Lose! Wrong!")
    return [(1, 1), (1, 1)], "up"

def Move(posture, command, matrix, coords):
    (x1, y1), (x2, y2) = coords

    match posture:
        case "up":
            match command:
                case "W":
                    x1 -= 1
                    x2 -= 2
                    posture = "downNormala"
                case "S":
                    x1 += 1
                    x2 += 2
                    posture = "downNormala"
                case "A":
                    y1 -= 1
                    y2 -= 2
                    posture = "downSegment"
                case "D":
                    y1 += 1
                    y2 += 2
                    posture = "downSegment"

        case "downNormala":
            top_x, bot_x = min(x1, x2), max(x1, x2)
            match command:
                case "W":
                    x1 = x2 = top_x - 1
                    posture = "up"
                case "S":
                    x1 = x2 = bot_x + 1
                    posture = "up"
                case "A":
                    y1 -= 1
                    y2 -= 1
                case "D":
                    y1 += 1
                    y2 += 1

        case "downSegment":
            left_y, right_y = min(y1, y2), max(y1, y2)
            match command:
                case "W":
                    x1 -= 1
                    x2 -= 1
                case "S":
                    x1 += 1
                    x2 += 1
                case "A":
                    y1 = y2 = left_y - 1
                    posture = "up"
                case "D":
                    y1 = y2 = right_y + 1
                    posture = "up"

    rows, cols = len(matrix), len(matrix[0])
    if (
        not (0 <= x1 < rows and 0 <= y1 < cols)
        or not (0 <= x2 < rows and 0 <= y2 < cols)
        or matrix[x1][y1] == "o"
        or matrix[x2][y2] == "o"
    ):
        return reset()

    return [(x1, y1), (x2, y2)], posture


def win(coords, matrix):
    (x1, y1), (x2, y2) = coords
    if matrix[x1][y1] == 'G' and matrix[x2][y2] == 'G':
        print("You win")
        return 0
    return -1


def main():
    coords = [(1, 1), (1, 1)]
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
        command = input("Enter the command: ").upper()

        if command == "Q":
            print("Exiting the program...")
            break
        elif command in ("W", "A", "S", "D"):
            coords, posture = Move(posture, command, matrix, coords)
            if win(coords, matrix) == 0:
                break


main()
