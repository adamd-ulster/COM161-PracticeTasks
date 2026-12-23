def T1(n: int):
    return (0.0045 * (n ** 3))

def T2(n: int):
    return ((0.36 * (n ** 2)) + (0.15 * n))

def main():
    smallest = 1
    while T2(smallest) >= T1(smallest):
        smallest += 1
    print(f"The smallest integer for which T2 < T1 is {smallest}")

main()
    