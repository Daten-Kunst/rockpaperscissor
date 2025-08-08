import random
choices = {
    1: '✊', 
    2: '✋',  
    3: '✌️' 
}
print("===================")
print("Rock Paper Scissors")
print("===================")
while True:
    print("1) ✊")
    print("2) ✋")
    print("3) ✌️")
    player = int(input("Pick a number: "))
    Computer = random.randint(1,3)
    print("You picked:", choices[player])
    print("Computer picked:", choices[Computer])
    if player == Computer:
        print("It's a tie!")
    elif (player == 1 and Computer == 3) or \
         (player == 2 and Computer == 1) or \
         (player == 3 and Computer == 2):
        print("You win! 🎉")
    else:
        print("The computer wins! 😢")
    play_again = input("\nDo you want to play again? (yes/no): ")
    if play_again.lower() != "yes":
        print("Thanks for playing! 👋")
        break