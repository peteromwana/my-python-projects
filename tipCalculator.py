print ("Welcome to the tip calculator!")
bill=float(input("What was the total bill? $"))
tip=float(input("What percentage tip will you like to leave as tip? 10 , 12 , 15 ?"))
split = float(input("How many people to split the bill ?"))
total=(((bill * tip)/100)+bill)/split
final_amount=round(total, 2)
print (f"Each person pays : ${final_amount}")

 