def merge_sort(a):
    if len(a) <= 1:
        return a
    middle = len(a) // 2
    left = merge_sort(a[:middle])
    right = merge_sort(a[middle:])

    # Сливаем две уже отсортированные половины
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


if __name__ == '__main__':
    numbers = list(map(int, input('Введите числа через пробел: ').split()))
    print('Результат:', *merge_sort(numbers))
