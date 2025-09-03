from shopping import flexible_shopper

my_shopping_list = {"milk": "1L", "eggs": 12, "bread": "whole wheat"}
flexible_shopper(**my_shopping_list)
# Is the same as: flexible_shopper(milk="1L", eggs=12, bread="whole wheat")