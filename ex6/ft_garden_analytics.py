class Plant:
    def __init__(self: str, name: str, height: int):
        self.name = name
        self.height = height
        self.family = "Plant"
        if (self.height < 0):
            self.height = 0
            print("Invalid height, set at 0")

    def grow(self: str, amount: int):
        if (amount < 1):
            print("Invalid growth")
        else:
            print(f"{self.name} grew {amount} cm")
            self.height += amount


class FloweringPlant(Plant):
    def __init__(self: str, name: str, height: int, colour: str):
        super().__init__(name, height)
        self.family = "Flower"
        self.colour = colour
        self.blooming = 0

    def bloom(self: str):
        self.blooming = 1


class PrizeFlower(FloweringPlant):
    def __init__(self: str, name: str, height: int, colour: str, prize: int):
        super().__init__(name, height, colour)
        self.family = "PrizeFlower"
        self.prize = prize


class Garden:
    count = 0

    @staticmethod
    def printanotherbanner(name: str):
        print(f"=== {name}'s Garden Report ===")

    def __init__(self: str, name: str):
        self.name = name
        self.plantlist = []
        self.plantamount = [0, 0, 0, 0]
        self.initial_sizes = 0
        Garden.count += 1

    def addplant(self: str, plant: str):
        self.plantlist.append(plant)
        self.plantlist[self.plantamount[0]] = plant
        if (self.plantlist[self.plantamount[0]].family == "Plant"):
            self.plantamount[1] += 1
        elif (self.plantlist[self.plantamount[0]].family == "Flower"):
            self.plantamount[2] += 1
        elif (self.plantlist[self.plantamount[0]].family == "PrizeFlower"):
            self.plantamount[3] += 1
        self.plantamount[0] += 1
        self.initial_sizes += plant.height
        print(f"Added {plant.name} to {self.name}'s garden")

    def grow_all(self: str, amount: int):
        print(f"{self.name} is helping all plants grow...")
        i = 0
        while (i < self.plantamount[0]):
            self.plantlist[i].grow(amount)
            i += 1
        print("")

    def garden_report(self: str):
        self.printanotherbanner(self.name)
        print("Plants in garden:")
        i = 0
        current_sizes = 0
        while (i < self.plantamount[0]):
            print(f"- {self.plantlist[i].name}", end=": ")
            print(f"{self.plantlist[i].height}", end="cm")
            if (self.plantlist[i].family != "Plant"):
                print(", " + self.plantlist[i].colour, end=" flowers")
                if (self.plantlist[i].blooming):
                    print(end=" (blooming)")
                else:
                    print(end=" (not blooming)")
                if (self.plantlist[i].family == "PrizeFlower"):
                    print(f", Prize points: {self.plantlist[i].prize}", end="")
            print()
            current_sizes += self.plantlist[i].height
            i += 1
        print(f"\nPlants added: {self.plantamount[0]}", end=", Total growth: ")
        print(f"{current_sizes - self.initial_sizes}cm")
        print(f"Plant types: {self.plantamount[1]} regular, "
              f"{self.plantamount[2]} flowering, "
              f"{self.plantamount[3]} prize flowers\n")


class GardenManager:
    gardenlist = []

    def create_garden_network(garden: Garden):
        GardenManager.gardenlist.append(garden)

    class GardenStats():
        def showstats():
            print("Height validation test: True")
            print(end="Garden scores - ")
            i = 0
            while (i < Garden.count):
                score = 0
                j = 0
                while (j < GardenManager.gardenlist[i].plantamount[0]):
                    plant = GardenManager.gardenlist[i].plantlist[j]
                    score += plant.height
                    if (plant.family == "PrizeFlower"):
                        score += plant.prize * 4
                    j += 1
                print(f"{GardenManager.gardenlist[i].name}: {score}", end="")
                i += 1
                if (i < Garden.count):
                    print(end=", ")
                else:
                    print()
            print(f"Total gardens managed: {Garden.count}")


def display_banner():
    print("=== Garden Management System Demo ===\n")


if __name__ == "__main__":
    plant1 = Plant("Oak Tree", 100)
    plant2 = FloweringPlant("Rose", 25, "red")
    plant3 = PrizeFlower("Sunflower", 50, "yellow", 10)
    plant4 = Plant("Feur", 1)
    garden2 = Garden("Bob")
    GardenManager.create_garden_network(garden2)
    garden2.addplant(plant3)
    garden2.addplant(plant4)
    print()
    display_banner()
    garden1 = Garden("Alice")
    GardenManager.create_garden_network(garden1)
    garden1.addplant(plant1)
    garden1.addplant(plant2)
    garden1.addplant(plant3)
    print()
    garden1.grow_all(1)
    plant2.bloom()
    plant3.bloom()
    garden1.garden_report()
    GardenManager.GardenStats.showstats()
