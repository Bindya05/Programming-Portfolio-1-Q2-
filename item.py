class Item:

    def __init__(self, name, category, perishable, stock, sell_price):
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
        return ('Item("{}","{}",{},{},{})').format(self.name,
            self.category,self.perishable,self.stock,self.sell_price)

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


ob=Item("Strawberry Jam", "Food", True, 10, 0.99)

print(ob.__str__())
print(ob.__repr__())
