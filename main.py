from random import randint

def get_chances():
    difficulty = input("Enter your choice: ")
    while difficulty not in ['1', '2', '3']:
        print("Invalid choice. Try again.")
        difficulty = input("Enter your choice: ")

    print(f"Great! You've selected difficulty level {difficulty}. Let's start the game!")

    if difficulty == '1':
        return 10
    elif difficulty == '2':
        return 5
    elif difficulty == '3':
        return 3
    

def checktypos():
    guess = input("Enter your guess: ")
    while not guess.isdigit() or int(guess) > 100 or int(guess) < 1:
        print("Invalid input. Please enter a number between 1 and 100.")
        guess = input("Enter your guess: ")
    
    if guess.isdigit() and 1 <= int(guess) <= 100:
        return int(guess)

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
print("Please select the difficulty level:")
print("1. Easy (10 chances)")
print("2. Medium (5 chances)")
print("3. Hard (3 chances)")

chances = get_chances()
number_to_guess = randint(1, 100)




guess = checktypos()


attempts = 0

while chances > 0:
    if guess == number_to_guess:
        attempts += 1
        print(f"Congratulations! You've guessed the correct number {number_to_guess} in {attempts} attempts!")
        break
    elif guess < number_to_guess:
        attempts += 1
        chances -= 1
        print(f"The number is higher than {guess}. You have {chances} attempts left.")
       
    elif guess > number_to_guess:
        attempts += 1
        chances -= 1
        print(f"The number is lower than {guess}. You have {chances} attempts left.")
        


    if chances > 0:        
        guess = checktypos()
