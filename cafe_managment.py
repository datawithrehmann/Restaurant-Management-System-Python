def restaurant_managment():
    print ("_____WELCOME TO ALASKA RESTAURANT_____")
    print('''Pizza 1500\nBurger 590\nPasta 800\nSalad 400\nIce Cream 300''')
    Total_products = {"Pizza": 1500,
                      "Burger": 590,
                      "Pasta": 800,
                      "Salad": 400,
                      "Ice Cream": 300}
    total_order = 0
    item_1 = input("What would you like to order? \n")
    if item_1 in Total_products:
        print(f"Your order of ({item_1}) is added to your order list.")
        total_order += Total_products[item_1]
    else:
        print(f"Sorry, ({item_1}) is not available!")
    
    while True:
        item_2 = input("Would you like to order something else? Type (NO) to finish.\n")
        
        if item_2.upper() == "NO":
            print("Thank you for dining with us!")
            break
        else:
            total_order+= Total_products[item_2]
            
    print(f"Your Total Bill is ----- RS: {total_order}")  
restaurant_managment()