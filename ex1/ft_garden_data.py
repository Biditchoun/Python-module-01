class Plant:
    def __init__(self: str, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age


def display_info(plant: Plant):
    print(plant.name + ":", plant.height, end="")
    print("cm,", plant.age, "days old")


if __name__ == "__main__":
    rose = Plant("Rose", 25, 30)
    sunflower = Plant("Sunflower", 80, 45)
    cactus = Plant("Cactus", 15, 120)
    print("=== Garden Plant Registry ===")
    display_info(rose)
    display_info(sunflower)
    display_info(cactus)
