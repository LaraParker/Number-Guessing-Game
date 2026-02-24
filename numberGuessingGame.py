import random   

computer_number = random.randint(1, 100)  
user_guess = None 

while user_guess != computer_number: 
    try:
        user_guess = int(input("Enter your guess: "))  
    except ValueError: 
        print("Please enter a valid number!")
        continue 
    if user_guess > computer_number:
        print("Too high.")
    elif user_guess < computer_number:
        print("Too low.")
    else:
        print("Correct!") 