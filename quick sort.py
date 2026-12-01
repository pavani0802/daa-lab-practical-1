def quick_sort(arr, low, high):
    if low < high:
        pivot = partition(arr, low, high)

        quick_sort(arr, low, pivot - 1)
        quick_sort(arr, pivot + 1, high)


def partition(arr, low, high):
    pivot = arr[high]      
    i = low - 1

    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

size = int(input("Enter the number of elements: "))

arr = []

print("Enter the elements:")
for i in range(size):
    num = int(input())
    arr.append(num)

quick_sort(arr, 0, len(arr) - 1)

print("Sorted array:", arr)