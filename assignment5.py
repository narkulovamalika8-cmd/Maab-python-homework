#task1
# temperature.py

def convert_cel_to_far(celsius: float) -> float:
    """Convert degrees Celsius to degrees Fahrenheit."""
    return celsius * 9 / 5 + 32


def convert_far_to_cel(fahrenheit: float) -> float:
    """Convert degrees Fahrenheit to degrees Celsius."""
    return (fahrenheit - 32) * 5 / 9


def main():
    # First ask for Fahrenheit and convert to Celsius
    far_input = float(input("Enter a temperature in degrees F: "))
    cel_result = convert_far_to_cel(far_input)
    print(f"{far_input:.0f} degrees F = {cel_result:.2f} degrees C\n")

    # Then ask for Celsius and convert to Fahrenheit
    cel_input = float(input("Enter a temperature in degrees C: "))
    far_result = convert_cel_to_far(cel_input)
    print(f"{cel_input:.0f} degrees C = {far_result:.2f} degrees F")


if __name__ == "__main__":
    main()

#task2
# invest.py

def invest(amount, rate, years):
    """Calculate the future value of an investment."""
    return amount * (1 + rate) ** years
def main():
    # Get user input for investment parameters
    amount = float(input("Enter the initial investment amount: "))
    rate = float(input("Enter the annual interest rate (as a decimal): "))
    years = int(input("Enter the number of years: "))

    # Calculate future value
    future_value = invest(amount, rate, years)

    # Display the result
    print(f"The future value of the investment is: ${future_value:.2f}")

if __name__ == "__main__":
    main()

# Task3
# A factor of a positive integer n is any positive integer less than or equal to n that divides n with no remainder.
def factors(n):
    """Return a list of factors of the given positive integer n."""
    return [i for i in range(1, n + 1) if n % i == 0]

def main():
    # Get user input for a positive integer
    n = int(input("Enter a positive integer: "))

    # Validate input
    if n <= 0:
        print("Please enter a positive integer.")
        return

    # Calculate factors
    factor_list = factors(n)

    # Display the result
    print(f"The factors of {n} are: {factor_list}")

if __name__ == "__main__":
    main()

# task4
#Define a function, _enrollment_stats()_, that akes, as an input, a list of lists where each individual list contains three elements: (a) the name of a university, (b) the total number of enrolled students, and (c) the annual tuition fees. _enrollment_stats()_ should return two lists: the first containing all of the student enrollment values and the second containing all of the tuition fees. Next, define a _mean()_ and a _median()_ function. Both functions should take a single list as an argument and return the mean and median of the values in each list. Using universities, _enrollment_stats()_, _mean()_, and _median()_, calculate the total number of students, the total tuition, the mean and median of the number of students, and the mean and median tuition values.

universities = [
    ['California Institute of Technology', 2175, 37704],
    ['Harvard', 19627, 39849],
    ['Massachusetts Institute of Technology', 10566, 40732],
    ['Princeton', 7802, 37000],
    ['Rice', 5879, 35551],
    ['Stanford', 19535, 40569],
    ['Yale', 11701, 40500]
]

def enrollment_stats(universities):
    """Return two lists: one with student enrollment values and another with tuition fees."""
    enrollments = [university[1] for university in universities]
    tuitions = [university[2] for university in universities]
    return enrollments, tuitions
def mean(values):
    """Return the mean of a list of values."""
    return sum(values) / len(values) if values else 0
def median(values):
    """Return the median of a list of values."""
    sorted_values = sorted(values)
    n = len(sorted_values)
    if n == 0:
        return 0
    mid = n // 2
    if n % 2 == 0:
        return (sorted_values[mid - 1] + sorted_values[mid]) / 2
    else:
        return sorted_values[mid]
def format_number(value):
    """Format a number with commas as thousands separators."""
    return f"{value:,}"
def main():
    # Get enrollment and tuition statistics
    enrollments, tuitions = enrollment_stats(universities)

    # Calculate total number of students and total tuition
    total_students = sum(enrollments)
    total_tuition = sum(tuitions)

    # Calculate mean and median for enrollments and tuitions
    mean_enrollment = mean(enrollments)
    median_enrollment = median(enrollments)
    mean_tuition = mean(tuitions)
    median_tuition = median(tuitions)

    # Display the results
    print(f"Total number of students: {format_number(total_students)}")
    print(f"Total tuition: ${format_number(total_tuition)}")
    print(f"Mean number of students: {format_number(mean_enrollment)}")
    print(f"Median number of students: {format_number(median_enrollment)}")
    print(f"Mean tuition: ${format_number(mean_tuition)}")
    print(f"Median tuition: ${format_number(median_tuition)}")

if __name__ == "__main__":
    main()

#task5
#Define a function is_prime(n) which returns True if the given $n$ ($n$ > 0) is _prime number_, otherwise returns False.
def is_prime(n):
    """Return True if n is a prime number, otherwise return False."""
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
if __name__ == "__main__":
    # Get user input for a positive integer
    n = int(input("Enter a positive integer: "))

    # Validate input
    if n <= 0:
        print("Please enter a positive integer.")
    else:
        # Check if the number is prime and display the result
        if is_prime(n):
            print(f"{n} is a prime number.")
        else:
            print(f"{n} is not a prime number.")
            