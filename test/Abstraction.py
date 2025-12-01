from abc import ABC,abstractmethod

class Car(ABC):
    @abstractmethod
    def model(self):
        pass

    @abstractmethod
    def brand(self):
        pass

class Mers(Car):
    def model(self):
        pass