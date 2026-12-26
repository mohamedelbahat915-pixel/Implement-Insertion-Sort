def insertion_sort(arr):
    comparisons = 0
    shifts = 0

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0:
            comparisons += 1

            if arr[j] > key:
                arr[j + 1] = arr[j]
                shifts += 1
                j -= 1
            else:
                break

        arr[j + 1] = key

    return arr, comparisons, shifts


# Test the algorithm
numbers = [5, 2, 4, 6, 1, 3]

sorted_numbers, comparisons, shifts = insertion_sort(numbers)

print("Sorted Array:", sorted_numbers)
print("Number of Comparisons:", comparisons)
print("Number of Shifts:", shifts)
