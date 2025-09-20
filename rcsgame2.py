import random
valid = ("rock", "paper", "scissors")
play = input("Would you like to play rock, paper or scissors? (yes/no): ").lower().strip()
while True:
    if play == "yes":
        player1 = input("Enter rock, paper or scissors: ").lower().strip()
        computer = random.choice(valid)
        if player1 in valid:
            if player1 == computer:
                print("It's a tie!")
            elif (player1 == valid[0] and computer in valid[2]) or (player1 == valid[1] and computer == valid[0]) or (player1 == valid[2] and computer == valid[1]):
                print(f"You: {player1}\nComputer: {computer}\nYou win!")
            else:
                print(f"You: {player1}\nComputer: {computer}\nComputer wins!")
            play = input("Would you like to play again? (yes/no): ").lower().strip()
        else:
            print("Invalid choice")
    else:
        print("Okay, maybe next time.")
        break
    
