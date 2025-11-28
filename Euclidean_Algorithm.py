#Creat a class of program of find relative prime numbers.
class Relative_prime_numbers:
    #keep the ability of encapsulation.
    def __init__(self):
        pass

    #Define a function used to get two numbers from users.
    def get_numbers(self):
        num1 = int(input('Enter first number: '))
        num2 = int(input('Enter second number: '))
        return num1, num2

    #Define a function to find the greatest common divisor.
    def calculate_gcd(self, num1, num2):
    #Some base cases.
        #Numbers can not be negative
        if num1 < 0 or num2 < 0:
            return 'Error: num1 and num2 cannot be negative.'
        #If they are same,the greatest common divisor equals to them.
        elif num1 == num2:
            return num1
        #If one of them is 0,the greatest common divisor is the another one(not 0 one).
        elif num1 == 0:
            return num2
        elif num2 == 0:
            return num1
        #The main logic to tackle complicated cases using recursion.
        elif num1 > num2:
            reminder = num1 % num2
            return self.calculate_gcd(num2, reminder)
        elif num1 < num2:
            reminder = num2 % num1
            return self.calculate_gcd(num1, reminder)

    #Define a function used to judge if these two numbers are relative prime.
    def check_relative_prime(self):
        #Get numbers from users
        n1, n2 = self.get_numbers()
        #Calculate the greatest common divisor.
        gcd = self.calculate_gcd(n1,n2)
        #Print the gcd out.
        print('The gcd is ', gcd)
        #If the greatest common divisor is 1,the two numbers are relative prime.
        result = None
        if gcd == 1:
            result = True
        else:
            result = False
        if result == True:
            print('They are relative prime.')
        else:
            print('They are not relative prime.')
#Instantiated class.
app = Relative_prime_numbers()
#Call the function to get result of if the two numbers are relative prime.
app.check_relative_prime()

