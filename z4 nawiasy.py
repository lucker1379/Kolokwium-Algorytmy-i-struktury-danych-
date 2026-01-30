def SprawdźNawiasy(napis):
    stack = []

    openers = {
        '(': ')',
        '„': '”',
        '»': '«'
    }

    closers = {
        ')': '(',
        '”': '„',
        '«': '»'
    }

    for ch in napis:
        if ch in openers:
            stack.append(ch)
        elif ch in closers:
            if len(stack) == 0:
                return False
            if stack[-1] != closers[ch]:
                return False
            stack.pop()

    if len(stack) != 0:
        return False

    return True

    print(SprawdźNawiasy("»(„x«)"))      # False
