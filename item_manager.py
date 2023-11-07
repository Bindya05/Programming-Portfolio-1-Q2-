from item import Item
import csv


class ItemManager:

    def __init__(self, items=None):
        self.items = []

    def get_items(self):
        return self.items

    def __str__(self):
        pass

    def __repr__(self):
        pass

    def add_item(self, item):
        for value in self.items:
            if value == item:
                return "Item is already in file"
        self.items.append(item)

    def remove_item(self, item):
        self.items.remove(item)

    def edit_item(self, old_item, new_item):
        index = self.items.index(old_item)
        self.items[index] = new_item

    def search_by_category(self, category):
        temp_items = []
        for item in self.items:
            item = item.split(",")
            if item[1] == category:
                temp_items.append(item)
        return temp_items

    def search_by_perishable(self, perishable):
        temp_items = []
        for item in self.items:
            item = item.split(",")
            item[2] = bool(item[2])
            if item[2] == perishable:
                temp_items.append(item)
        return temp_items

    def search_by_sell_price(self, sell_price):
        temp_items = []
        for item in self.items:
            item = item.split(",")
            item[4] = float(item[4])
            if item[4] == sell_price:
                temp_items.append(item)
        return temp_items

    def apply_discount_to_items(self, names, discount):
        pass

    def purchase_available_items(self, names, is_member):
        pass

    def load_from_file(self, file_name):
        with open(file_name, 'r') as file:
            next(file)
            for line in file:
                data = line.strip().split(',')
                name, category, perishable, stock, sell_price = data
                perishable = bool(perishable)
                stock = int(stock)
                sell_price = float(sell_price)
                item = Item(name, category, perishable, stock, sell_price)
                self.items.append(item.__str__())

    def save_to_file(self, file_name):
        pass


item_manager = ItemManager()
item_manager.load_from_file('sample_data.csv')
print(item_manager.get_items())
print(item_manager.search_by_perishable(True))
