class Plant:
    def __init__(self: str, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age

    def print_info(self: str):
        print(self.name, "(" + self.family + "):", self.height, end="")
        print("cm,", self.age, "days, ", end="")
        if (self.family == "Flower"):
            print(self.colour + " color\n" + self.name, end="")
            if (self.blooming):
                print(" is blooming beautifully!")
            else:
                print(" has not bloomed yet.")
        elif (self.family == "Tree"):
            print(self.trunk_diameter, end="")
            print("cm diameter\n" + self.name, end="")
            if (self.shade > 0):
                print(" provides", self.shade, "square meters of shade")
            else:
                print(" provides an unknown amount of shade")
        elif (self.family == "Vegetable"):
            print(self.harvest_season, "harvest")
            print(self.name + " is rich in " + self.nutrition_value)


class Flower(Plant):
    def __init__(self: str, name: str, height: int, age: int, colour: str):
        super().__init__(name, height, age)
        self.family = "Flower"
        self.colour = colour
        self.blooming = 0

    def bloom(self: str):
        self.blooming = 1


class Tree(Plant):
    def __init__(self: str, name: str, height: int, age: int, trunk: int):
        super().__init__(name, height, age)
        self.family = "Tree"
        self.trunk_diameter = trunk
        self.shade = -1

    def produce_shade(self: str, shade: int):
        self.shade = shade


class Vegetable(Plant):
    def __init__(self: str, name: str, height: int,
                 age: int, harvest: str, nutrition: str):
        super().__init__(name, height, age)
        self.family = "Vegetable"
        self.harvest_season = harvest
        self.nutrition_value = nutrition


if __name__ == "__main__":
    plant1 = Flower("Rose", 25, 30, "red")
    plant1.bloom()
    plant2 = Flower("Myosotis", 25, 20, "white")
    plant3 = Tree("Oak", 500, 1825, 50)
    plant3.produce_shade(78)
    plant4 = Tree("Weeping willow", 2500, 14600, 100)
    plant5 = Vegetable("Tomato", 80, 90, "summer", "vitamin C")
    plant6 = Vegetable("Carrot", 28, 150, "autumn", "taste")
    print("=== Garden Plant Types ===\n")
    plant1.print_info()
    print("")
    plant3.print_info()
    print("")
    plant5.print_info()
    print("")
    plant2.print_info()
    print("")
    plant4.print_info()
    print("")
    plant6.print_info()
    print("")
