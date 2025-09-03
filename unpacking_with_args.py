from blender import ultimate_blender

my_list = ["banana", "milk", "spinach"]
# Without unpacking: blend_one_ingredient(my_list) -> tries to blend the whole list
ultimate_blender(*my_list) # This unpacks the list into separate arguments!
# Is the same as: ultimate_blender("banana", "milk", "spinach")