# 1. First, we define the parent class UltimateSmoothie
class UltimateSmoothie:
    def __init__(self, **kwargs):
        self.ingredients = kwargs
        print("Creating the ultimate smoothie with:")
        for ingredient, amount in self.ingredients.items():
            print(f" - {amount} of {ingredient}")

# 2. Now we can create the child class that inherits from it
class MyAdvancedDrink(UltimateSmoothie):
    def __init__(self, superfood, **kwargs):
        super().__init__(**kwargs)
        self.superfood = superfood
        print(f"Adding a superfood: {superfood}")

my_drink = MyAdvancedDrink(
    superfood="spirulina",
    banana="1",
    milk="200ml",
    spinach="a handful"
)

print(f"\nFinal drink has superfood: {my_drink.superfood}")
print("All ingredients:", my_drink.ingredients)