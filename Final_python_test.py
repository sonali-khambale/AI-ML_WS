# ============================================================
# FINAL PYTHON TEST
# ============================================================


# 1. Write a Python program to reverse a number without converting it into a string.
def reverse_number(number):
    sign = -1 if number < 0 else 1
    number = abs(number)
    reversed_number = 0
    while number > 0:
        digit = number % 10
        reversed_number = reversed_number * 10 + digit
        number //= 10
    return sign * reversed_number


# 2. Write a program to check whether a number is a palindrome.
def is_number_palindrome(number):
    return number >= 0 and number == reverse_number(number)


# 3. Write a program to check whether a number is an Armstrong number.
def is_armstrong(number):
    if number < 0:
        return False
    digits = str(number)
    power = len(digits)
    total = sum(int(digit) ** power for digit in digits)
    return total == number


# 4. Write a program to find the factorial of a number using a loop.
def factorial(number):
    if number < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for value in range(2, number + 1):
        result *= value
    return result


# 5. Write a program to generate the Fibonacci series up to N terms.
def fibonacci_series(n):
    if n < 0:
        raise ValueError("Number of terms cannot be negative.")
    series = []
    first, second = 0, 1
    for _ in range(n):
        series.append(first)
        first, second = second, first + second
    return series


# 6. Write a program to check whether a number is prime.
def is_prime(number):
    if number < 2:
        return False
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True


# 7. Write a program to print all prime numbers between 1 and 100.
def primes_between_1_and_100():
    return [number for number in range(1, 101) if is_prime(number)]


# 8. Write a program to find the GCD and LCM of two numbers.
def gcd_and_lcm(a, b):
    x, y = abs(a), abs(b)
    while y:
        x, y = y, x % y
    gcd = x
    lcm = 0 if a == 0 or b == 0 else abs(a * b) // gcd
    return gcd, lcm


# 9. Write a program to reverse a string without using slicing.
def reverse_string(text):
    result = ""
    for character in text:
        result = character + result
    return result


# 10. Write a program to check whether a string is a palindrome.
def is_string_palindrome(text):
    cleaned = "".join(character.lower() for character in text if character.isalnum())
    return cleaned == reverse_string(cleaned)


# 11. Write a program to count vowels, consonants, digits and special characters in a string.
def count_character_types(text):
    vowels = consonants = digits = special = 0
    for character in text:
        if character.isalpha():
            if character.lower() in "aeiou":
                vowels += 1
            else:
                consonants += 1
        elif character.isdigit():
            digits += 1
        elif not character.isspace():
            special += 1
    return {
        "vowels": vowels,
        "consonants": consonants,
        "digits": digits,
        "special_characters": special
    }


# 12. Write a program to find the frequency of each character in a string.
def character_frequency(text):
    frequency = {}
    for character in text:
        frequency[character] = frequency.get(character, 0) + 1
    return frequency


# 13. Write a program to find the first non-repeating character in a string.
def first_non_repeating_character(text):
    frequency = character_frequency(text)
    for character in text:
        if frequency[character] == 1:
            return character
    return None


# 14. Write a program to remove duplicate characters from a string.
def remove_duplicate_characters(text):
    result = ""
    seen = set()
    for character in text:
        if character not in seen:
            result += character
            seen.add(character)
    return result


# 15. Write a program to check whether two strings are anagrams.
def are_anagrams(first, second):
    first_clean = sorted(character.lower() for character in first if character.isalnum())
    second_clean = sorted(character.lower() for character in second if character.isalnum())
    return first_clean == second_clean


# 16. Write a program to find the longest word in a sentence.
def longest_word(sentence):
    words = sentence.split()
    return max(words, key=len) if words else ""


# 17. Find the second-largest element in a list without using sort().
def second_largest(numbers):
    largest = second = None
    for number in numbers:
        if largest is None or number > largest:
            if number != largest:
                second = largest
            largest = number
        elif number != largest and (second is None or number > second):
            second = number
    if second is None:
        raise ValueError("A second distinct largest element does not exist.")
    return second


# 18. Remove duplicate elements from a list without using set().
def remove_list_duplicates(items):
    result = []
    for item in items:
        if item not in result:
            result.append(item)
    return result


# 19. Find the common elements between two lists.
def common_elements(first, second):
    result = []
    for item in first:
        if item in second and item not in result:
            result.append(item)
    return result


# 20. Move all zeros to the end of a list without changing the order of other elements.
def move_zeros_to_end(numbers):
    non_zeros = [number for number in numbers if number != 0]
    zeros = [0] * (len(numbers) - len(non_zeros))
    return non_zeros + zeros


# 21. Find the missing number in a list containing numbers from 1 to N.
def find_missing_number(numbers, n):
    expected_sum = n * (n + 1) // 2
    return expected_sum - sum(numbers)


# 22. Find the maximum difference between two elements where the larger element appears after the smaller element.
def maximum_difference(numbers):
    if len(numbers) < 2:
        raise ValueError("At least two elements are required.")
    minimum_so_far = numbers[0]
    best_difference = numbers[1] - numbers[0]
    for number in numbers[1:]:
        best_difference = max(best_difference, number - minimum_so_far)
        minimum_so_far = min(minimum_so_far, number)
    return best_difference


