# Problem-4: Count how many numbers are multiples of 1 to 9 in a given list

if __name__ == "__main__":
    try:
        
        user_input = input("Enter numbers separated by spaces: ").strip()

       
        numbers = list(map(int, user_input.split()))


        counts = {i: 0 for i in range(1, 10)}

   
        for num in numbers:
            for divisor in range(1, 10):
                if num % divisor == 0:
                    counts[divisor] += 1

        print(counts)

    except ValueError:
        print("Error: Please enter only integers separated by spaces.")
