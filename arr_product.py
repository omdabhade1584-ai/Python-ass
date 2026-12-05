
def productExceptSelf(nums):

    n = len(nums)

    answer = [1] * n

    # Step 1: Calculate prefix products
    prefix = 1

    for i in range(n):
        answer[i] = prefix
        prefix = prefix * nums[i]

    # Step 2: Calculate suffix products
    suffix = 1

    for i in range(n - 1, -1, -1):
        answer[i] = answer[i] * suffix
        suffix = suffix * nums[i]

    return answer


# Main program
nums = [1, 2, 3, 4]

result = productExceptSelf(nums)

print("Input:", nums)
print("Output:", result)
