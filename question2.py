def distinct_list(lst):
    new_list = []
    for item in lst:
        if item not in new_list:
            new_list.append(item)
    return new_list

numbers = list(map(int, input("Enter numbers separated by space: ").split()))

print("List with distinct elements:", distinct_list(numbers))