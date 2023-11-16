class Item:
    """Creates an item that will contain the name, category, perishable, stock and sell price of the item,
     checking each item so that it is a valid input. The class allows the user to get the value for all categories as well
     as print the item as a string using __str__ and __repr__ for a more in detail version. It also allows for the
     comparison of item names and the return of the hash value of the name"""
    def __init__(self, name, category, perishable, stock, sell_price):
        """

        :param name: Is the name of the Item we want to create
        :type: String
        :param category: Is the category of the Item we want to create
        :type: String
        :param perishable: Is the perishable value of the Item we want to create
        :type: Boolean
        :param stock: Is the stock value of the Item we want to create
        :type: Integer
        :param sell_price: Is the sell price of the Item we want to create
        :type: Float
        """
        # Test the validity of the parameters entered into item class
        # Checks if the name is a string, if not returns an error

        if not isinstance(name, str):
            raise TypeError("Name should be a String")
        if not isinstance(category, str):
            raise TypeError("Category should be a String")
        if not isinstance(perishable, bool):
            raise TypeError("Perishable should be a Boolean")
        if not isinstance(stock, int):
            raise TypeError("Stock should be a Integer")
        # Check if the stock is 0 or more because it is impossible to have negative items
        if stock < 0:
            raise ValueError("Stock shouldn't be negative")
        # Check if the sell price is a float and if it is rounded to 2 decimal places because prices can only go to
        # pence
        if isinstance(sell_price,int):
            sell_price = float(sell_price)
        if not isinstance(sell_price, float) or sell_price <= 0:
            raise TypeError("sell_price should be a float to 2 decimal places, that is greater than 0")
        # Assigns all valid parameters to a variable names
        self.name = name
        self.category = category
        self.perishable = perishable
        self.stock = stock
        self.sell_price = round(sell_price,2)

    def get_name(self):
        """
        Returns the name of the Item to the user
        :return: Returns name of item
        """
        # Returns the name of an item to a user or other method
        return self.name

    def get_category(self):
        """
        Returns the category of the Item to the user
        :return: Returns category of the item
        """
        # Returns the category of an item to a user or other method
        return self.category

    def get_perishable(self):
        """
        Returns the perishable value of the Item to the user
        :return: Returns perishable value of item
        """
        # Returns the perishable value of an item to a user or other method
        return self.perishable

    def get_stock(self):
        """
        Returns the stock of the Item to the user
        :return: Returns stock of value
        """
        # Returns the stock of an item to a user or other method
        return self.stock

    def get_sell_price(self):
        """
        Returns the sell price of the Item to the user
        :return: Returns sell price of item
        """
        # Returns the sell_price of an item to a user or other method
        return self.sell_price

    def __str__(self):
        """
        Will create a string representation of the item. This is used in the item manager
        :return: Returns the string representation of item
        """
        # Returns string version of the item
        return f"Item({self.name},{self.category},{self.perishable},{self.stock},{self.sell_price})"

    def __repr__(self):
        """
        Will create a detailed string representation of the item including each parameters data type
        :return: returns string representation of item
        """
        # Returns a more detailed string version of the Item, showing data type
        return (f'Item(name = {self.name}, type= str '
                f'category = {self.category}, type = str '
                f'perishable = {self.perishable}, type = boolean '
                f'stock = {self.stock}, type = int '
                f'sell_price = {self.sell_price}, type = float)')

    def __eq__(self, other):
        """
        Will check if the name of the item is equal to the another items name
        :param other: Is a name that the item will compair its name to
        :type: String
        :return: Returns a Boolean value to show the user if the two names are equal
        """
        # Checks if the two names are equal
        return self.name == other.name

    def __hash__(self):
        """
        Returns the hash value of the name of the item
        :return: Returns the hash value of the name of the item
        """
        # Returns the hash value of a name
        return hash(self.name)

