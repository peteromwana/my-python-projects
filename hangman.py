import random
# stages = [
#     """
#      +---+
#      |   |
#          |
#          |
#          |
#          |
#     =========
#     """,

#     """
#      +---+
#      |   |
#      O   |
#          |
#          |
#          |
#     =========
#     """,

#     """
#      +---+
#      |   |
#      O   |
#      |   |
#          |
#          |
#     =========
#     """,

#     """
#      +---+
#      |   |
#      O   |
#     /|   |
#          |
#          |
#     =========
#     """,

#     """
#      +---+
#      |   |
#      O   |
#     /|\  |
#          |
#          |
#     =========
#     """,

#     """
#      +---+
#      |   |
#      O   |
#     /|\  |
#     /    |
#          |
#     =========
#     """,

#     """
#      +---+
#      |   |
#      O   |
#     /|\  |
#     / \  |
#          |
#     =========
#     """
# ]
d_list=["rope","car","bottle","window"]
r_word=random.choice(d_list)
print(r_word)
w_length=len(r_word)
placeholder=""
for char in range (0,w_length):
    placeholder+="_"
print(placeholder)
game_over=False
correct_letter=[]

while not game_over :
    display=""
    lives=6
    guess=(input("Guess A Letter: ")).lower()

    for letter in r_word:
        if letter == guess :
            display+=guess
            correct_letter.append(guess)
        elif letter in correct_letter:
            display+=letter
        else :
            display+="_" 
            lives-=1
    if lives ==0 :
                game_over=True
                print("you lose")
    game_over="_"not in display
    print(display) 
    print(lives)     
      