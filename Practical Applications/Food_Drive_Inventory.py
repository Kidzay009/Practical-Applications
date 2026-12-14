choice_M = 0
options = ["0. View all Inventory", "1. Search Item", "2. Update Quantity", "3. Basket Calculator", "4. Top/Bottom-5", "5. Transaction Log", "6. Exit Program"]

while choice_M != 6:
    choice_M = 0
    
    print("What would you like to choose?")

    for i in options:
        print(i)

    try:
        choice_M = int(input("Choose 0-5 \n"))

    except ValueError:
        print("Choose a NUMBER")
        continue

    if choice_M == 0:
        grand_total = []
        total = 0
        with open("inventory.txt","r") as file:

            for line in file:

                item_data = line.strip().split(",")

                name = item_data[0]
                quantity = int(item_data[1])
                points = int(item_data[2])

                print(f"{name} | Quantity: {quantity} | Points: {points} | Cumulative Points: {quantity * points}\n") 
                grand_total.append ({quantity * points})

        for i in grand_total:
            i = int(next(iter(i)))
            total += i
            
        print(f"the total points are: {total}")

    elif choice_M == 1:
        search_Item = input("What item are you looking for? ")
        found = False
        with open("inventory.txt","r") as file:
        
            for line in file:
        
                item_data = line.strip().split(",")
        
                name = item_data[0]
                quantity = int(item_data[1])
                points = int(item_data[2])

                if search_Item.lower() == name.lower():
                    
                    print(f"{name} | Quantity: {quantity} | Points: {points} | Cumulative Points: {quantity * points}\n")

                    found = True

                    break

                elif search_Item.lower() in name.lower():

                    print(f"{name} | Quantity: {quantity} | Points: {points} | Cumulative Points: {quantity * points}\n")

                    break

            if found == False:
                print("WHAT ARE YOU LOOKING FOR?")

    elif choice_M == 2:
        inventory_Temp = []
        choice_In = input("Which Item would you like to change?")
        with open("inventory.txt","r") as file:
                    
            for line in file:
                    
                item_data = line.strip().split(",")
                    
                name = item_data[0]
                quantity = int(item_data[1])
                points = int(item_data[2])

                inventory_Temp.append(item_data)

        print(inventory_Temp)
                        
        
                    
           

