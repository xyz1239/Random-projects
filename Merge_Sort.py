def mergesort(array: list[int], l: int, r: int) -> None:
    if l < r:
        m = l + (r - l) // 2  # finds midpoint of the array
        mergesort(array, l, m)  # takes left side of the array
        mergesort(array, m + 1, r)  # takes right side of the array
        merge(array, l, m, r)  # merges array back together


def merge(array: list[int], l: int, m: int, r: int) -> None:
    n1 = m - l + 1  # finds size of left sub array
    n2 = r - m  # finds size of right sub array

    L = [0] * n1
    R = [0] * n2

    for i in range(
        n1
    ):  # initialises variables i, j, k for left array, right array and merged array indices
        L[i] = array[l + i]
    for j in range(n2):
        R[j] = array[m + 1 + j]

    i = j = 0
    k = l

    while i < n1 and j < n2:  # compares L[i] and R[j], placing the smaller into arr[k]
        if L[i] <= R[j]:
            array[k] = L[i]
            i += 1
        else:
            array[k] = R[j]
            j += 1
        k += 1

    while i < n1:
        array[k] = L[i]
        i += 1
        k += 1
    while j < n2:
        array[k] = R[j]
        j += 1
        k += 1


array = [42, 7, 19, 73, 15, 88, 34, 2, 56, 91, 28, 63, 5, 47, 30, 12, 79, 24, 60, 1]

print("Given array is:", array)

mergesort(array, 0, len(array) - 1)
print("Sorted array is:", array)
