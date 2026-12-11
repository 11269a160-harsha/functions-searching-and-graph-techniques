def linear_search(arr, key):
        if arr[i] == key:
            return i
return -1


def binary_search(arr, key):
    low, high = 0, len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif key < arr[mid]:
            high = mid - 1
        else:
            low = mid + 1
 return -1


data = [11, 22, 25, 34, 45, 56, 67, 78, 89]

print("Array:", data)

key = int(input("Enter key: "))

li = linear_search(data, key)
print("Linear Search:", f"Found at index {li}" if li != -1 else "Not Found")

bi = binary_search(data, key)
print("Binary Search:", f"Found at index {bi}" if bi != -1 else "Not Found")
