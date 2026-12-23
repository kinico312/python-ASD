def comb_sort(a):
    gap = len(a)
    swapped = True
    while gap > 1 or swapped:
        # постепенно уменьшаем расстояние
        gap = max(1, int(gap / 1.3))
        swapped = False
        for i in range(len(a) - gap):
            j = i + gap
            if a[i] > a[j]:
                a[i], a[j] = a[j], a[i]
                swapped = True
    return a


if __name__ == '__main__':
    a = list(map(int, input('Введите числа через пробел: ').split()))
    print('Результат:', *comb_sort(a))
