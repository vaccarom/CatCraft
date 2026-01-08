"""This code defines the class cat for the cat craft game it contains
functions to define, feed, and hit the cat and for turning it to night,
giving gifts and outputs
Mia Vacca-Robertson
400597094"""

import random

class Cat:
    """This class is for the cats in cat_craft. it keeps track of the
    cat's properties and runs the fucntions to alter them"""
    def __init__(self, name):
        """This function defines all of the cat's characteristics.
        after being born a cat has a name, is tame, alive, wild, with
        2 health points and 0 fish in it's belly"""
        self.__tame = "Wild"
        self.__life = "ALIVE"
        self.__name = name
        self.__health = 2.0
        self.__hunger = 0

    def feed(self):
        """This function deals with feeding cats. Only live cats can be
        fed. If a cat is overfed it dies. feeding a cat gives you a 50%
        chance of taming the cat and increases their health"""
        if self.__health == 0:
            #make sure cat is alive
            raise Exception("You cannot feed a dead cat")
        self.__hunger += 1
        #gain 1 fish in belly
        if self.__hunger > 3:
            # 4 fish kills a cat
            self.__health = 0
            self.__life = "DEAD"  
        else:
            tame = random.randint(1,2)
            #50% chance cat is tammed after being fed
            if tame == 1:
                self.__tame = "Tame"
        if (not self.__health +1 > 4) and self.__health > 0:
            #if cat is alive it gains 1 health capped at 4
            self.__health += 1
        elif self.__health > 0:
            self.__health = 4.0
            
    def hit(self):
        """This function deals with hitting the cats. A cat losses health
        when hit and can die. If a tame cat is hit it becomes wild again"""
        if self.__health <= 1.5:
            #cat losses 1.5 health when hit but cannot go below 0
            self.__health = 0
        else:
            self.__health -= 1.5
        if self.__health == 0:
            #if cats health hits 0 it dies
            self.__life = "DEAD"
        self.__tame = "Wild"
        #cats turn wild when hit
            
    def time(self):
        """This function deals with sending cats out at night. Tame cats
        bring back gifts. Cats consume one of the fish in their belly
        overnight. If a cat runs out of fish it becomes wild"""
        if self.__health > 0:
            def gift(self):
                """This function deals with detremining if a cat should
                give a gift. only tame cats with fish in their bellies give
                gifts."""
                if self.__hunger > 0 and self.__tame == "Tame":
                    #if a cat has a fish in its somach and is tame it returns a gift
                        return True
            if gift(self) == True:
                if self.__hunger > 0:
                    self.__hunger -= 1
                    #cat consumes a fish in its belly
                if self.__hunger == 0:
                    self.__tame = "Wild"
                    #if cat i out of fish it is automatically wild
                return self.__name
            else:
                if self.__hunger > 0:
                    self.__hunger -= 1
                    #cat loses a fish
                if self.__hunger == 0:
                    self.__tame = "Wild"
                    #cat becomes wild
                return False
            #does not give a gift

    
    def __str__(self):
        """This function returns all the information about the cats"""
        return (f"{self.__life} {self.__tame} Cat {self.__name}: {self.__health} health, {self.__hunger} fish")
    
        