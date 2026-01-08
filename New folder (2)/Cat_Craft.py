"""This game allows users to interact with thaie cats.Cats can be fed, hit, and sent out at night. Information on cats are stored are presented to the user after each action. 

Mia Vacca-Robertson
400597094"""

from cat import Cat
import random

cats = []
#make a list to keep track of cats
jess = Cat("Jess")
cats.append(jess)
nathan = Cat("Nathan")
cats.append(nathan)
isaac = Cat ("Isaac")
cats.append(isaac)
#name all the cats and append them to the list

while True:
    for i in range (len(cats)):
        print(i+1,end=(". "))
        print(cats[i])
        #display cat's stats to the user
    print("\n1. Feed   2. Hit   3. Night   4. Quit")
    choice = input("Choice: ")
    #choose what action to preform
    try:
        choice = int(choice)
        #make sure an integer was input
        if choice <1 or choice > 4:
            print("That is not a valid answer\n")
            #make sure it was 1,2,3,or 4
        else:
            if choice == 4:
                print("Thanks for playing \n  /\_/\ \n (='.'=)")
                break
                #option 4 quits the game
            elif choice == 3:
                #option 3 sends all the cats out at night
                for i in range (len(cats)):
                    gift = cats[i-1].time()
                    if gift:
                        content = random.randint(1,2)
                        #gift is chosen at random
                        if content == 1:
                            content = "a mouse"
                        else:
                            content = "poo"
                        #a cat can give a gift of either poo or a mouse
                        print(gift + " left you a gift of " + content)
                        #tell the user who gave them a goft and what it was
            else:
                which = input("Which cat? ")
                #for feed and hit find out which cat they want
                try:
                    which = int(which)
                    #check an integer was input
                    if which <1 or which > 3:
                        print("That is not a valid answer\n")
                        #make sure they choose on of the three cats
                    else:
                        if choice == 1:
                            try:         
                                cats[which-1].feed()
                            except Exception as e:
                                print(e)
                        else:
                            cats[which-1].hit()
                except ValueError:
                    print("That is not a valid answer\n")
    except ValueError:
        print("That is not a valid answer\n")
    #if incorrect values are input restart
                    
    
        