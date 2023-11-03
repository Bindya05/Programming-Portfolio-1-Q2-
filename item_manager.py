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
        #for item in self.items:
           # if item.name == item[0]:
               # return "Item is already in Item Manager "
        self.items.append(item)

    def remove_item(self, item):
        self.items.remove(item)

    def edit_item(self, old_item, new_item):
        index = self.items.index(old_item)
        self.items[index] = new_item

    def search_by_category(self, category):
        return [item for item in self.items if item.get_category() == category]

    def search_by_perishable(self, perishable):
        return [item for item in self.items if item.get_perishable() == perishable]

    def search_by_sell_price(self, sell_price):
        return [item for item in self.items if item.get_sell_price() == sell_price]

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
item_manager.search_by_perishable()

