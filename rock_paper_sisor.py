import random
while True:
    emojis = {'r':'🪨', 's':'✂️', 'p':'📃'}
    choices = ('r','p','s')
    user_choice = input('rock, paper, or sissor? (r/p/s): ').lower()
    if user_choice  not in choices:
        print('invalid choice')
        continue
    
    computer_choice = random.choice(choices)


    print(f'you chose {emojis[user_choice]}')
    print(f'computer chose {emojis[computer_choice]}')    

    if user_choice == computer_choice:
      print('tie')

    elif \
     (user_choice == 'r' and computer_choice == 's') or \
      (user_choice == 's' and computer_choice == 'p')   or \
      (user_choice == 'p' and computer_choice == 'r'):
        print('you win')
    else:
      print('you lose')   

    should_continue = input('continue? y/n: ').lower()
    if should_continue == 'n':
       break

 















# ask the user to make achoice
# if choice is not valid 
# print error
# let the computer to make achoice
# print achoice(emoji)
# determine the winner
# ask the userif they want to continue
# if not
