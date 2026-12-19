START = [(1, 1), (1, 1)]

LEVEL_1 = [
    ['1', '1', '1', 'o', 'o', 'o', 'o', 'o', 'o', 'o'],
    ['1', '1', '1', '1', '1', '1', 'o', 'o', 'o', 'o'],
    ['1', '1', '1', '1', '1', '1', '1', '1', '1', 'o'],
    ['o', '1', '1', '1', '1', '1', '1', '1', '1', '1'],
    ['o', 'o', 'o', 'o', 'o', '1', '1', 'G', '1', '1'],
    ['o', 'o', 'o', 'o', 'o', 'o', '1', '1', '1', 'o'],
]


def roll(posture, command, coords):
    (x1, y1), (x2, y2) = coords

    match posture:
        case "up":
            match command:
                case "W":
                    x1 -= 1; x2 -= 2; posture = "downNormala"
                case "S":
                    x1 += 1; x2 += 2; posture = "downNormala"
                case "A":
                    y1 -= 1; y2 -= 2; posture = "downSegment"
                case "D":
                    y1 += 1; y2 += 2; posture = "downSegment"

        case "downNormala":
            top_x, bot_x = min(x1, x2), max(x1, x2)
            match command:
                case "W":
                    x1 = x2 = top_x - 1; posture = "up"
                case "S":
                    x1 = x2 = bot_x + 1; posture = "up"
                case "A":
                    y1 -= 1; y2 -= 1
                case "D":
                    y1 += 1; y2 += 1

        case "downSegment":
            left_y, right_y = min(y1, y2), max(y1, y2)
            match command:
                case "W":
                    x1 -= 1; x2 -= 1
                case "S":
                    x1 += 1; x2 += 1
                case "A":
                    y1 = y2 = left_y - 1; posture = "up"
                case "D":
                    y1 = y2 = right_y + 1; posture = "up"

    return [(x1, y1), (x2, y2)], posture


def on_board(coords, matrix):
    rows, cols = len(matrix), len(matrix[0])
    for x, y in coords:
        if not (0 <= x < rows and 0 <= y < cols) or matrix[x][y] == "o":
            return False
    return True


def is_win(coords, matrix):
    (x1, y1), (x2, y2) = coords
    return matrix[x1][y1] == 'G' and matrix[x2][y2] == 'G'


def reset():
    print("You Lose! Wrong!")
    return list(START), "up"


def Move(posture, command, matrix, coords):
    coords, posture = roll(posture, command, coords)
    if not on_board(coords, matrix):
        return reset()
    return coords, posture


def win(coords, matrix):
    if is_win(coords, matrix):
        print("You win")
        return 0
    return -1


def main():
    coords, posture = list(START), "up"
    matrix = LEVEL_1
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


if __name__ == "__main__":
    main()