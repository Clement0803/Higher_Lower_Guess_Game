import random

data={
    'account_A': {'name': 'Instagram', 'follower_count': 346, 'description': 'Social media platform', 'country': 'United States'},
    'account_B': {'name': 'Cristiano Ronaldo', 'follower_count': 215, 'description': 'Footballer', 'country': 'Portugal'},
    'account_C': {'name': 'Ariana Grande', 'follower_count': 183, 'description': 'Musician and actress', 'country': 'United States'},
    'account_D': {'name': 'Dwayne Johnson', 'follower_count': 181, 'description': 'Actor and professional wrestler', 'country': 'United States'},
    'account_E': {'name': 'Selena Gomez', 'follower_count': 174, 'description': 'Musician and actress', 'country': 'United States'},
    'account_F': {'name': 'Kylie Jenner', 'follower_count': 172, 'description': 'Reality TV personality and businesswoman and Self-Made Billionaire', 'country': 'United States'},
    'account_G': {'name': 'Kim Kardashian', 'follower_count': 167, 'description': 'Reality TV personality and businesswoman', 'country': 'United States'},
    'account_H': {'name': 'Lionel Messi', 'follower_count': 149, 'description': 'Footballer', 'country': 'Argentina'},
    'account_I': {'name': 'Beyoncé', 'follower_count': 145, 'description': 'Musician', 'country': 'United States'},
    'account_J': {'name': 'Neymar', 'follower_count': 138, 'description': 'Footballer', 'country': 'Brasil'},
}


#Format the account data into printable format
def format_data(account):
    """Takes the account data and returns the printable format."""
    name = account['name']
    description = account['description']
    country = account['country']
    return f"{name}, a {description}, from {country}"

#check if user is correct
def check_answer(guess, a_followers, b_followers):
    """Takes the user guess and follower counts and returns if they got it right."""
    if a_followers > b_followers:
        return guess == 'A'
    else:
        return guess == 'B'
    
score = 0
game_should_continue = True
account_b = random.choice(list(data.values()))

while game_should_continue:
    
    #making account at position B become the next account at position A
    #Because account b at global scope is defined, then A == B, and generate a new B account
    account_a = account_b
    account_b = random.choice(list(data.values()))
    while account_a == account_b:
        account_b = random.choice(list(data.values()))

    print(f"Compare A: {format_data(account_a)}.")
    print("vs")
    print(f"Against B: {format_data(account_b)}.")

    #Ask user to guess
    user_guess = input("Who has more followers? Type 'A' or 'B': ").upper()


    #-Get follower count of each account
    a_follower_count = account_a['follower_count']
    b_follower_count = account_b['follower_count']
    #-If statement to check if user is correct
    is_correct = check_answer(user_guess, a_follower_count, b_follower_count)

    #give user feedback on their guess
    if is_correct:
        print("You got it right!")
    else:
        print("Sorry, that's wrong.")
        
    #track score
    if is_correct:
        score += 1
        print(f"Your current score is: {score}.")
    else:
        print(f"Your final score is: {score}.")
        game_should_continue = False

