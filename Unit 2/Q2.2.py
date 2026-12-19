# NAME : RATI RAJ
# ERP ID : RU-25-11134
# UNIT : 02
# QUESTION NO : 2.2

# MENU-DRIVEN PYTHON UTILITY PROGRAM

# Global variable to track total operations
total_operations = 0


# Function to update global operation count
def track_operation():
    global total_operations
    total_operations += 1


# ==========================================
# PART A: RECURSIVE FUNCTIONS
# ==========================================

# 1. Recursive Fibonacci
def fibonacci(n):

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


def fibonacci_sequence(n):

    if n <= 0:
        print("Enter a positive number.")
        return

    print("Fibonacci Sequence:")

    for i in range(n):
        print(fibonacci(i), end=" ")

    print()
    track_operation()


# 2. Recursive Factorial
def factorial(n):

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


def factorial_operation(n):

    if n < 0:
        print("Factorial is not defined for negative numbers.")
        return

    print("Factorial of", n, "=", factorial(n))
    track_operation()


# 3. Recursive List Sum
def recursive_sum(numbers):

    if len(numbers) == 0:
        return 0

    return numbers[0] + recursive_sum(numbers[1:])


def list_sum_operation():

    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    result = recursive_sum(numbers)

    print("List:", numbers)
    print("Sum =", result)

    track_operation()


# 4. Recursive Binary Search
def binary_search(arr, low, high, target):

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid

    elif target < arr[mid]:
        return binary_search(arr, low, mid - 1, target)

    else:
        return binary_search(arr, mid + 1, high, target)


def binary_search_operation():

    arr = list(map(int, input("Enter sorted numbers: ").split()))

    if not arr:
        print("List cannot be empty.")
        return

    if any(arr[i] > arr[i + 1] for i in range(len(arr) - 1)):
        print("Please enter numbers in sorted order.")
        return

    target = int(input("Enter number to search: "))

    result = binary_search(arr, 0, len(arr) - 1, target)

    if result == -1:
        print("Element not found.")
    else:
        print("Element found at index:", result)

    track_operation()


# ==========================================
# PART B: FUNCTIONS AND SCOPE
# ==========================================

# 1. Default Arguments
def greet(name="Student"):

    print("Hello,", name)
    track_operation()


# 2. Keyword Arguments
def student_details(name, course, semester):

    print("\nStudent Details")
    print("Name:", name)
    print("Course:", course)
    print("Semester:", semester)

    track_operation()


# 3. Local vs Global Scope
def scope_demo():

    local_operations = 0

    global total_operations

    local_operations += 1
    total_operations += 1

    print("Local operations:", local_operations)
    print("Global operations:", total_operations)


def show_operations():

    print("Total operations executed:", total_operations)


# ==========================================
# PART C: DATA TRANSFORMATION PIPELINE
# ==========================================

def data_transformation():

    numbers = list(map(
        float,
        input("Enter numbers separated by spaces: ").split()
    ))

    print("\nOriginal List:", numbers)

    # Step 1: Remove negative numbers
    clean_data = list(filter(
        lambda x: x >= 0,
        numbers
    ))

    print("After removing negatives:", clean_data)

    # Step 2: Extract even numbers
    even_numbers = list(filter(
        lambda x: x % 2 == 0,
        clean_data
    ))

    print("Even Numbers:", even_numbers)

    # Step 3: Apply 10% discount
    discounted_data = list(map(
        lambda x: round(x * 0.90, 2),
        clean_data
    ))

    print("After 10% Discount:", discounted_data)

    # Step 4: Calculate squares
    squared_data = list(map(
        lambda x: x ** 2,
        even_numbers
    ))

    print("Squares of Even Numbers:", squared_data)

    track_operation()


# ==========================================
# MAIN MENU
# ==========================================

while True:

    print("\n========== PYTHON UTILITY PROGRAM ==========")

    print("\n1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default Arguments")
    print("6. Keyword Arguments")
    print("7. Local and Global Scope")
    print("8. Data Transformation Pipeline")
    print("9. Show Total Operations")
    print("10. Exit")

    try:
        choice = int(input("\nEnter your choice: "))

    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    if choice == 1:

        try:
            n = int(input("Enter number of terms: "))
            fibonacci_sequence(n)

        except ValueError:
            print("Please enter an integer.")

    elif choice == 2:

        try:
            n = int(input("Enter a number: "))
            factorial_operation(n)

        except ValueError:
            print("Please enter an integer.")

    elif choice == 3:

        try:
            list_sum_operation()

        except ValueError:
            print("Enter valid integers only.")

    elif choice == 4:

        try:
            binary_search_operation()

        except ValueError:
            print("Enter valid numeric values.")

    elif choice == 5:

        name = input("Enter your name (press Enter for default): ")

        if name == "":
            greet()
        else:
            greet(name)

    elif choice == 6:

        student_details(
            semester=3,
            name="Rahul",
            course="B.Tech CSE"
        )

    elif choice == 7:

        scope_demo()

    elif choice == 8:

        try:
            data_transformation()

        except ValueError:
            print("Please enter valid numeric values.")

    elif choice == 9:

        show_operations()

    elif choice == 10:

        print("Exiting Utility Program. Thank you!")
        break

    else:

        print("Invalid choice! Select between 1 and 10.")
        continue