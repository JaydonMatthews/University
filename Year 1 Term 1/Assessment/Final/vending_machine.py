import csv

# Class to define the vending machine
class vending_machine:
    def __init__(self, item, price, stock):
        self.item = item
        self.price = price
        self.stock = stock

    # Reduces stock of the product bought and displays a message
    def buy(self):
        if self.stock > 0:
            self.stock -= 1
            return f"Purchased {self.item} for"


# Setting the current order number
order_num = 0

# Main function that will contain the main program
def main():

    # Allows for the incrementation of the order number
    global order_num

    # Initialising the class objects
    water = vending_machine("Water", 1.20, 5)
    soda = vending_machine("Soda", 1.50, 5)
    chocolate = vending_machine("Chocolate", 2.50, 5)
    crisps = vending_machine("Crisps", 1.40, 5)
    sandwich = vending_machine("Sandwich", 3.80, 5)

    # Putting the items into a dict to be used to access the class objects
    items = {
        "water": water,
        "soda": soda,
        "chocolate": chocolate,
        "crisps": crisps,
        "sandwich": sandwich
    }

    item_list = list(items.keys())

    # Setting the current balance
    current_bal = 0

    change = 0.0

    # Setting the number of items bought
    num_items = 0

    # Setting the purchased items dict
    purchased_items = {}

    # A while loop to keep the code from stopping if there is an error and to allow the user to keep inputting coins until finished
    while True:

        # Diplays the users current balance
        print(f"Current Balance: £{current_bal:.2f}")

        # Allows the user to input the amount they want
        inserted_coins = input("Insert coin (£2, £1, 50p or 20p) or type done to continue: ")

        # Changes the input into float numbers (if they aren't already) and adds them to current_bal
        if inserted_coins in ("2", "1", "0.5", "0.2", "£2", "£1", "50p", "20p"):
            # Making sure there is only numbers
            coin = inserted_coins.replace("£", "").replace("p", "")
            if float(coin) > 2:
                coin_value = float(coin) / 100
                print(coin_value)
            
            else:
                # Making the value a float as the numbers are money
                coin_value = float(coin)

            # Adds the coin entered to current_bal
            current_bal += coin_value
            # Rounding it to get rid of any uneeded decimals
            current_bal = round(current_bal , 2)

        # Stops this loop (for entering coins)
        elif inserted_coins.lower() == "done":
            total_balance = current_bal
            break

        # Stops the code from breaking and shows the user they have inputted invalid data
        elif inserted_coins not in ("2", "1", "0.5", "0.2", "£2", "£1", "50p", "20p"):
            # An error message to help guide the user
            print("Please insert a valid coin!")

    # A while loop to keep the code from stopping if there is an error and to allow the user to keep purchasing items until finished
    while True:

        # Showing all the available options
        print("---Vending Machine---",
              f"\n1. {water.item} - £{water.price:.2f} - In stock: {water.stock}",
              f"\n2. {soda.item} - £{soda.price:.2f} - In stock: {soda.stock}",
              f"\n3. {chocolate.item} - £{chocolate.price:.2f} - In stock: {chocolate.stock}",
              f"\n4. {crisps.item} - £{crisps.price:.2f} - In stock: {crisps.stock}",
              f"\n5. {sandwich.item} - £{sandwich.price:.2f} - In stock: {sandwich.stock}",
              "\n---------------------")

         # Diplays the users current balance
        print(f"Current Balance: £{current_bal:.2f}")

        # Allows the user to purchase something or quit
        purchase = input("Select an item (name or number) or type done to quit: ")

        # If done is selected start running the end part of the code
        if purchase.lower() == "done":

            # Set remaining_bal as current_bal
            remaining_bal = current_bal

            # Calculate the total amount spent
            money_spent = total_balance - current_bal

            # If statement to figure out how much of a discount the user gets based on money spent/number of items bought
            if money_spent > 7:
                discount = "15%"
                remaining_bal += money_spent * 0.15

            elif money_spent > 5:
                discount = "10%"
                remaining_bal += money_spent * 0.10

            elif num_items == 3:
                discount = "5%"
                remaining_bal += money_spent * 0.05

            else:
                discount = "0%"

            # If statement to see if the number of items the user bought is odd and they spent more than £2
            if num_items % 2 != 0 and money_spent > 2:
                remaining_bal += 1

            # Increasing the order number
            order_num += 1

            # The remainging amount of money
            remaining = remaining_bal

            # Loops through all the coins to work out how much change the user can receive
            for coin in [2.00, 1.00, 0.50, 0.20]:
                while remaining >= coin - 0.001:
                    remaining -= coin
                    # Calaculating the change
                    change += coin 

            # Removes any uneeded decimals
            change = round(change, 2)

            # Removes any uneeded decimals
            change_kept = round(remaining, 2)

            # Shows all the information about the user order and displays it in the terminal
            print("\nOrder Summary"
              f"\nOrder Number: {order_num}"
              f"\nItems Bought: {purchased_items}"
              f"\nDiscount: {discount}"
              f"\nTotal Spent: £{money_spent:.2f}"
              f"\nRemaining Balance: £{remaining_bal:.2f}"
              f"\nChange Kept: £{change_kept:.2f}"
              f"\nChange Returned: £{change:.2f}")
            
            # Runs the function to create a CSV file of all this information
            write_receipt(order_num, purchased_items, discount, money_spent, remaining_bal, change_kept, change)

            # A loop to make sure the user can only enter yes or no
            while True:
                
                # Try except block to make sure the user enter the correct information
                try:
                    # An input to decide whether to end the code or run it again
                    next_cust = str(input("Would you like to move onto the next customer (yes or no)? "))
                    next_cust = next_cust.lower()

                    # Allows the user to move onto the next customer
                    if next_cust in ("yes", "y"):
                        # Re-runs the code
                        main()
                        break
                    
                    # Allows the user to end the program
                    elif next_cust in ("no", "n"):
                        # Ends the program
                       exit()

                    else:
                       # Forces the except block to run
                        raise ValueError
                    
                # If the user doesn't enter the correct information
                except ValueError:
                    
                    # An error message to help guide the user
                    print("Please enter either yes or no!")
        
        # If the input is not done but still valid
        elif purchase.lower() in item_list or (purchase.isdigit() and int(purchase) in (1, 2, 3, 4, 5)):

            # Turns the purchase into a number to allow to be used for indexing
            if not purchase.isdigit():
                for i in range(len(item_list)):
                    index_purchase = item_list[i]
                    if index_purchase == purchase:
                        purchase = i + 1
                        break
            
            # Finding out what item was selected using indexing
            if int(purchase):
                purchase = int(purchase)
                purchase -= 1
                purchase = item_list[purchase]
                selected_item = items[purchase]

                # Checking if there is stock available
                if selected_item.stock == 0:
                    
                    # An error message to help guide the user
                    print("Sorry this item is no longer in stock!")

                else:

                    # Makes sure the user has enough money for the purchase
                    if current_bal < selected_item.price:

                        # An error message to help guide the user
                        print("Insuffcient funds!")

                    # If the item is in stock and the user has enough money this will run
                    else:

                        # Increase the number of items purchased (used foe discounts)
                        num_items += 1

                        # Updating the current balace
                        current_bal -= selected_item.price

                        # Adding the purchased item to the list of bought items
                        if selected_item.item in purchased_items:
                            purchased_items[selected_item.item]["quantity"] += 1

                        else:
                            # Adding the purchased item to the list of bought items
                            purchased_items[selected_item.item] = {"price": selected_item.price, "quantity": 1}

                        # Showing the user what they bought and for what price
                        print(f"{selected_item.buy()} £{selected_item.price:.2f}")

        else:
            # An error message to help guide the user
            print("Please enter a valid item!")
        

# The function that creates the CSV file containing the data
def write_receipt(order_num, purchased_items, discount, money_spent, remaining_bal, change_kept, change):
    # Creating the files name
    filename = f"receipt_{order_num}.csv"

    # Opening/Creating the file
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        # Adding the data into the file onto different lines
        writer.writerow(["Order Number", order_num])
        writer.writerow(["Item", "Price", "Quantity"])
        for item, info in purchased_items.items():
            writer.writerow([item, f"GBP {info['price']:.2f}", info['quantity']])
        writer.writerow([])
        writer.writerow(["Discount", discount])
        writer.writerow(["Total Spent", f"GBP {money_spent:.2f}"])
        writer.writerow(["Remaining Balance", f"GBP {remaining_bal:.2f}"])
        writer.writerow(["Change Kept", f"GBP {change_kept:.2f}"])
        writer.writerow(["Change Returned", f"GBP {change:.2f}"])
        print(f"\nReceipt saved as {filename}\n")

# Runs the main function
if __name__ == "__main__":
    main()