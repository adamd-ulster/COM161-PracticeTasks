def divisable_by_three(number: int):
    """
    Divides an input number by three.\n
    Returns input number if it's divisible by three, raises a ValueError if not.
    """
    if number % 3 != 0:
        raise ValueError(f"{number} is not divisible by 3!")
    else:
        return number

def is_positive(number: int):
    """
    Checks if an input integer is positive.\n
    Returns input number if positive, raises a ValueError if negative or zero. 
    """
    if number <= 0:
        raise ValueError("Number must be positive!")
    else:
        return number

def enter_numbers():
    """
    Prompts a user 5 times to enter a positive integer.\n
    Calls is_positive() and divisible_by_three() checks.
    Appends to a new list if both checks pass, otherwise raises a ValueError.\n
    Returns a list of positive numbers that are divisible by three.
    """
    num_list = []
    n = 0
    try:
        for num in range(5):
            n = int(input(f"Enter positive integer {num + 1}: "))
            is_positive(n)
            divisable_by_three(n)
            num_list.append(n)
    except ValueError as e:
        print(f"Error: {e}")
    return num_list

def calc_average(number_list):
    sum = 0
    average = 0.0
    if len(number_list) > 0:
        for n in number_list:
            sum += n
        try:
            average = sum / len(number_list)
            if average < 0:
                raise ValueError("Average must be positive")
            else:
                return average
        except ValueError as e:
            print(f"Error: {e}")

def main():
    continue_loop = "y"
    while continue_loop == "y":
        try:
            numbers_listed = enter_numbers()
            average = calc_average(numbers_listed)
            if len(numbers_listed) > 0:
                print(f"Numbers divisible by three: {numbers_listed}")
                print(f"Average: {average}")
            else:
                continue_loop = input("Would you like to retry? (y/n): ").strip()
                continue
        except Exception as e:
            print(f"Error: {e}")
        continue_loop = input("Would you like to retry? (y/n): ").strip()

if __name__ == "__main__":
    main()