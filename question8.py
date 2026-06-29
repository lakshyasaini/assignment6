def is_prime(num):
    if num <= 1:
        print(num, "is not a Prime number.")
        return

    for i in range(2, num):
        if num % i == 0:
            print(num, "is not a Prime number.")
            return

    print(num, "is a Prime number.")
number = int(input("Enter a number: "))

is_prime(number)