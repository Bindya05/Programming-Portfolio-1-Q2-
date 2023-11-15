from item_manager import ItemManager, Item

# The creation of the item manager
item_manager = ItemManager()
item_manager.load_from_file('sample_data.csv')

print(item_manager.get_items())

print(item_manager.search_by_perishable(True))

print(item_manager.__repr__())

names = ["Bright Striped Strappy Midi Sundress","Green Textured Frill Sleeve Midi Dress"]


item_manager.apply_discount_to_items(names,10)

print(item_manager.purchase_available_items(names,False))

item_manager.save_to_file("test_file.csv")

