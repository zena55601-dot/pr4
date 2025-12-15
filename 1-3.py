from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass
    @abstractmethod
    def stop_engine(self):
        pass
class Car(Vehicle):
    def start_engine(self):
        return "Запуск двигателя машины."
    def stop_engine(self):
        return "Остановка двигателя машины."
class Bike(Vehicle):
    def start_engine(self):
        return "Запуск двигателя мотоцикла."
    def stop_engine(self):
        return "Остановка двигателя мотоцикла."
if __name__ == "__main__":
    car = Car()
    bike = Bike()
    print(car.start_engine())
    print(car.stop_engine())
    print(bike.start_engine())
    print(bike.stop_engine())