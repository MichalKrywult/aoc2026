def apply(s, b):
    if b == "oct":
        return oct(int(s))[2:]

    if b == "bksp":
        return s[:-1] or "0"

    if b.startswith("*"):
        return str(int(s) * int(b[1:]))

    if b.startswith("/"):
        return str(int(s) // int(b[1:]))

    if "->" in b:
        a, c = b.split("->")
        return s.replace(a, c)

    if s != "0":
        return s + b 
    else:
        return b

with open("input.txt") as f:
    buttons=[]
    for line in f:
        line = line.strip()
        buttons.append(line)

    states = {"0"}
    all_states = {"0"}

    for _ in range(3):
        new_states = set()

        for s in states:
            for b in buttons:
                new_states.add(apply(s, b))

        states = new_states
        all_states.update(states)

    print(sum(map(int, all_states)))