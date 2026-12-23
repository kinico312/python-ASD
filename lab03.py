def find_numbers(x):
    result = []
    for n in range(1, x + 1):
        m = n
        # убираем все множители 3, 5 и 7
        for p in (3, 5, 7):
            while m % p == 0:
                m //= p
        if m == 1:
            result.append(n)
    return result


if __name__ == '__main__':
    x = int(input('Введите x: '))
    print('Числа:', *find_numbers(x))
