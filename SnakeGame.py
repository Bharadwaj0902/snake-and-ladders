"""Single-player console game with paired snakes and ladders."""
import random

FINISH = 100
sandl = {95: 5, 80: 20, 46: 21, 38: 26, 57: 25, 65: 15, 70: 18, 62: 9, 73: 24}


def issafe(sl, newpos):
    """Resolve just one move so a ladder never immediately sends you back."""
    if newpos in sl:
        print("you have been bitten by a snake")
        return sl[newpos]
    for top, foot in sl.items():
        if newpos == foot:
            print("you have stepped in ladder")
            return top
    return newpos


def printboard(sandl, pos):
    markers = {head: "[s]" for head in sandl}
    markers.update({foot: "[l]" for foot in sandl.values()})
    markers[pos] = "[p]"
    for start in range(99, 0, -10):
        print(" ".join(markers.get(square, "[ ]") for square in range(start, start - 10, -1)))


def rand():
    return random.randint(1, 6)


def play():
    position = 0
    print("[p] player   [s] snake   [l] ladder   |   Reach 100 to win")
    printboard(sandl, position)
    while position < FINISH:
        input("Press Enter to roll ")
        roll = rand()
        print("Roll:", roll)
        position = issafe(sandl, position + roll)
        print("Position:", position)
        if position < FINISH:
            printboard(sandl, position)
    print("congrats you won the game")
    return position


if __name__ == "__main__":
    pos = play()
