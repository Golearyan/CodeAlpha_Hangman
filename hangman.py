import random

words = ["Apple" , "Mango" , "Banana" , "Pineapple" , "Oranges"]

word = random.choice(words)


while True:
    print("\n\n\n==============================")
    print("\tHANGMAN GAME")
    print("==============================")
    print("2. Instructions")
    print("1. Start Game")
    print("3. Exit")
    
    choice = int(input('Enter Your Choice: '))
    if choice == 1:
        print("\nStarting Hangman Game...")
        pass

    elif choice == 2:
            print("\n===== INSTRUCTIONS =====")
            print("1. Guess the hidden word.")
            print("2. Enter one letter at a time.")
            print("3. You have maximum 6 wrong attempts.")
            print("4. Guess the complete word to win.")

    elif choice == 3:
        print("\nThank you for playing!")
        break

    else:
        print("\nInvalid choice! Please select 1, 2 or 3.")