import random as rd 
print("___________________Rock paper session game_______________________")
choices = ['r','p','s']
emoji = {
    'r': '🪨',
    'p': '📃',
    's': '✂️'
}

#user choice 
def get_user_choice():
    while True:
       user_choice = input("Rock , Paper ,Secission (r/p/s) : ").lower()
       if user_choice not in choices :
            print("Invalid choice !")
            continue
       else:
             break
    return user_choice

#winner chose
def get_win(user_choice,computer_choice): 
    win = ""
    if user_choice==computer_choice:
           print("tie!")
    elif ((user_choice=='r' and computer_choice=='s') or
        (user_choice=='s' and computer_choice=='p') or
        (user_choice=='p' and computer_choice=='r')):
            win = "You win"
    else:
            win = "Computer wins"    
    return win
def Display(user_choice,computer_choice):
    print(f"you chose {emoji[user_choice]}")
    print(f"computer chose {emoji[computer_choice]}")

def play_game():
    while True:
        user_choice = get_user_choice()
        computer_choice = rd.choice(choices)
        Display(user_choice,computer_choice)
        win = get_win(user_choice,computer_choice)
        print(win)
        continues = input("Continue(y/n) ?").lower()
        if continues == 'y':
            print("continue")
        elif continues == 'n':
            break
        else :
            print("innvalid choice!")
play_game()
    



     
