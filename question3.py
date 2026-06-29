def multiply_list(lst):
    result = 1
    for num in lst:
        result = result * num
    return result

numbers = list(map(int, input("Enter numbers separated by space: ").split()))

print("Product of all numbers:", multiply_list(numbers))