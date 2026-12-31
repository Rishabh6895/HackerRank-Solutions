def swap_case(s):
    p=[]
    for i in range(len(s)):
        if(s[i].isupper()):
            p.append(s[i].lower())
        elif(s[i].islower()):
            p.append(s[i].upper())
        else:
            p.append(s[i])
    ans = "".join(p)       
    return ans

