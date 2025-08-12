if __name__ == "__main__":
    try:
        a = int(input("Enter a number: "))
        if a <= 0:
            print("Please enter a positive integer.")
        else:
            result = []
            for i in range(a):
                result.append(2 * i + 1)
            print(", ".join(map(str, result)))
    except ValueError:
        print("Error: Please enter a valid integer.")
