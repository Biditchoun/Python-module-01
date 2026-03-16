class SecurePlant:
    __count = 0

    def __init__(self: str, name: str, height: int, time: int):
        self.__name = name
        self.__height = height
        self.__time = time
        SecurePlant.__count += 1

    def get_info(self: str):
        print(self.__name + " (", end="")
        print(self.__height, end="")
        print("cm,", self.__time, "days)")

    def set_height(self: str, x: int):
        if (x < 0):
            print("Invalid operation attempted: height", x, end="")
            print("cm [REJECTED]\nSecurity: Negative height rejected")
        else:
            self.__height = x
            print("Height updated:", x, end="")
            print("cm [OK]")

    def set_age(self: str, x: int):
        if (x < 0):
            print("Invalid operation attempted: age", x, "days [REJECTED]")
            print("Security: Negative age rejected")
        else:
            self.__time = x
            print("Age updated:", x, "days [OK]")

    def get_height(self: str):
        return (self.__height)

    def get_age(self: str):
        return (self.__age)

    def get_name(self: str):
        return (self.__name)


if __name__ == "__main__":
    print("=== Garden Security System ===")
    plant1 = SecurePlant("Rose", 1, 10)
    print("Plant created: ", plant1.get_name())
    plant1.set_height(25)
    plant1.set_age(30)
    print("")
    plant1.set_height(-5)
    print("")
    print("Current plant: ", end="")
    plant1.get_info()
