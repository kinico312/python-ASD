def quick_sort(a):
    if len(a) <= 1:
        return a
    pivot = a[len(a) // 2]
    # Делим числа относительно опорного элемента
    left = [x for x in a if x < pivot]
    middle = [x for x in a if x == pivot]
    right = [x for x in a if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


if __name__ == '__main__':
    numbers = list(map(int, input('Введите числа через пробел: ').split()))
    print('Результат:', *quick_sort(numbers))
