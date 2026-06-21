"""
Program: 
User: 

1. Rock 
2. Paper 
3. Scissors 

user    program     winner 
Rock    Paper       program 
Rock    Scissors    user 
Paper   Rock        user 
Paper   Scissors    program 
Scissors Rock       program 
Scissors Paper      user 
"""
import random 
program_choice = random.randint(1,3)
print("""Options:
1. Rock
2. Paper
3. Scissors
""")
is_valid_choice = False
user_choice = int(input("Enter your choice (1-3): "))
if program_choice == 1:
    print("Program: Rock")
elif program_choice == 2:
    print("Program: Paper")
elif program_choice == 3:
    print("Program: Scissors")
    
if user_choice >= 1 and user_choice <= 3:
    is_valid_choice = True 
    

if is_valid_choice:
    if user_choice == 1:
        print("User: Rock")
    elif user_choice == 2:
        print("User: Paper")
    elif user_choice == 3:
        print("User: Scissors")
    
    if user_choice == 1 and program_choice == 2:
        print("Program is the Winner")
    elif user_choice == 1 and program_choice == 3:
        print("User is the Winner")
    elif user_choice == 2 and program_choice == 1:
        print("User is the Winner")
    elif user_choice == 2 and program_choice == 3:
        print("Program is the Winner")
    elif user_choice == 3 and program_choice == 1:
        print("Program is the Winner")
    elif user_choice == 3 and program_choice == 2:
        print("User is the winner")
    elif user_choice == program_choice :
        print("It's a Tie.")
else:
    print("Invalid User choice, Try again")
