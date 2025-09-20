def newton_sqrt(number, tolerance=1e-7):
        if number < 0:
            raise ValueError("Cannot calculate the square root of a negative number.")
        if number == 0:
            return 0

        guess = number / 2 
        while abs(guess * guess - number) > tolerance:
            guess = 0.5 * (guess + number / guess)
        return guess

num = float(input("Enter a number: "))
try:
        result = newton_sqrt(num)
        print(f"The square root of {num} is approximately {result}")
except ValueError as e:
        print(e)