# 23. Rotate a list to the right by K positions.
def rotate_right(items, k):
    if not items:
        return []
    k %= len(items)
    if k == 0:
        return items.copy()
    return items[-k:] + items[:-k]


# 24. Find all pairs in a list whose sum equals a given target.
def pairs_with_sum(numbers, target):
    seen = set()
    pairs = set()
    for number in numbers:
        complement = target - number
        if complement in seen:
            pairs.add(tuple(sorted((number, complement))))
        seen.add(number)
    return sorted(pairs)


# 25. Write a program to count the frequency of each word in a paragraph.
def word_frequency(paragraph):
    frequency = {}
    for word in paragraph.lower().split():
        cleaned = word.strip(".,!?;:'\\"()[]{}")
        if cleaned:
            frequency[cleaned] = frequency.get(cleaned, 0) + 1
    return frequency


# 26. Write a program to merge two dictionaries. If a key exists in both, add their values.
def merge_dictionaries(first, second):
    result = first.copy()
    for key, value in second.items():
        result[key] = result.get(key, 0) + value
    return result


# 27. Write a program to sort a dictionary based on its values.
def sort_dictionary_by_values(data):
    return dict(sorted(data.items(), key=lambda item: item[1]))


# 28. Given a list of student dictionaries containing name and marks, find the student with the highest marks.
def highest_scoring_student(students):
    if not students:
        return None
    return max(students, key=lambda student: student["marks"])


# 29. Group words from a list based on their first character using a dictionary.
def group_words_by_first_character(words):
    groups = {}
    for word in words:
        if word:
            first_character = word[0].lower()
            groups.setdefault(first_character, []).append(word)
    return groups


# 30. Convert two lists into a dictionary, where the first list contains keys and the second contains values.
def lists_to_dictionary(keys, values):
    if len(keys) != len(values):
        raise ValueError("Both lists must have the same length.")
    return dict(zip(keys, values))


# 31. Write a recursive function to calculate the factorial of a number.
def recursive_factorial(number):
    if number < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if number in (0, 1):
        return 1
    return number * recursive_factorial(number - 1)


# 32. Write a recursive function to find the sum of digits of a number.
def recursive_sum_of_digits(number):
    number = abs(number)
    if number < 10:
        return number
    return number % 10 + recursive_sum_of_digits(number // 10)


# 33. Implement your own map() function without using Python's built-in map().
def my_map(function, iterable):
    result = []
    for item in iterable:
        result.append(function(item))
    return result


# 34. Implement a function that accepts a list and returns a new list containing only even numbers.
def get_even_numbers(numbers):
    return [number for number in numbers if number % 2 == 0]


# 35. Write a function to flatten a nested list.
def flatten_list(nested_list):
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result


# 36. Student Management System
# Create a console-based application with Add, Display, Search, Update and Delete.
def student_management_system():
    students = {}

    while True:
        print("\\n--- Student Management ---")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search student by ID")
        print("4. Update student details")
        print("5. Delete student")
        print("0. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            student_id = input("Student ID: ").strip()
            if student_id in students:
                print("Student ID already exists.")
                continue
            students[student_id] = {
                "name": input("Name: ").strip(),
                "age": input("Age: ").strip(),
                "course": input("Course: ").strip()
            }
            print("Student added.")

        elif choice == "2":
            if not students:
                print("No students found.")
            for student_id, details in students.items():
                print(student_id, details)

        elif choice == "3":
            student_id = input("Enter student ID: ").strip()
            print(students.get(student_id, "Student not found."))

        elif choice == "4":
            student_id = input("Enter student ID: ").strip()
            if student_id not in students:
                print("Student not found.")
                continue
            students[student_id]["name"] = input("New name: ").strip()
            students[student_id]["age"] = input("New age: ").strip()
            students[student_id]["course"] = input("New course: ").strip()
            print("Student updated.")

        elif choice == "5":
            student_id = input("Enter student ID: ").strip()
            if students.pop(student_id, None) is None:
                print("Student not found.")
            else:
                print("Student deleted.")

        elif choice == "0":
            break
        else:
            print("Invalid choice.")


# 37. Bank Account Management
# Create account, deposit, withdraw, check balance and display account details.
class BankAccount:
    def __init__(self, account_number, account_holder, opening_balance=0):
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = opening_balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print("Withdrawal successful.")

    def check_balance(self):
        print(f"Current balance: {self.balance:.2f}")

    def display_details(self):
        print("Account number:", self.account_number)
        print("Account holder:", self.account_holder)
        print(f"Balance: {self.balance:.2f}")


def bank_account_management():
    account = None
    while True:
        print("\\n--- Bank Account Management ---")
        print("1. Create account")
        print("2. Deposit money")
        print("3. Withdraw money")
        print("4. Check balance")
        print("5. Display account details")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            if account is not None:
                print("An account already exists in this demo.")
            else:
                account = BankAccount(
                    input("Account number: ").strip(),
                    input("Account holder: ").strip(),
                    float(input("Opening balance: "))
                )
                print("Account created.")
        elif choice == "2":
            if account:
                account.deposit(float(input("Amount to deposit: ")))
            else:
                print("Create an account first.")
        elif choice == "3":
            if account:
                account.withdraw(float(input("Amount to withdraw: ")))
            else:
                print("Create an account first.")
        elif choice == "4":
            if account:
                account.check_balance()
            else:
                print("Create an account first.")
        elif choice == "5":
            if account:
                account.display_details()
            else:
                print("Create an account first.")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


# 38. Employee Salary Management
# Add employee details, calculate gross salary, deductions and net salary.
def employee_salary_management():
    employees = []

    while True:
        print("\\n--- Employee Salary Management ---")
        print("1. Add employee and calculate salary")
        print("2. Display employee salary details")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Employee name: ").strip()
            employee_id = input("Employee ID: ").strip()
            basic_salary = float(input("Basic salary: "))
            allowances = float(input("Allowances: "))
            deductions = float(input("Deductions: "))

            gross_salary = basic_salary + allowances
            net_salary = gross_salary - deductions

            employee = {
                "id": employee_id,
                "name": name,
                "basic_salary": basic_salary,
                "allowances": allowances,
                "gross_salary": gross_salary,
                "deductions": deductions,
                "net_salary": net_salary
            }
            employees.append(employee)
            print("Employee salary saved.")

        elif choice == "2":
            for employee in employees:
                print(employee)
            if not employees:
                print("No employee records found.")

        elif choice == "0":
            break
        else:
            print("Invalid choice.")


# 39. Library Management System
# Add books, display available books, issue, return and search by title.
def library_management_system():
    books = {}

    while True:
        print("\\n--- Library Management ---")
        print("1. Add book")
        print("2. Display available books")
        print("3. Issue a book")
        print("4. Return a book")
        print("5. Search books by title")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            book_id = input("Book ID: ").strip()
            if book_id in books:
                print("Book ID already exists.")
                continue
            books[book_id] = {
                "title": input("Title: ").strip(),
                "author": input("Author: ").strip(),
                "available": True
            }
            print("Book added.")

        elif choice == "2":
            available_books = [
                (book_id, details) for book_id, details in books.items()
                if details["available"]
            ]
            for book in available_books:
                print(book)
            if not available_books:
                print("No available books.")

        elif choice == "3":
            book_id = input("Book ID to issue: ").strip()
            if book_id not in books:
                print("Book not found.")
            elif not books[book_id]["available"]:
                print("Book is already issued.")
            else:
                books[book_id]["available"] = False
                print("Book issued.")

        elif choice == "4":
            book_id = input("Book ID to return: ").strip()
            if book_id not in books:
                print("Book not found.")
            elif books[book_id]["available"]:
                print("This book was not issued.")
            else:
                books[book_id]["available"] = True
                print("Book returned.")

        elif choice == "5":
            search_title = input("Enter title to search: ").strip().lower()
            matches = [
                (book_id, details) for book_id, details in books.items()
                if search_title in details["title"].lower()
            ]
            for book in matches:
                print(book)
            if not matches:
                print("No matching books found.")

        elif choice == "0":
            break
        else:
            print("Invalid choice.")


# 40. Task Management Application
# Add, view, update, delete, complete and filter tasks.
def task_management_application():
    tasks = {}
    next_task_id = 1

    while True:
        print("\\n--- Task Management ---")
        print("1. Add task")
        print("2. View all tasks")
        print("3. Update task")
        print("4. Delete task")
        print("5. Mark task as completed")
        print("6. Show completed tasks")
        print("7. Show pending tasks")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            title = input("Task title: ").strip()
            tasks[next_task_id] = {"title": title, "completed": False}
            print(f"Task added with ID {next_task_id}.")
            next_task_id += 1

        elif choice == "2":
            for task_id, task in tasks.items():
                print(task_id, task)
            if not tasks:
                print("No tasks found.")

        elif choice == "3":
            task_id = int(input("Task ID to update: "))
            if task_id not in tasks:
                print("Task not found.")
            else:
                tasks[task_id]["title"] = input("New task title: ").strip()
                print("Task updated.")

        elif choice == "4":
            task_id = int(input("Task ID to delete: "))
            if tasks.pop(task_id, None) is None:
                print("Task not found.")
            else:
                print("Task deleted.")

        elif choice == "5":
            task_id = int(input("Task ID to complete: "))
            if task_id not in tasks:
                print("Task not found.")
            else:
                tasks[task_id]["completed"] = True
                print("Task marked as completed.")

        elif choice in ("6", "7"):
            required_status = choice == "6"
            filtered = {
                task_id: task for task_id, task in tasks.items()
                if task["completed"] == required_status
            }
            for task_id, task in filtered.items():
                print(task_id, task)
            if not filtered:
                print("No matching tasks.")

        elif choice == "0":
            break
        else:
            print("Invalid choice.")




