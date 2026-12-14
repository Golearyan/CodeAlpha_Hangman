import random

words = ["Apple" , "Mango" , "Banana" , "Pineapple" , "Oranges"]

word = random.choice(words)
#Function
# Start Game
def start_game():

    print("\nStarting Hangman Game...")

    word = random.choice(words).lower()
    display = ["_"] * len(word)
    attempts = 6

    while attempts > 0 and "_" in display:

        print("\nWord:", " ".join(display))
        print("Attempts left:", attempts)

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet!")

        elif guess in display:
            print("You already guessed this letter!")

        elif guess in word:
            print("Correct Guess!")

            for i in range(len(word)):
                if word[i] == guess:
                    display[i] = guess

        else:
            attempts -= 1
            print("Wrong Guess!")

    if "_" not in display:
        print("\nCongratulations! You Won!")
        print("The word is:", word)

    else:
        print("\nGame Over! You Lost!")
        print("The correct word was:", word)

# Instructions
def instructions():
    print("\n===== INSTRUCTIONS =====")
    print("1. Guess the hidden word.")
    print("2. Enter one letter at a time.")
    print("3. You have maximum 6 wrong attempts.")
    print("4. Guess the complete word to win.")

#Main Code 
while True:
    print("\n\n\n==============================")
    print("\tHANGMAN GAME")
    print("==============================")
    print("2. Instructions")
    print("1. Start Game")
    print("3. Exit")
    
    choice = int(input('Enter Your Choice: '))
    if choice == 1:
        print("\n\n==============================")
        print("\n\n==============================")
        start_game()
        pass

    elif choice == 2:
        print("\n\n==============================")
        print("\n\n==============================")
        instructions()

    elif choice == 3:
        print("\n\n==============================")
        print("\n\n==============================")
        print("\nThank you for playing!")
        break

    else:
        print("\nInvalid choice! Please select 1, 2 or 3.")