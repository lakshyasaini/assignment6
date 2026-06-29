def check_range(num):
    if 10 <= num <= 50:
        print(num, "is within the range.")
    else:
        print(num, "is outside the range.")

number = int(input("Enter a number: "))

check_range(number)