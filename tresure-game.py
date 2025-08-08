print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

direction = input("You need to make a choice, Avengeline Fox))). What direction do you wanna go? \"Left\" or \"Right\" ")

if direction == "Left":
    actions = input(
        "You've reached a lake and there is no other way to go. Will you wait for Jacks as you always do or you prefer to swim)? \"Wait\" or \"Swim\" ")
    if actions == "Wait":
        colored_door = input(
            "He came for you, lucky Little Fox. But now you are at the Wolf Hall. Choose the door. Red, Blue, Yellow, Purple, Green ")
        if colored_door == "Yellow":
            print("Congratulations! You won a game and found four stones for the Valory Arch.")
        elif colored_door == "Red":
            print("oops. You burned ny fire. Game Over.")
        elif colored_door == "Blue":
            print("You were very tasty. Beasts ate you. Game is Oveeer.")
        else:
            print("Game over")
    else:
        print("You've been attacked by trout. Goodbye.")
else:
    print("You fall into a hole. Sorry, game over.")
