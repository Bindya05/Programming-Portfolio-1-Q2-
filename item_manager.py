# Imports Item class from item.py, so it can be used when loading data from file
from item import Item
# Importing Csv in order to be able to load the file of data
import csv


# Creating the class for the Item Manager
class ItemManager:
    """Creates an item manager that allows user to add, remove, edit and search for items. It also allows for
    purchase and discount of items and allows it to be saved from an external file"""

    def __init__(self, items=None):
        """
        This Method is used to create item list and initialise the class when an object is created
        :param items: Used to hold all items loaded from the file
        :type items: list
        """
        # Creates an empty list that will contain the items loaded from file and created by Item class
        self.items = []

    def get_items(self):
        """
        Returns the contents of the items list to the user
        :return: Returns the items of the ItemManager
        """
        # Returns the list of items
        return self.items

    def __str__(self):
        """
        This method returns the detailed string version of the items in item manager
        :return: Returns the string version of the items
        """
        temp_items = []
        # Goes through each item in the item list and append to a new temp list
        for item in self.items:
            temp_items.append([f"Name:{item.get_name()}, Category: {item.get_category()}, "
                               f"Perishable: {item.get_perishable()}, Stock: {item.get_stock()}, "
                               f"Sell Price: {item.get_sell_price()}"])
        return str(temp_items)

    def __repr__(self):
        """
        This method returns the string version of the list of items in item manager
        :return: Returns string of items
        """
        # Return string version of items list
        return str(self.items)

    def add_item(self, item):
        """
        This method adds a new item to the items list and will not add an item that already exists
        :param item: An instance of an item that we want to add
        :type: Item Object
        :return: Will return an error message if user trys to add an item that already exists
        """
        # Goes through each item in the items list
        for value in self.items:
            # Checks if item is already in the file
            if value == item:
                return "Item is already in list"
            # If item isn't in the file it will add it to the items list
        self.items.append(item)

    def remove_item(self, item):
        """
        This will remove an item from the items list, but first checks if it is in the list
        :param item: An instance of an item that we want to remove
        :type: Item Object
        :return: Will return an error message if user trys to remove an item that doesn't exist
        """
        # Checks if the item wanted to be removed is in items list
        if item not in self.items:
            # If not in the list, we raise an error
            raise ValueError("Item wanted to be removed isn't in list")
        else:
            # Will find and remove the item from the item list
            self.items.remove(item)

    def edit_item(self, old_item, new_item):
        """
        Will edit an item in item list by finding the old item and replacing it with the new
        :param old_item: Is an instance of the item we want to change
        :param new_item: Is an instance of the item we want to change the old item to
        :type: Item Object
        :return: Returns an error code to the user if the old item is not in the items list
        """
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
        """
        Searches for all items with the same category which is inputted by the user, and put them into a separate list
        which is returned to the user
        :param category: Is the category we want to search for in the items list
        :type: string
        :return: We return all the items of the category we are searching for to the user
        """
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
        """
        Searches for all items with the same perishable value which is inputted by the user, and put them into a
        separate list which is returned to the user
        :param perishable: Is the perishable value we want to search for in the items list
        :type: Boolean
        :return: We return all the items of the same perishable value we are searching for to the user
        """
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
        """
        Searches for all items with the same sell price which is inputted by the user, and put them into a
        separate list which is returned to the user
        :param sell_price: Is the sell price we want to search for in the items list
        :type: float
        :return: We return all the items of the same sell price we are searching for to the user
        """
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
        """
        This method will apply the desired discount to the sell price of all the desired items inputted through a
        list of their names. We check if the items are in the item managers item list then apply the discount and edit
        the items list to have the new discounted price instead using the edit_item method.
        :param names:
        :type: list
        :param discount:
        :type: integer
        :return: returns an error if the item we want to apply the discount to is not in the list
        """
        if discount > 50:
            raise ValueError("Discount can't be more than 50%")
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
        """
        This method allow the user to purchase items, in the process it removes one from stock and adds the sell price
        to the total. Once all items have been added to total it then checks if the user is a member, if so it will
        apply a discount based on total (50 or more will have a greater discount). Finally, it returns the total price
        to the user.
        :param names: Is a list of all the names the user wants to purchase
        :type: list
        :param is_member: A indicator of whether the user is a member or not
        :type: Boolean
        :return: Will return the total that would be paid for all items, with discount if the user is a member
        """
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
        """
        This loads the data for the items we want in the items list from a file which is inputted by the user using
        the parameter file_name
        :param file_name: Is the file name of the file that the user wants to load from
        :type: string
        """
        # Opens file which is inputted  by user through parameters
        with open(file_name, 'r') as file:
            data_reader = csv.reader(file)
            # Checks each row of the file and makes items of them. These items are added to items list
            for row in data_reader:
                item = Item(str(row[0]), str(row[1]), bool(row[2]), int(row[3]), float(row[4]))
                self.items.append(item)

    def save_to_file(self, file_name):
        """
        This method allows the user to save all the items in items list to a file which is inputted by the user using
        the parameter file_name
        :param file_name: Is the file name of the file that the user wants to save the items to
        """
        # Opens file which is inputted  by user through parameters in write mode
        with open(file_name, 'a', newline='') as file:
            writer = csv.writer(file)
            # Writes each item in the list of items into the file on different lines
            for item in self.items:
                temp_list = [item.get_name(),item.get_category(),item.get_perishable(),item.get_stock(),item.get_sell_price()]
                writer.writerow(temp_list)

