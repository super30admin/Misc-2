def sumOfSubsetProducts(arr):
    result = 1

    # Each element can either be included or excluded from a subset
    for num in arr:
        result *= (1 + num)

    # Remove the empty subset, whose product is 1
    return result - 1


# Explanation:
# I don't need to generate every possible subset because that would take too much time.
# For each number, I have two choices: include it or leave it out.
# If I include a number, its contribution is that number; if I leave it out, its contribution is 1.
# So I multiply (1 + num) for every element to get the sum of all subset products, including the empty subset.
# Finally, I subtract 1 because the question does not count the empty subset.

# Time Complexity: O(n) - I go through the array only once.
# Space Complexity: O(1) - I only use one variable to store the result.