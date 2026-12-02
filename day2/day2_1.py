with open("input.txt") as file:

    line = file.readline().strip()
    pattern = "roygbv"

    distance=0
    currentPosition=0

    for i in line:
        for j, v in enumerate(pattern):
            if i == v:
                move = (j - currentPosition) % 6

                if move == 0:
                    move = 6

                distance += move
                currentPosition = j
                break

    print(distance)