import random
rock="""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""
paper="""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""
scissors="""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
choices=[rock,paper,scissors]
comp=random.choice(choices)

fan=int(input ("What do you choose . Type 0 for ROCK  ,1 for PAPER  and  2  for SCISSORS "))
0==rock
1==paper
2==scissors
if fan == 0:
    print ("you"+rock)
elif fan==1:
    print("you"+paper)
elif fan==2:
    print("you"+scissors)

else:
    print("please input  0  ,  1   or   2  ")

print("Computer chose :\n"+comp)

if comp == rock and fan == 0 :
    print("Draw")
elif comp == rock and fan ==1:
    print ("You win ")
elif comp == rock and fan == 2:
    print ("Computer wins ")
elif comp == paper and fan == 0:
    print("Computer wins")
elif comp == paper and fan == 1:
    print ("Draw ")
elif comp == paper and fan == 2:
    print ("YOU WIN")
elif comp == scissors and fan ==0 :
    print("YOU WIN")

elif comp == scissors and fan == 1:
    print("COMPUTER WINS")
elif comp == scissors and fan == 2:
    print("DRAW")

    