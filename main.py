class Car:
    def __init__(self, brand):
        self.brand = brand
        self.__speed = 0  # private attribute

    def set_speed(self, speed):
        if speed >= 0:
            self.__speed = speed
        else:
            print("Tezlik manfiy bo‘lishi mumkin emas")

    def get_speed(self):
        return self.__speed


# Test
car = Car("BMW")
car.set_speed(120)
print(car.get_speed())
