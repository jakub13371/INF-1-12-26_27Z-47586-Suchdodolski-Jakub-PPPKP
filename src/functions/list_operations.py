def find_max(numbers):
    # Raise ValueError if numbers is empty.
    if not numbers:
        raise ValueError("numbers is empty")
    # Return the largest number.
    return max(numbers)
        


def find_min(numbers):
    # Raise ValueError if numbers is empty.
    if not numbers:
        raise ValueError("numbers is empty")
    # Return the smallest number.
    return min(numbers)


def average(numbers):
    # Raise ValueError if numbers is empty.
    if not numbers:
        raise ValueError("numbers is empty")
    # Return the average of the numbers.
    return sum(numbers) / len(numbers)


def reverse_list(numbers):
    # Return the numbers in reverse order.
    return numbers[::-1]


def remove_duplicates(numbers):
    # Return the numbers without duplicates and keep their order.
    result = []
    for n in numbers:
        if n not in result:
            result.append(n)
    return result


def filter_even(numbers):
    # Return only the even numbers.
    return [n for n in numbers if n % 2 == 0]


def sort_descending(numbers):
    # Return the numbers from largest to smallest.
    return sorted(numbers, reverse=True)


def index_of(numbers, value):
    # Return the first index of value or -1 if it is missing.
    if value in numbers:
        return numbers.index(value)
    return -1
