def flexible_shopper(**kwargs):
    print("Going shopping! My list:")
    for item, quantity in kwargs.items():
        print(f" - {quantity} of {item}")
    print("Done!")

# flexible_shopper(milk="1L", eggs=12, bread="whole wheat", apples=5, cheese="200g")






# def shop(milk, eggs, bread):
#     print(f"Buying {milk}")
#     print(f"Buying {eggs}")
#     print(f"Buying {bread}")

# shop(milk="1L", eggs=12, bread="whole wheat")