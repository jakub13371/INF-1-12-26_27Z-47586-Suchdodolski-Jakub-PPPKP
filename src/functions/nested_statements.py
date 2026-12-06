def count_even_in_matrix(matrix):
    # Count the even numbers in the matrix.
    count = 0
    for row in matrix:
        for value in row:
            if value % 2 == 0:
                count += 1
    return count


def flatten(matrix):
    # Put all values in one list. The matrix is a list of rows (only one level of nesting).
    result = []
    for row in matrix:
        for value in row:
            result.append(value)
    return result


def transpose(matrix):
    # Swap the rows and columns. All rows have the same length.
    if not matrix:
        return[]
    result = []
    for col in range(len(matrix[0])):
        new_row = []
        for row in matrix:
            new_row.append(row[col])
        result.append(new_row)
    return result


def find_pairs_with_sum(numbers, target):
    # Return pairs of numbers that add up to target.
    # Each pair keeps the order of the list: (earlier number, later number).
    pairs = []
    for i in range(len(numbers)):
        for j in range (i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                pairs.append((numbers[i],numbers[j]))
    return pairs


def classify_numbers(numbers):
    # Group the numbers as negative, zero, or positive.
    # Return a dict with all three keys, even when a group is empty.
    groups = {"negative": [], "zero": [], "positive": []}
    for n in numbers:
        if n < 0:
            groups["negative"].append(n)
        elif n == 0:
            groups["zero"].append(n)
        else:
            groups["positive"].append(n)
    return groups


def first_negative_per_row(matrix):
    # For each row return its first negative number, or None if the row has none.
    # break inside the inner loop leaves only the inner loop - the outer loop goes on to the next row.
    result = []
    for row in matrix:
        found = None
        for value in row:
            if value < 0:
                found = value
                break
        result.append(found)
    return result


def find_in_matrix(matrix, target):
    # Return (row, column) of the first occurrence of target, searching row by row, or None if missing.
    # break would leave only the inner loop - use return (or a flag) to stop both loops.
    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            if matrix[r][c] == target:
                return (r, c)
    return None


def sum_valid_numbers(texts):
    # Add the texts that are valid integers (int(text)) and skip the others.
    # Put try/except ValueError inside the loop, so one bad value does not stop the whole loop.
    total = 0
    for text in texts:
        try:
            total += int(text)
        except ValueError:
            pass
    return total
