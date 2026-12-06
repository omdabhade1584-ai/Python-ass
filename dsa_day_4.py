
# Program: Find Minimum in Rotated Sorted Array

# Step 1: Define a function
def findMin(nums):

    # Step 2: Initialize pointers
    left = 0
    right = len(nums) - 1

    # Step 3: Apply Binary Search
    while left < right:

        # Step 4: Find middle index
        mid = (left + right) // 2

        # Step 5: Check middle element
        if nums[mid] > nums[right]:

            # Minimum is on the right side
            left = mid + 1

        else:

            # Minimum is at mid or on the left side
            right = mid

    # Step 6: Return minimum element
    return nums[left]


# Step 7: Take input from user
nums = list(map(int, input("Enter array elements: ").split()))

# Step 8: Call function
result = findMin(nums)

# Step 9: Display output
print("Minimum element:", result)
