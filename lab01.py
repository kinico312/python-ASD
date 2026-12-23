def check(s):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for c in s:
        if c in '([{':
            stack.append(c)
        elif c in pairs:
            # последняя открытая скобка должна совпасть
            if not stack or stack.pop() != pairs[c]:
                return False
        else:
            return False
    return not stack


if __name__ == '__main__':
    s = input('Введите строку: ')
    if check(s):
        print('Строка существует')
    else:
        print('Строка не существует')
