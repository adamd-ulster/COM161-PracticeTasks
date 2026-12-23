def is_even(num):
    if num % 2 != 0:
        raise ValueError("Number is not even!")

def is_positive(num):
    if num <= 0:
        raise ValueError("Number must be positive!")

def make_list(input_num):
    sum = 0
    num_list = []
    filtered = []
    for n in range(input_num):
        num_list.append(n+1)
        sum += n
    for num in num_list[1:input_num+1:2]:
        filtered.append(num)
    return filtered, sum

def main():
    continue_loop = "y"
    while continue_loop == "y":
        try:
            input_number = int(input("Enter an even positive integer: "))
            is_even(input_number)
            is_positive(input_number)
            number_list, sum = make_list(input_number)
            print(f"Calculation: {number_list}, Result: {sum}")
        except ValueError as e:
            print(f"Error: {e}")
        continue_loop = input("Would you like to enter another number? (y/n): ")

if __name__ == "__main__":
    main()