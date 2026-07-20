# print("Welcome to Treasure Island. \nYour mission is to find the treasure.\nYou're at a crossroad. Where do you want to go?")
# input("   Type "left" or "right"   )


height = int(input("input your height here: \n"))
bill = 0

if height >= 120 :
    # print ("you can ride the rollercoaster")
    age = int(input("What is your age \n"))
    if age <12 :
        bill = 5
        print ("Child tickets are  5$")
    elif age <19 :
        bill=7
        print ("Youth tickets are  $7")
    elif age >=45 and age<=55 :
         
        print("midlife crisis free")
    else :
        bill=12
        print("Adult tickets are $12")
    photo = input("Do you want a photo taken ? Type y for Yes and n for No \n")
    if photo == "y" :
        bill += 3
        print(f"your final bill is {bill}")
    if photo == "n" :
        print(f"your final bill is {bill}")


else:
    print("you are too short to ride ")

num = 10
if num ==2 or num ==10 or num == 3 :
    print (True)
else:
    print(False)