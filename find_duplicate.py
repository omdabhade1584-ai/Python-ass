
def findDuplicate(nums):

    # Initialize two pointers
    slow = nums[0]
    fast = nums[0]

    # Step 1: Find the intersection point
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]

        if slow == fast:
            break

    # Step 2: Find the entrance of the cycle
    slow = nums[0]

    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]

    return slow


# Main program
nums = [1, 3, 4, 2, 2]

result = findDuplicate(nums)

print("Duplicate number:", result)
