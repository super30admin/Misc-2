def sparseSearch(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        # If the middle is empty, move left until we find a non-empty string
        if arr[mid] == "":
            temp = mid

            while temp <= right and arr[temp] == "":
                temp += 1

            # If there is no non-empty string on the right side
            if temp > right:
                right = mid - 1
                continue

            mid = temp

        # Check if the current string matches the target
        if arr[mid] == target:
            return mid

        # Move right if the current string comes before the target
        elif arr[mid] < target:
            left = mid + 1

        # Otherwise, search in the left half
        else:
            right = mid - 1

    return -1


# Explanation:
# I use binary search because the array is already sorted.
# First, I find the middle element to decide which half to search.
# If the middle contains an empty string, I move right to find a valid string.
# If the current string is smaller than the target, I search the right half.
# If it is greater, I search the left half; if no match is found, I return -1.

# Time Complexity: O(n) worst case - Empty strings may force us to scan many positions.
# Space Complexity: O(1) - I only use a few variables.