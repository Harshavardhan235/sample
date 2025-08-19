def find_mid_range(numbers):
    if not numbers:
        raise ValueError("List is empty")
    minimum = min(numbers)
    maximum = max(numbers)
    mid_range = (minimum + maximum) / 2
    return mid_range

if __name__ == "__main__":
    nums = [10, 25, 37, 42, 56, 73, 88]
    result = find_mid_range(nums)
    print(f"The mid-range of {nums} is {result}")