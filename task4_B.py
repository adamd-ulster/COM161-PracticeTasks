def contains_value(values: list, target) -> bool:
    return target in values

values = []
print(contains_value(values, 0))

def appears_more_than_once(values: list, target) -> bool:
    found = str()
    if target in values:
        found = target
        return True
    else:
        return False
print(appears_more_than_once(values, 0))

def find_index(values: list, target) -> bool:
    count = 0
    for value in values:
        if value == target:
            return count
        count += 1
    print(f"Target {target} not in list.")
    return -1
print(find_index(values, -2))

def is_first_element(values: list, target) -> bool:
    if len(values) > 0:
        index = 0
        for value in values:
            if value == target and index == 0:
                return True
            else:
                index += 1
        return False
    return f"List is empty."
print(is_first_element(values, 1))