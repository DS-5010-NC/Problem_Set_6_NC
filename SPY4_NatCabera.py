
from abc import ABC, abstractmethod

class Animal(ABC):
    '''
    Purpose: 
        This function's purpose is to demonstrate how abstract classes work. Specicially also with commanalities and implementations of methods. 
    
    Paramaters: Parameters are Animal, the abstract cass

    Return: This function returns the speak method.

    '''
    
    def __init__(self):
        pass
    
    @abstractmethod
    def speak(self):
        pass
        
    
class Cat(Animal):
    def speak(self):
        return "Meow"

class Dog(Animal):
    def speak(self):
        return "Woof"


animals =[Dog(), Cat()]

for animal in animals:
    print(animal.speak())