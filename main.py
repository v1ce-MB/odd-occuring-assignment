def find_odd_occurrence(nums):
    result = 0
    for num in nums:
        result ^= num 
    return result

input_sequence = input("Enter numbers separated by spaces: ")
nums = list(map(int, input_sequence.strip().split()))

odd_number = find_odd_occurrence(nums)
print(f"The number that occurs an odd number of times is: {odd_number}")