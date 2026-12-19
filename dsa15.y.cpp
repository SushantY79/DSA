# Binary Search - O(log n) time and O(1) extra space
def binary_search(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = left + (right - left) // 2

        if nums[mid] == target:
            return mid

        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


nums = [2, 5, 8, 12, 16, 23, 38, 56]
target = 23

result = binary_search(nums, target)

if result == -1:
    print("Element not found")
else:
    print(f"Element found at index {result}")
