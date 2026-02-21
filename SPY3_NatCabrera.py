from SPY2.NatCabrera import Animal 

class Duck(Animal):
    '''
    Purpose: 
        The purpose of this function is to demonstrate inheritence. The Duck, Fish and Zebrah inherit from the parent 
        class attributes and methods but then it can override them and/or have there own attributes and methods. 

    Paramaters: 
        Animal, the parent/abstract class for all classe. Within duck, beakcolor. Within fish, sizeinFt and caneat. 
        Within zebrah, iswild. The function then has objects and can print out class attributes via the attribues . 

    Return: 
        No returns

    '''
    def __init__(self, age, gender, beakcolor): 
        super().__init__(age, gender)
        self.beakcolor = beakcolor    
        
    def swim(self): 
        print("this duck swims")
        
    def quack(self): 
        print("this duck quacks")
        
    def __str__(self): 
        return f"This duck is {self.age} years old, is a {self.gender} and has a {self.beakcolor} beak color."

class Fish(Animal):
    
    def __init__(self, age, gender, sizeInFt, caneat):
        super().__init__(age, gender)
        self.__sizeInFt = sizeInFt
        self.__caneat = caneat
        
    def __swim(self):
        print("This fish swims")
        
    def __str__(self): 
        return f"This fish is {self.age} years old, is a {self.gender} is {self.__sizeInFt} feet long and can eat: {self.__caneat}."

class Zebra(Animal): 
    def __init__(self, is_wild, age, gender): 
        super().__init__(age, gender)
        self.is_wild = is_wild

    def run(self): 
        print("This Zebra runs")
        
    def __str__(self): 
        return f"This Zebra is {self.age} years old, is a {self.gender} and is wild: {self.is_wild}."
    
duck1 = Duck(5, "male", "yellow")
print(duck1)
duck1.swim()
duck1.quack()


duck2 = Duck(2, "female", "green")
print(duck2)
duck2.swim()
duck2.quack()

fish = Fish(3, "female", 1, True)
print(fish)

zebrah = Zebra(12, "male", True)
print(zebrah)
zebrah.run()



