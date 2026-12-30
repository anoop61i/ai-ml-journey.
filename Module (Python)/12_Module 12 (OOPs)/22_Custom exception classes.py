# Custom exception: inherits from Python's built-in Exception class
class SalaryError(Exception):
    pass

# Returns salary plus a 10% bonus
def get_salary(salary):
    # Raise our custom error if the salary is negative
    if salary < 0:
        raise SalaryError("Salary can't be negative")

    bonus = 0.1 * salary
    return salary + bonus

# input() gives text, so int() converts it to a whole number
salary = int(input("Enter your salary: "))
# Call the function, not the exception class
final_salary = get_salary(salary)
print(final_salary)