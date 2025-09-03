# def blend(ingredient1, ingredient2):
#     print(f"Blending {ingredient1} and {ingredient2}")

# # blend("banana", "milk")
# blend("banana", "milk", "strawberries", "spinach")


def ultimate_blender(*args):
    print("Blending whatever you gave me!")
    for ingredient in args:
        print(f"Added {ingredient} to the mix!")
    print("Your smoothie is ready!")

# ultimate_blender("banana", "milk", "strawberries", "spinach", "protein powder")