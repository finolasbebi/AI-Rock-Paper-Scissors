def check_winner(player, computer):

    if player == computer:
        return "Draw"

    elif player == "rock" and computer == "scissors":
        return "Win"

    elif player == "paper" and computer == "rock":
        return "Win"

    elif player == "scissors" and computer == "paper":
        return "Win"

    else:
        return "Lose"


# Test the game logic
print(check_winner("rock", "scissors"))
print(check_winner("paper", "rock"))
print(check_winner("scissors", "rock"))