with open("input.txt") as file:

    lines=[]
    for line in file:
        line = line.strip()
        lines.append(line)

    treeTable=[]
    for i,k in enumerate(lines):
        for j,v in enumerate(k):
            if v == '#':
                treeTable.append((i,j))

    counter = 0
    for i in range (len(treeTable)-3):
        for j in range(i+1,len(treeTable)-2):
            for k in range(j+1, len(treeTable)-1):
                for l in range(k+1, len(treeTable)):
                    if treeTable[i][0]+treeTable[l][0] == treeTable[j][0]+treeTable[k][0] and  treeTable[i][1]+treeTable[l][1] == treeTable[j][1]+treeTable[k][1] and (treeTable[i][0] - treeTable[j][0])**2 + (treeTable[i][1] - treeTable[j][1])**2 == (treeTable[i][0] - treeTable[k][0])**2 + (treeTable[i][1]-treeTable[k][1])**2 and (treeTable[i][0] - treeTable[l][0])**2 + (treeTable[i][1] - treeTable[l][1])**2 == (treeTable[j][0] - treeTable[k][0])**2 + (treeTable[j][1]-treeTable[k][1])**2:
                        counter+=1
                        print(treeTable[i], treeTable[j],treeTable[k],treeTable[l])
    print(lines)
    print(treeTable)
    print(counter) 
    # DON"T TRY TO RUN THIS CODE
    # while the solution is techincally correct, the runtime takes forever due to O(n^4) complexity
