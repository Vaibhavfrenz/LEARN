def validPalindrome(s):
    q = ''.join(c.lower() for c in s if c.isalnum())
    l , r = 0 , len(q) -1

    while l < r:
        if q[l] != q[r]:
            return False
        l += 1
        r -= 1
    
    return True

