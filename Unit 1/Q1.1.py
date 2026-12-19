# NAME : RATI RAJ
# ERP ID : RU-25-11134
# UNIT : 01
# QUESTION NO : 1.1

while True:
    print("\n========== MAIN MENU ==========")
    print("1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome Check")
    print("3. GCD and LCM Calculation")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice (1-6): "))

    except ValueError:
        print("Invalid input! Please enter a numeric choice.")
        continue

    if choice == 1:
        # Prime Factors and Prime Check
        try:
            n = int(input("Enter a positive integer: "))

            if n <= 0:
                print("Please enter a positive number.")
                continue

            # Prime check
            if n == 1:
                print("1 is neither prime nor composite.")
            else:
                is_prime = True

                for i in range(2, n):
                    if n % i == 0:
                        is_prime = False
                        break

                if is_prime:
                    print(n, "is a Prime Number.")
                else:
                    print(n, "is not a Prime Number.")

            # Prime factors
            num = n
            i = 2
            print("Prime factors:", end=" ")

            while i <= num:
                if num % i == 0:
                    print(i, end=" ")
                    num = num // i
                else:
                    i += 1

            print()

        except ValueError:
            print("Invalid input! Enter an integer.")

    elif choice == 2:
        # Armstrong and Palindrome Check
        try:
            n = int(input("Enter a non-negative integer: "))

            if n < 0:
                print("Please enter a non-negative number.")
                continue

            # Armstrong check
            temp = n
            digits = len(str(n))
            total = 0

            while temp > 0:
                digit = temp % 10
                total += digit ** digits
                temp //= 10

            if total == n:
                print(n, "is an Armstrong Number.")
            else:
                print(n, "is not an Armstrong Number.")

            # Palindrome check
            original = str(n)

            if original == original[::-1]:
                print(n, "is a Palindrome.")
            else:
                print(n, "is not a Palindrome.")

        except ValueError:
            print("Invalid input! Enter an integer.")

    elif choice == 3:
        # GCD and LCM Calculation
        try:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))

            if a == 0 and b == 0:
                print("GCD and LCM are undefined for both numbers zero.")
                continue

            # GCD using Euclidean algorithm
            x = abs(a)
            y = abs(b)

            while y != 0:
                x, y = y, x % y

            gcd = x

            # LCM using arithmetic operators
            if a == 0 or b == 0:
                lcm = 0
            else:
                lcm = abs(a * b) // gcd

            print("GCD =", gcd)
            print("LCM =", lcm)

        except ValueError:
            print("Invalid input! Enter integers only.")

    elif choice == 4:
        # Numeric Pyramid Pattern
        try:
            rows = int(input("Enter number of rows: "))

            if rows <= 0:
                print("Enter a positive number of rows.")
                continue

            for i in range(1, rows + 1):

                # Print spaces
                for j in range(rows - i):
                    print(" ", end="")

                # Print numbers
                for k in range(1, i + 1):
                    print(k, end=" ")

                print()

        except ValueError:
            print("Invalid input! Enter an integer.")

    elif choice == 5:
        # Placeholder for future option
        pass

    elif choice == 6:
        print("Thank you! Program terminated.")
        break

    else:
        print("Invalid choice! Please select between 1 and 6.")
        continue