# Imports ABC and abstractmethod to build an abstract class
from abc import ABC, abstractmethod

# Abstract class: can't create objects from it, it only defines the structure
class Shape(ABC):

    # Abstract method: every child class must write its own version of area
    @abstractmethod
    def area(self):
        pass