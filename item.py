class Item:

    def __init__(self, name, category, perishable, stock, sell_price):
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
        if not isinstance(sell_price, float) and round(sell_price, 2) == sell_price and sell_price <= 0:
            raise TypeError("sell_price should be a float to 2 decimal places")
        # Assigns all valid parameters to a variable names
        self.name = name
        self.category = category
        self.perishable = perishable
        self.stock = stock
        self.sell_price = sell_price

    def get_name(self):
        # Returns the name of an item to a user or other method
        return self.name

    def get_category(self):
        # Returns the category of an item to a user or other method
        return self.category

    def get_perishable(self):
        # Returns the perishable value of an item to a user or other method
        return self.perishable

    def get_stock(self):
        # Returns the stock of an item to a user or other method
        return self.stock

    def get_sell_price(self):
        # Returns the sell_price of an item to a user or other method
        return self.sell_price

    def __str__(self):
        # Returns string version of the item
        return f"Item({self.name},{self.category},{self.perishable},{self.stock},{self.sell_price})"

    def __repr__(self):
        # Returns a more detailed string version of the Item, showing data type
        return (f'Item(name = {self.name}, type= str '
                f'category = {self.category}, type = str '
                f'perishable = {self.perishable}, type = boolean '
                f'stock = {self.stock}, type = int '
                f'sell_price = {self.sell_price}, type = float)')

    def __eq__(self, other):
        # Checks if the two names are equal
        return self.name == other.name

    def __hash__(self):
        # Returns the hash value of a name
        return hash(self.name)


