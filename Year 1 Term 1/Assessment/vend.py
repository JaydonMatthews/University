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


# Main function that will contain the main program
def main():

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

    # Setting the current order number
    order_num = 1

    # Setting the current balance
    current_bal = 0

    change = 0.0

    # Setting the number of items bought
    num_items = 0

    # Setting the purchased items dict
    purchased_items = {}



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
            writer.writerow([item, f"£{info['price']:.2f}", info['quantity']])
        writer.writerow([])
        writer.writerow(["Discount", discount])
        writer.writerow(["Total Spent", f"£{money_spent:.2f}"])
        writer.writerow(["Remaining Balance", f"£{remaining_bal:.2f}"])
        writer.writerow(["Change Kept", f"£{change_kept:.2f}"])
        writer.writerow(["Change Returned", f"£{change:.2f}"])
        print(f"\nReceipt saved as {filename}")

# Runs the main function
if __name__ == "__main__":
    main()