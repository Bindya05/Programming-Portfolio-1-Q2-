from item import Item
import csv


class ItemManager:

    def __init__(self, items=None):
        self.items = []

    def get_items(self):
        return self.items

    def __str__(self):
        temp_items = []
        for item in self.items:
            temp_items.append([f"Name:{item.get_name()}, Category: {item.get_category()}, "
                               f"Perishable: {item.get_perishable()}, Stock: {item.get_stock()}, "
                               f"Sell Price: {item.get_sell_price()}"])

    def __repr__(self):
        return str(self.items)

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
        for n in self.items:
            if n.get_category() == category:
                temp_items.append(n)
        return temp_items

    def search_by_perishable(self, perishable):
        temp_items = []
        for n in self.items:
            if n.get_perishable() == perishable:
                temp_items.append(n)
        return temp_items

    def search_by_sell_price(self, sell_price):
        temp_items = []
        for n in self.items:
            if n.get_sell_price() == sell_price:
                temp_items.append(n)
        return temp_items

    def apply_discount_to_items(self, names, discount):
        for n in self.items:
            count = 0
            for i in names:
                if n.get_name() == i:
                    discounted_price = n.get_sell_price() - (n.get_sell_price() * (discount / 100))
                    new_item = Item(n.get_name(), n.get_category(), n.get_perishable(), n.get_stock(),
                                    round(discounted_price, 2))
                    self.edit_item(n, new_item)
            count += 1

    def purchase_available_items(self, names, is_member):
        total = 0
        count = 0
        for n in self.items:
            for i in names:
                if n.get_name() == i:
                    if n.get_stock() == 0:
                        print(f"Unable to buy {n.get_name} because there is none in stock")
                    else:
                        new_item = Item(n.get_name(), n.get_category(), n.get_perishable(), n.get_stock() - 1,
                                        n.get_sell_price())
                        self.edit_item(n, new_item)
                        total += n.get_sell_price()
            count += 1

        if is_member:
            if total >= 50:
                total -= total * 0.10
            else:
                total -= total * 0.5
        return total

    def load_from_file(self, file_name):
        with open(file_name, 'r') as file:
            data_reader = csv.reader(file)
            for row in data_reader:
                item = Item(str(row[0]), str(row[1]), bool(row[2]), int(row[3]), float(row[4]))
                self.items.append(item)

    def save_to_file(self, file_name):
        with open(file_name, 'w', newline='') as file:
            writer = csv.writer(file)
            for item in self.items:
                writer.writerow([item])
