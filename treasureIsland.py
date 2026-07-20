print(r"""
                         _.--.
                     _.-"_:-'||
                 _.-"_.-::::'||
            _.-:"_.-::::::'  ||
          .'`-.-:::::::'     ||
         /.'`;|:::::::'      ||_
        ||   ||::::::'     _.;._'-._
        ||   ||:::::'  _.-!oo @.!-._'-.
        \'.  ||:::::.-!()oo @!()@.-'_.|
         '.'-;|:.-'.&$@.& ()$%-'o.'\U||
           `>'-.!@%()@'@_%-'_.-o _.|'||
            ||-._'-.@.-'_.-' _.-o  |'||
            ||=[] '-._.-\U/.-'    o |'||
            || '-.]=|| |'|      o  |'||
            ||      || |'|        _| ';
            ||      || |'|    _.-'_.-'
            |'-._   || |'|_.-'_.-'
             '-._'-.|| |' `_.-'
                  '-.||_/.-'""")
print("Welcome to Treasure Island .\n Your mission is to find the treasure")
direction = input("You are at a crossroad and there are only two choices ,Left and Right . Choose One ! \n").lower()

if direction =="right" :
    print ("Game over !")
if direction == "left" :
    river=input ("you come across a river . will you swim or wait for a boat\n").lower()
    if river =="swim":
        print ("Game over .  A crocodile attacked you")
    if river =="wait":
        door=input ("A boat pick you  up and now you are on the other side of the river. \n  \n On the other side you see a house with three door Red Yellow and Blue ..Pick one ! \n ").lower()
        if door =="red":
           print ("Game over !")
        if door =="Yellow":
           print ("Game over !")
        if door == "blue":
           print ("You win !")
        else :
            print ("please choose  red yellow or blue\n").lower()
    else :        
        print ("please choose swim or wait")      

else :        
        print ("please choose  left or right")            
