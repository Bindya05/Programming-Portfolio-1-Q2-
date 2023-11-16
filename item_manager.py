# Imports Item class from item.py, so it can be used when loading data from file
from item import Item
# Importing Csv in order to be able to load the file of data
import csv


# Creating the class for the Item Manager
class ItemManager:

    def __init__(self, items=None):
        # Creates an empty list that will contain the items loaded from file and created by Item class
        self.items = []

    def get_items(self):
        # Returns the list of items
        return self.items

    def __str__(self):
        temp_items = []
        # Goes through each item in the item list and append to a new temp list
        for item in self.items:
            temp_items.append([f"Name:{item.get_name()}, Category: {item.get_category()}, "
                               f"Perishable: {item.get_perishable()}, Stock: {item.get_stock()}, "
                               f"Sell Price: {item.get_sell_price()}"])
        return str(temp_items)

    def __repr__(self):
        # Return string version of items list
        return str(self.items)

    def add_item(self, item):
        # Goes through each item in the items list
        for value in self.items:
            # Checks if item is already in the file
            if value == item:
                return "Item is already in list"
            # If item isn't in the file it will add it to the items list
        self.items.append(item)

    def remove_item(self, item):
        # Checks if the item wanted to be removed is in items list
        if item not in self.items:
            # If not in the list, we raise an error
            raise ValueError("Item wanted to be removed isn't in list")
        else:
            # Will find and remove the item from the item list
            self.items.remove(item)

    def edit_item(self, old_item, new_item):
        # Checks if the item wanted to be edited is in the list
        if old_item not in self.items:
            # If not in list it raises an error
            raise ValueError("Item wanted to be edited isn't in list")
        else:
            # If it is in the list it finds the index of the item you want to edit
            index = self.items.index(old_item)
            # Edits the item in index to make it the new item
            self.items[index] = new_item

    def search_by_category(self, category):
        temp_items = []
        # Goes through each item the items list
        for n in self.items:
            # Searches for the category inputted into parameter to see if it matches with current items category
            if n.get_category() == category:
                # If the category matches it will add to the temporary list
                temp_items.append(n)
        # Returns all items with desired category
        return temp_items

    def search_by_perishable(self, perishable):
        temp_items = []
        # Goes through each item the items list
        for n in self.items:
            # Searches for the perishable value inputted into parameter to see if it matches with current items
            if n.get_perishable() == perishable:
                # If the perishable matches it will add to the temporary list
                temp_items.append(n)
        # Returns all items with desired perishable value
        return temp_items

    def search_by_sell_price(self, sell_price):
        temp_items = []
        # Goes through each item the items list
        for n in self.items:
            # Searches for the sell_price inputted into parameter to see if it matches with current items
            if n.get_sell_price() == sell_price:
                # If the sell_price matches it will add to the temporary list
                temp_items.append(n)
        # Returns all items with desired sell_price
        return temp_items

    def apply_discount_to_items(self, names, discount):
        # Goes through each item the items the names list
        for i in names:
            # Create variable edited to check if the value in names is in item list
            edited = False
            # Goes through each item the items list
            for n in self.items:
                # Checks that the name is equal to the one in names list
                if n.get_name() == i:
                    # If it is it will apply the discount and creat a new item with the discounted price
                    discounted_price = n.get_sell_price() - (n.get_sell_price() * (discount / 100))
                    new_item = Item(n.get_name(), n.get_category(), n.get_perishable(), n.get_stock(),
                                    round(discounted_price, 2))
                    # Then we use the edit_item method to edit this item so it now has the discounted price
                    self.edit_item(n, new_item)
                    edited = True
            # If after checking all items in items list the item is not edited we raise an error to user
            if not edited:
                raise ValueError("Item in names list not in item managers item list, unable to apply discount")



    def purchase_available_items(self, names, is_member):
        # Create null total
        total = 0
        # Goes through each item the items the names list
        for i in names:
            # Goes through each item the items list
            purchased = False
            for n in self.items:
                # Checks if the names match
                if n.get_name() == i:
                    # Makes sure stock isn't zero so that you can buy it
                    if n.get_stock() == 0:
                        # If stock is 0 we tell the user they cant buy it
                        print(f"Unable to buy {n.get_name} because there is none in stock")
                    else:
                        # Makes a new item with one less stock value
                        new_item = Item(n.get_name(), n.get_category(), n.get_perishable(), n.get_stock() - 1,
                                        n.get_sell_price())
                        # Edits list for the new item we created
                        self.edit_item(n, new_item)
                        # Add price to the total
                        total += n.get_sell_price()
                        purchased = True
            if purchased:
                raise ValueError("Item in names list not in item managers item list, unable to apply discount")


        # Checks if the user is a member which is passed in through the parameter
        if is_member:
            # Apply discount dependent on total amount bought
            if total >= 50:
                total -= total * 0.10
            else:
                total -= total * 0.5
        # Returns total to user
        return total

    def load_from_file(self, file_name):
        # Opens file which is inputted  by user through parameters
        with open(file_name, 'r') as file:
            data_reader = csv.reader(file)
            # Checks each row of the file and makes items of them. These items are added to items list
            for row in data_reader:
                item = Item(str(row[0]), str(row[1]), bool(row[2]), int(row[3]), float(row[4]))
                self.items.append(item)

    def save_to_file(self, file_name):
        # Opens file which is inputted  by user through parameters in write mode
        with open(file_name, 'w', newline='') as file:
            writer = csv.writer(file)
            # Writes each item in the list of items into the file on different lines
            for item in self.items:
                writer.writerow([item])
