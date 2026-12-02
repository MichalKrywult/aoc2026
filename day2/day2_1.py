with open("input.txt") as file:

    line = file.readline().strip()
    moves = {}
    total=0

    for i in line:
        if i in moves:
            moves[i]+=1
        else:
            moves[i]=1
        total+=1

    pattern = "roygbv"
    optimalPattern = {"r":"rvbgyo","o":"orvbgy","y":"yorvbg","g":"gyorvb","b":"bgyorv","v":"vbgyor"}

    distance=0
    currentPosition="r"

    while(total>0):
        for i,v in enumerate(optimalPattern[currentPosition]):
            if v in moves and moves[v]!=0:
                if i==0:
                    distance+=6
                else:
                    distance+=6-i
                currentPosition=v
                moves[v] -= 1
                break
        total-=1

    print(distance)