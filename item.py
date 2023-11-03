class Item:

    def __init__(self, name, category, perishable, stock, sell_price):
        if not isinstance(name, str):
            raise TypeError("Name should be a String")
        if not isinstance(category, str):
            raise TypeError("Category should be a String")
        if not isinstance(perishable, bool):
            raise TypeError("Perishable should be a Boolean")
        if not isinstance(stock, int):
            raise TypeError("Stock should be a Integer")
        if stock < 0:
            raise ValueError("Stock shouldn't be negative")
        if not isinstance(sell_price, float) and round(sell_price, 2) == sell_price:
            raise TypeError("sell_price should be a float to 2 decimal places")
        self.name = name
        self.category = category
        self.perishable = perishable
        self.stock = stock
        self.sell_price = sell_price

    def get_name(self):
        return self.name

    def get_category(self):
        return self.category

    def get_perishable(self):
        return self.perishable

    def get_stock(self):
        return self.stock

    def get_sell_price(self):
        return self.sell_price

    def __str__(self):
        return f"Item: {self.name}, Category: {self.category}, Perishable: {self.perishable}, Stock: {self.stock}, Sell Price: {self.sell_price}"

    def __repr__(self):
        return (f'Item(name = "{self.name}", type= str '
                f'category = "{self.category}", type = str '
                f'perishable = "{self.perishable}", type = boolean '
                f'stock = "{self.stock}", type = int '
                f'sell_price = "{self.sell_price}", type = float)')

    def __eq__(self, other):
        return self.name == other.name

    def __hash__(self):
        return hash(self.name)

# ob=Item("Strawberry Jam", "Food", True, 10, 0.99)

# print(ob.__str__())
# print(ob.__repr__())
