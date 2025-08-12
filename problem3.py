# Problem-3: Generate odd numbers with different count for odd/even input

if __name__ == "__main__":
    try:
        a = int(input("Enter a number: "))
        if a <= 0:
            print("Please enter a positive integer.")
        else:
            # If even, reduce count by 1
            count = a if a % 2 == 1 else a - 1

            result = []
            for i in range(count):
                result.append(2 * i + 1)

            print(", ".join(map(str, result)))
    except ValueError:
        print("Error: Please enter a valid integer.")
