with open("input.txt") as file:

    lines=[]
    for line in file:
        line = line.strip()
        lines.append(line)

    treeTable=[]
    for i in lines:
        temp=[]
        for j,v in enumerate(i):
            if v == '#':
                temp.append(j)
        treeTable.append(temp)

    counter=0
    for i in range(len(treeTable)):
        for tree in range(len(treeTable[i])-1):
            for k in range(tree+1, len(treeTable[i])):
                d = treeTable[i][k] - treeTable[i][tree]
                if (i+d < len(treeTable)) and (treeTable[i][k] in treeTable[d+i]) and (treeTable[i][tree] in treeTable[d+i]) :
                    counter+=1 
    
    print(lines)
    print(treeTable)
    print(counter)
