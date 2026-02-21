from abc import ABC, abstractmethod
'''
1. 
    An abstract class is the base class and serves as the basis for all sub classes. 
    It defines attributes and methods the origin for all subclass methods. Concrete classes inherit from 
    the abstract class the parent class. Concrete classes can intatitate and make objects but the abstract class can not. 

2.
    When a class inherits from another class, the child class inherits access to the parents attributes and methods. 
    Additionally the child class can also create its own new attributes and methods within and 
    also alter/overide the parent ones.

'''
class Animal(ABC): 
    '''
    Purpose: 
        This function's purpose is to establish the abstract base class for the remaining concrete classes. 
        This function has age and gender as atrributes and has a ismammal and mate methods. 

    Paramaters: 
        Parameters are age and gender. 

    Return: 
        This does not return. 

    '''
    def __init__(self, age, gender):
        self.age = age
        self.gender = gender 

    def isMammal(self):
        print("It is a mammal")
        
    def mate(self): 
        print("It is a primate")
        
