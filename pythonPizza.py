print ("Welcome to Python Pizza !")
bill =0
size = input("What size of pizza do you want? S, M or L:")
if size =="S" :
    print("small pizza is $10")
    bill+=10
elif size =="M":
    print("medium pizza is $20")
    bill+=20
elif size =="L":
    print ("large pizza is $ 30")
    bill+=30
else :
    print("please input either L , M or S")   
        
pepperoni = input("Do you want pepperoni on your pizza ? Y or N:")
if pepperoni =="Y":
    bill+=5
    print (f"your bill is ${bill}")
elif pepperoni =="N":
    print(f"your bill is ${bill}")
else :
    print("please input either Y or N")

extra_cheese = input("Do you want extra cheese ? Y or N: \n")
        
if extra_cheese == "Y":
                    bill+=5
                    print (f"your final bill is ${bill}")
elif extra_cheese =="N":
                 print(f"your final bill is ${bill}")
else :
            print("please input either Y or N")




