def insertion_sort(a):
    for i in range(1, len(a)):
        x = a[i]
        j = i - 1
        # сдвигаем большие элементы вправо
        while j >= 0 and a[j] > x:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = x
    return a


if __name__ == '__main__':
    a = list(map(int, input('Введите числа через пробел: ').split()))
    print('Результат:', *insertion_sort(a))
