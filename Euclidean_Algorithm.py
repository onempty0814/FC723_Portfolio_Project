class Relative_prime_numbers:
    def __init__(self):
        pass

    def calculate_gcd(self, num1, num2):
        # Basic cases
        if num1 < 0 or num2 < 0:
            return 'Error: num1 and num2 cannot be negative.'
        elif num1 == num2:
            return num1
        elif num1 == 0:
            return num2
        elif num2 == 0:
            return num1
        # Main logic using recursion
        elif num1 > num2:
            reminder = num1 % num2
            return self.calculate_gcd(num2, reminder)
        elif num1 < num2:
            reminder = num2 % num1
            return self.calculate_gcd(num1, reminder)

# Hardcoded test
app = Relative_prime_numbers()
gcd = app.calculate_gcd(18,27)
print(f"Gcd:{gcd}")
if gcd == 1:
    print('They are relative prime.')
else:
    print('They are not relative prime.')