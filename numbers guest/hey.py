import random
def count_matches(player, mentor):
    count = 0
    for num in player:
        if num in mentor:     # condition
            count += 1
    return count
mentor_numbers = random.sample(range(1, 92), 5)
player1 = random.sample(range(1, 92), 5)
player2 = random.sample(range(1, 92), 5)
print("Mentor Numbers:", mentor_numbers)
print("Player 1 Numbers:", player1)
print(" Player 2 Numbers:", player2)
match1 = count_matches(player1, mentor_numbers)
match2 = count_matches(player2, mentor_numbers)
print("\nPlayer 1 matched:", match1)
print("Player 2 matched:", match2)
if match1 > match2:
    print(" Player 1 Wins!")
elif match2 > match1:
    print("Player 2 Wins!")
else:
    print("It's a Tie!")