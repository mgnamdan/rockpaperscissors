from random import randint

# 1. Turn on the game -> X
# 2. Ask the player if they want to play -> X
# 3. If they don't want to play, shut off -> X
# 4. Ask for thier choice -> X
# 5. Choose for the computer -> X
# 6. Show winner -> X
# 7. Repeat from 2 -> X

def compareResults(pChoice, cChoice):
    print(f"You chose: {pChoice}")
    print(f"The computer chose: {cChoice}")
    if pChoice == "rock":
        if cChoice == "rock":
            print("Tie game!")
        elif cChoice == "paper":
            print("You lose!")
        else:
            print("You win!")

    elif pChoice == "paper":
        if cChoice == "rock":
            print("You win!")
        elif cChoice == "paper":
            print("Tie game!")
        else:
            print("You lose!")

    elif pChoice == "scissors":
        if cChoice == "rock":
            print("You lose!")
        elif cChoice == "paper":
            print("You win!")
        else:
            print("Tie game!")

    else:
        print("That's not a valid choice!")


def main():
    choices =  {1: "rock",
                2: "paper",
                3: "scissors"}

    appOn = True

    while (appOn == True):
        playGame = input("Would you like to play a game of rock, paper, scissors? (y/n): ").lower()
        
        if (playGame == "n" or playGame == "no"):
            appOn = False
        else:
            playerChoice = input("Choose rock, paper, or scissors: ").lower()

            choiceNum = randint(1, 3)
            computerChoice = choices[choiceNum]

            compareResults(playerChoice, computerChoice)


main()
