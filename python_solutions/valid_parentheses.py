def validParentheses(s):

    if len(s) % 2 != 0:
        return False

    hash = { ')': '(', '}': '{', ']': '[' }
    seen = []

    for paren in s:
        if paren in hash:
            if seen:
                top = seen.pop()
                if hash[paren] != top:
                    return False
            else:
                return False
        else:
            seen.append(paren)
    return len(seen) == 0


