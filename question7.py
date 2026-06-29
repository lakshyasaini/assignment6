def print_even(numbers):
    print("Even numbers are:")
    for num in numbers:
        if num % 2 == 0:
            print(num)

lst = list(map(int, input("Enter numbers separated by space: ").split()))

print_even(lst)