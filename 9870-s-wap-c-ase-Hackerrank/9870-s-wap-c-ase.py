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



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna