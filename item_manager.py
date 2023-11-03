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
        for item in self.items:
            if item.name == item[0]:
                return "Item is already in Item Manager "
        self.items.append(item)

    def remove_item(self, item):
        pass

    def edit_item(self, old_item, new_item):
        pass

    def search_by_category(self, category):
        pass

    def search_by_perishable(self, perishable):
        pass

    def search_by_sell_price(self, sell_price):
        pass

    def apply_discount_to_items(self, names, discount):
        pass

    def purchase_available_items(self, names, is_member):
        pass

    def load_from_file(self, file_name):
        with open('sample_data.csv', 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                temp_item = Item(row['name'], row['category'], bool(row['perishable']),
                                int(row['stock']),float(row['sell_price']))
                self.add_item(temp_item)


    def save_to_file(self, file_name):
        pass


