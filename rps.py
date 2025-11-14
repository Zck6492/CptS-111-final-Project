import random
bot_choice = random.choice(['rock', 'paper', 'scissors'])

while True:
    user_input = input('rock, paper, scissors [return to end]:')

    if user_input == '':
        print('game ended')
        break

    if user_input == bot_choice:
        print()
        print(f'player chose: {user_input}')
        print()
        print(f'bot chose: {bot_choice}')
        print()
        print('tie')

    elif user_input == 'rock' and bot_choice  == 'scissors':
        print()
        print(f'player chose: {user_input}')
        print()
        print(f'bot chose: {bot_choice}')
        print()
        print('you win')

    elif user_input == 'rock' and bot_choice  == 'paper':
        print()
        print(f'player chose: {user_input}')
        print()
        print(f'bot chose: {bot_choice}')
        print()
        print('you lose')

    elif user_input == 'paper' and bot_choice  == 'scissors':
        print(f'player chose: {user_input}')
        print(f'bot chose: {bot_choice}')
        print('you lose')

    elif user_input == 'paper' and bot_choice  == 'rock':
        print()
        print(f'player chose: {user_input}')
        print()
        print(f'bot chose: {bot_choice}')
        print()
        print('you win')

    elif user_input == 'scissors' and bot_choice  == 'paper':
        print()
        print(f'player chose: {user_input}')
        print()
        print(f'bot chose: {bot_choice}')
        print()
        print('you win')

    elif user_input == 'scissors' and bot_choice  == 'rock':
        print()
        print(f'player chose: {user_input}')
        print()
        print(f'bot chose: {bot_choice}')
        print()
        print('you loose')
