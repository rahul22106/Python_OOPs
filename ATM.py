class Atm:
    def __init__(self):
        self.__pin = ""  # instance variable (value different for different object)
        self.__balance = 0
        self.__menu()

    def get_pin(self):
        return self.__pin
    
    def set_pin(self, new_pin):
        if type(new_pin) == str:
            self.__pin = new_pin
            print("Pin changed")
        else:
            print("Not Allowed")  

    def __menu(self):
        user_input = input("""
               1. Enter 1 to create pin
               2. Enter 2 to deposit
               3. Enter 3 to withdraw
               4. Enter 4 to check balance
               5. Enter 5 to exit                                    
""")
        if user_input == "1":
            self.create_pin()
        elif user_input == "2":
            self.deposit()
        elif user_input == "3":
            self.withdraw()
        elif user_input == "4":
            self.check_balance()  
        elif user_input == "5":
            print("Thanks For Visit Our ATM")
            return
        else:
            print("Invalid option")
        self.__menu()  # Show menu again

    def create_pin(self):
        self.__pin = input("Enter the pin: ")  # Keep as string for consistency
        print("Pin successfully created")
         
    def deposit(self):
        if not self.__pin:
            print("Please create a pin first")
            return
            
        temp = input("Enter the pin: ")
        if temp == self.__pin:
            amount = int(input("Enter the amount: "))
            self.__balance += amount
            print("Deposit Successful")  
        else:
            print("Invalid Pin")

    def withdraw(self):
        if not self.__pin:
            print("Please create a pin first")
            return
            
        temp = input("Enter the pin: ")
        if temp == self.__pin:
            amount = int(input("Enter the amount: "))
            if amount <= self.__balance:
                self.__balance -= amount
                print("Withdrawal successful")
            else: 
                print("Insufficient Balance")
        else:
            print("Invalid Pin")

    def check_balance(self):
        if not self.__pin:
            print("Please create a pin first")
            return
            
        temp = input("Enter the pin: ")
        if temp == self.__pin:
            print("Your balance is:", self.__balance)
        else:
            print("Invalid Pin")    

# Example usage
sbi = Atm()
## Encapsulation