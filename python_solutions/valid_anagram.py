def validAnagram(s,t):
    return set(s) == set(t)


def validAnagramUsingForLoop(s,t):
    if len(s) != len(t):
        return False
    
    for i in range(len(s)):
        if s[i] != t[i]:
            return False
    
    return True
            

