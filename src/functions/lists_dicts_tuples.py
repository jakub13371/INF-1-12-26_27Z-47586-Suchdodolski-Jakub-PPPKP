def create_dict(keys, values):
    # Make a dictionary from matching keys and values.
    return dict(zip(keys, values))


def get_first_and_last(values):
    # Raise ValueError if values is empty.
    if not values:
        raise ValueError("values is empty")
    # Return the first and last values.
    return (values[0], values[-1])


def list_to_tuple(values):
    # Convert the list to a tuple.
    return tuple(values)


def tuple_to_list(values):
    # Convert the tuple to a list.
    return list(values)


def count_occurrences(values, target):
    # Count how many times target appears in values.
    return values.count(target)


def get_value_or_default(mapping, key, default=None):
    # Return the default if key is not in mapping.
    return mapping.get(key, default)


def merge_dicts(first, second):
    # Combine both dictionaries and use values from second for repeated keys.
    result = dict(first)
    result.update(second)
    return result


def sorted_keys(mapping):
    # Return the keys in sorted order.
    return sorted(mapping)
