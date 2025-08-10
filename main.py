from art import logo, vs
from game_data import data
import random
from replit import clear

def check_answer(guess, a_followers, b_followers):
    """Takes the user guess and follower counts and returns True if they got it right, False otw."""
    if a_followers > b_followers:
        return guess == "a"
    else:
        return guess == "b"

def compare(p1, p2):
    print(f'Compare A: {p1["name"]}, {p1["description"]}, from {p1["country"]}.')
    print(vs)
    print(f'Against B: {p2["name"]}, {p2["description"]}, from {p2["country"]}.')

def select_person():
    return random.choice(data)

def game():
    score = 0
    user_choice = ""
    is_user_correct = True
    account_a = select_person()
    account_b = select_person()
    
    while is_user_correct:
        clear()
        print(logo)        
        if is_user_correct and user_choice != "":
            score += 1
            print(f"You're right! Current score: {score}.")

        account_a = account_b
        account_b = select_person()
        while account_a == account_b:
            account_b = select_person()
        compare(account_a, account_b)
        user_choice = input("Who has more followers? Type 'A' or 'B': ").lower()
        is_user_correct = check_answer(user_choice, account_a["follower_count"]
                                       , account_b["follower_count"])
        if not is_user_correct:
            print(f"Sorry, that's wrong. Final score: {score}")
          
game()

