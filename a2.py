"""
File Name: a2.py
Name: Curtis Edwards
Student ID: 101346818
"""

import random

bubble_gum = {
    "price": 0.50,
    "stock": 50
}
chocolate_bar = {
    "price": 2.00,
    "stock": 20
}
cotton_candy = {
    "price": 6.50,
    "stock": 8
}

sub_total = 0.0
done_shopping = False

print("\n* * * Welcome to Curtis' Candy Shop! * * *")
while not done_shopping:
    print("\n-----------------------------------------")
    print("Select a product number from this menu:\n",)
    print("   Product        Price    Stock")
    print("1. Bubble Gum     $0.50   ", bubble_gum["stock"])
    print("2. Chocolate Bar  $2.00   ", chocolate_bar["stock"])
    print("3. Cotton Candy   $6.50   ", cotton_candy["stock"])
    print("Press 4 when you are done!")
    print("-----------------------------------------")

    while True:
        user_selection = input("What are you buying? (enter a valid number)\n>> ")
        match user_selection:
            case "1":
                if bubble_gum["stock"] == 0:
                    print("Bubble Gum is out of stock.")
                else:
                    done_selection = False
                    print("How much Bubble Gum do you want? Stock:", bubble_gum["stock"])
                    while not done_selection:
                        selection_quantity = input(">> ")
                        try: # make sure input is valid
                            int(selection_quantity)
                        except:
                            print("Invalid input. Try again.")
                        else:
                            selection_quantity = int(selection_quantity)
                            if selection_quantity < 1 or selection_quantity > bubble_gum["stock"]:
                                print("Invalid amount. Try again.")
                            else:
                                print(selection_quantity, "piece(s) of gum have been selected.")
                                bubble_gum["stock"] -=  selection_quantity
                                sub_total += selection_quantity * bubble_gum["price"]
                                print("Current total is $" + str(sub_total))
                                done_selection = True
                    break
            case "2":
                if chocolate_bar["stock"] == 0:
                    print("Chocolate Bar is out of stock.")
                else:
                    done_selection = False
                    print("How many Chocolate Bar(s) do you want? Stock:", chocolate_bar["stock"])
                    while not done_selection:
                        selection_quantity = input(">> ")
                        try: # make sure input is valid
                            int(selection_quantity)
                        except:
                            print("Invalid input. Try again.")
                        else:
                            selection_quantity = int(selection_quantity)
                            if selection_quantity < 1 or selection_quantity > chocolate_bar["stock"]:
                                print("Invalid amount. Try again.")
                            else:
                                print(selection_quantity, "Chocolate Bar(s) have been selected.")
                                chocolate_bar["stock"] -=  selection_quantity
                                sub_total += selection_quantity * chocolate_bar["price"]
                                print("Current total is $" + str(sub_total))
                                done_selection = True
                    break
            case "3":
                if cotton_candy["stock"] == 0:
                    print("Cotton Candy is out of stock.")
                else:
                    done_selection = False
                    print("How much Cotton Candy do you want? Stock:", cotton_candy["stock"])
                    while not done_selection:
                        selection_quantity = input(">> ")
                        try: # make sure input is valid
                            int(selection_quantity)
                        except:
                            print("Invalid input. Try again.")
                        else:
                            selection_quantity = int(selection_quantity)
                            if selection_quantity < 1 or selection_quantity > cotton_candy["stock"]:
                                print("Invalid amount. Try again.")
                            else:
                                print(selection_quantity, "Cotton Candy/Candies have been selected.")
                                cotton_candy["stock"] -=  selection_quantity
                                sub_total += selection_quantity * cotton_candy["price"]
                                print("Current total is $" + str(sub_total))
                                done_selection = True
                    break
            case "4":
                done_shopping = True
                break
            case _:
                print("Invalid input. Try again.")


if sub_total >= 10:
    discount = random.randrange(5,11)
    subtotal_after_discount = sub_total - discount
    tax = sub_total * 0.13
    total = subtotal_after_discount + tax
    print("\nFinal invoice:")
    print("================================")
    print("Subtotal:                $", round(sub_total, 2))
    print("Discount:                $", round(discount, 2))
    print("Subtotal after discount: $", round(subtotal_after_discount, 2))
    print("Tax:                     $", round(tax, 2))
    print("--------------------------------")
    print("Total:                   $", round(total, 2))
    print("================================")
else:
    tax = sub_total * 0.13
    total = sub_total + tax
    print("\nFinal invoice:")
    print("================================")
    print("Subtotal:                $", round(sub_total, 2))
    print("Tax:                     $", round(tax, 2))
    print("--------------------------------")
    print("Total:                   $", round(total, 2))
    print("================================")
