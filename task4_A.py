def find_max(list_name):
    max_value = 0
    for num in list_name:
        if num > max_value:
           max_value = num
    return max_value
result = find_max([7, 2, 9, 4, 5])
print(result)