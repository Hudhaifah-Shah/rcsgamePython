valid = ("rock", "paper", "scissors")
play = input("Would you like to play rock, paper or scissors? (yes/no): ").lower().strip()
while True:
    if play == "yes":
        player1 = input("Enter rock, paper or scissors for Player1: ").lower().strip()
        player2 = input("Enter rock, paper or scissors for Player2: ").lower().strip()
        if player1 in valid and player2 in valid:
            if player1 == player2:
                print("It's a tie!")
            elif (player1 == valid[0] and player2 in valid[2]) or (player1 == valid[1] and player2 == valid[0]) or (player1 == valid[2] and player2 == valid[1]):
                print("Player1 has won!")
            else:
                print("Player2 has won!")
            play = input("Would you like to play again? (yes/no): ").lower().strip()
        elif player1 not in valid and player2 not in valid:
            print("Invalid choices")
        elif player1 not in valid:
            print("Invalid choice for Player1")
        else:
            print("Invalid choice for Player2")
    else:
        print("Okay, maybe next time.")
        break

