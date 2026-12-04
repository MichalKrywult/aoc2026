with open("input.txt") as file:

    total = 0
    for line in file:
        line = line.strip()
        for i in range(1, len(line) + 1):
            pattern = ['?'] * i
            correct = True
            for j, char in enumerate(line):
                position = j % i
                if char == '?':
                    continue
                if pattern[position] == '?':
                    pattern[position] = char
                elif pattern[position] != char:
                    correct = False
                    break
            if correct:
                total += i
                break
    print(total)