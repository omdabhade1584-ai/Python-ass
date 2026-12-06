
# Program: Maximum Subarray Sum

# Step 1: Define a function
def maxSubArray(nums):

    # Step 2: Initialize variables
    current_sum = nums[0]
    max_sum = nums[0]

    # Step 3: Traverse the array
    for i in range(1, len(nums)):

        # Step 4: Calculate current maximum sum
        current_sum = max(nums[i], current_sum + nums[i])

        # Step 5: Update maximum sum
        max_sum = max(max_sum, current_sum)

    # Step 6: Return result
    return max_sum


# Step 7: Take input from user
nums = list(map(int, input("Enter array elements separated by spaces: ").split()))

# Step 8: Display result
result = maxSubArray(nums)

print("Maximum Subarray Sum:", result)
