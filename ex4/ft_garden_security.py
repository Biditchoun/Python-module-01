class SecurePlant:
    count = 0

    def __init__(self, name, height, time):
        self.name = name
        self.height = height
        self.time = time
        SecurePlant.count += 1

    def get_info(self):
        print(self.name + " (", end="")
        print(self.height, end="")
        print("cm,", self.time, "days)")

    def set_height(self, x):
        if (x < 0):
            print("Invalid operation attempted: height", x, end="")
            print("cm [REJECTED]\nSecurity: Negative height rejected")
        else:
            self.height = x
            print("Height updated:", x, end="")
            print("cm [OK]")

    def set_age(self, x):
        if (x < 0):
            print("Invalid operation attempted: age", x, "days [REJECTED]")
            print("Security: Negative age rejected")
        else:
            self.time = x
            print("Age updated:", x, "days [OK]")

    def get_height(self):
        return (self.height)

    def get_age(self):
        return (self.age)


if __name__ == "__main__":
    print("=== Garden Security System ===")
    plant1 = SecurePlant("Rose", 1, 10)
    print("Plant created: ", plant1.name)
    plant1.set_height(25)
    plant1.set_age(30)
    print("")
    plant1.set_height(-5)
    print("")
    print("Current plant: ", end="")
    plant1.get_info()
