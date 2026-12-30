if __name__ == '__main__':
    N = int(input())
    L=[]
    for i in range(N):
        p= input().split()
        
        if p[0]=="insert":
            L.insert(int(p[1]),int(p[2]))
        elif p[0] == "print":
            print(L)
        elif p[0]=="remove":
            L.remove(int(p[1]))
        elif p[0]=="append":
            L.append(int (p[1]))
        elif p[0]=="sort":
            L.sort()
        elif p[0]=="pop":
            L.pop()
        elif p[0]=="reverse":
            L.reverse()
        
