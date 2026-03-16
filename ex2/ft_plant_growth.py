class Plant:
    def __init__(self: str, name: str, height: int, time: int):
        self.name = name
        self.height = height
        self.time = time

    def get_info(self: str):
        print(self.name + ":", self.height, end="")
        print("cm,", self.time, "days old")

    def grow(self: str, x: int):
        self.height += x

    def age(self: str, x: int):
        self.time += x
        self.grow(x)


if __name__ == "__main__":
    plant = Plant("Rose", 25, 30)
    wanted_ageing = 6
    starting_height = plant.height
    print("=== Day 1 ===")
    plant.get_info()
    print("=== Day", wanted_ageing + 1, "===")
    plant.age(wanted_ageing)
    plant.get_info()
    print("Growth this week: +", end="")
    print(plant.height - starting_height, end="")
    print("cm")
