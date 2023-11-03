from item import Item
import csv

items = []


with open('sample_data.csv','r') as file:
    csv_reader = csv.DictReader(file)
    for row in csv_reader:
        temp_item = Item(row['name'], row['category'], bool(row['perishable']), int(row['stock']), float(row['sell_price']))
        items.append(temp_item.__str__())

print(items)