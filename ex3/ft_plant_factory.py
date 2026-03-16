class Plant:
    count = 0

    def __init__(self: str, name: str, height: int, time: int):
        self.name = name
        self.height = height
        self.time = time
        Plant.count += 1

    def get_info(self: str):
        print(self.name + " (", end="")
        print(self.height, end="")
        print("cm,", self.time, "days)")

    def grow(self: str, x: int):
        self.height += x

    def age(self: str, x: int):
        self.time += x
        self.grow(x)


if __name__ == "__main__":
    plant1 = Plant("Rose", 25, 30)
    plant2 = Plant("Oak", 200, 365)
    plant3 = Plant("Cactus", 5, 90)
    plant4 = Plant("Sunflower", 80, 45)
    plant5 = Plant("Fern", 15, 120)
    print("=== Plant Factory Output ===")
    print("Created: ", end="")
    plant1.get_info()
    print("Created: ", end="")
    plant2.get_info()
    print("Created: ", end="")
    plant3.get_info()
    print("Created: ", end="")
    plant4.get_info()
    print("Created: ", end="")
    plant5.get_info()
    print("\nTotal plants created:", Plant.count)
