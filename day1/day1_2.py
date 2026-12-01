with open("input.txt") as file:

    IDs = {}
    for line in file:
        line = line.strip()
        if line in IDs:
            IDs[line] += 1
        else:
            IDs[line] = 1

    top3 = {"top1": ("", float("inf")),"top2": ("", float("inf")),"top3": ("", float("inf"))}

    for k, v in IDs.items():
        if v < top3["top1"][1]:
            top3["top3"] = top3["top2"]
            top3["top2"] = top3["top1"]
            top3["top1"] = (k, v)

        elif v < top3["top2"][1]:
            top3["top3"] = top3["top2"]
            top3["top2"] = (k, v)

        elif v < top3["top3"][1]:
            top3["top3"] = (k, v)

    print(top3)
    print(int(top3["top1"][0])*int(top3["top2"][0])*int(top3["top3"][0]))