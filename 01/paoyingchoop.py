import random

def play():
    user = input("Please enter your choice (rock, paper, scissors):\n ").lower()
    computer = random.choice(['rock', 'paper', 'scissors'])
    
    if user == computer:
        return f"Both players selected {user}. It's a tie!"
    
    # rock > scissors, scissors > paper, paper > rock
    if is_win(user, computer):
        return f"You win! {user} beats {computer}."
    
    return f"You lose! {computer} beats {user}."
    
def is_win(player, opponent):
    # return true if player wins
    if (player == 'rock' and opponent == 'scissors') or \
       (player == 'scissors' and opponent == 'paper') or \
       (player == 'paper' and opponent == 'rock'):
        return True
    
print(play())