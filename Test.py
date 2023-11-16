from item_manager import ItemManager, Item

# Creation of a valid object instance of Item class
item1 = Item("Photo of Jemma", "Image", False, 1, 100)

# Proof of invalid inputs into Item class Parameters
# Proof of invalid entry due to invalid name type
item2 = Item(1, "Image", False, 1, 100)
# Proof of invalid entry due to invalid category type
item3 = Item("Photo of Jemma", 1, False, 1, 100)
# Proof of invalid entry due to invalid perishable type
item4 = Item("Photo of Jemma", "Image", 1, 1, 100)
# Proof of invalid entry due to invalid stock value (less than 0)
item5 = Item("Photo of Jemma", "Image", False, -1, 100)
# Proof of invalid entry due to invalid stock type
item6 = Item("Photo of Jemma", "Image", False, 1.1, "test")
# Proof of invalid entry due to invalid sell price value ( sell_price <= 0)
item7 = Item("Photo of Jemma", "Image", False, 1, -1)
# Proof of invalid entry due to invalid sell price type
item8 = Item("Photo of Jemma", "Image", False, 1, "priceless")
# Sell price boundary test
item9 = Item("Photo of Jemma", "Image", False, 1, 0.01)
print(item9.get_sell_price())
# Sell price invalid (less than or equal to 0)
item10 = Item("Photo of Jemma", "Image", False, 1, 0)

# Proof of all get functions for Item Class
print(item1.get_name())  # Result should be Photo of Jemma
print(item1.get_category())  # Result should be Image
print(item1.get_perishable())  # Result should be False
print(item1.get_stock())  # Result should be 1
print(item1.get_sell_price())  # result should be 100

# Proof of __str__ and __repr__
print(item1.__str__())  # Result should be Item(Photo of Jemma,Image,False,1,100)
print(item1.__repr__())  # Result should be Item(name = Photo of Jemma, type= str category = Image, type = str
# perishable = False, type = boolean stock = 1, type = int sell_price = 100, type = float)

# Proof of __eq__ and __hash__
print(item1.__eq__(item1))
test_item = Item("Brit Barbie", "Video Tape", False, 10, 10)
print(item1.__eq__(test_item))
print(item1.__hash__())

# The creation of the item manager
item_manager = ItemManager()
# Test for the get_items (At this point empty)
print(item_manager.get_items())
# Test for loading all data from the sample file into the item list
print(item_manager.load_from_file('sample_data.csv'))
# Test of __str__ and __repr__
print(item_manager.__str__())  # Result should be
print(item_manager.__repr__())  # Result should be
# Proof that the items from the file has been loaded to items list and that get_items() funtion works
print(item_manager.get_items())

# Test for add_item (Valid)
item_manager.add_item(Item("Jemma's Sofa", "Furniture", False, 2, 5))
# Test for item that already exists (Invalid)
item_manager.add_item(Item("Bright Striped Strappy Midi Sundress", "Clothing", False, 66,
                           6.72))
# Test for remove item, This should raise an Error because this item isn't in the list
item_manager.remove_item(Item("test", "test", False, 1, 1))

# This shows a valid removal of an item
print(item_manager.get_items())
item_manager.remove_item(Item("4 Frozen Baked Jacket Potatoes", "Grocery - Frozen", True, 47,
                              7.36))
print(item_manager.get_items())
# Test for edit item
# Test for a valid item wanted to be edited
item_manager.edit_item(Item("Zog by Julia Donaldson", "Books - Paperback", False, 19,
                            9.32),
                       Item("Oasish - The Book", "Books - Paperback", False, 26,
                            26.26))
# Test for invalid item wanted to be edited (Item isn't in list)
item_manager.edit_item(Item("Test", "Books - Paperback", False, 19, 9.32),
                       Item("Oasish - The Book", "Books - Paperback", False, 26,
                            26.26))

# Test for all search values
print(item_manager.search_by_category("Clothing"))
print(item_manager.search_by_perishable(True))
print(item_manager.search_by_sell_price(0.59))  # Should return [There's a Dinosaur in Your Book by Tom Fletcher,
# Books - Paperback,False,60,0.59]

# Test for apply discount items
names = ["Bright Striped Strappy Midi Sundress", "Green Textured Frill Sleeve Midi Dress"]
invalid_names = ["Test"]
# Test for normal discount
item_manager.apply_discount_to_items(names, 10)
# Test for boundary discount
item_manager.apply_discount_to_items(names, 50)
# Test for invalid discount (over 50)
item_manager.apply_discount_to_items(names, 51)
# Test for invalid name
item_manager.apply_discount_to_items(invalid_names, 10)

# Test for purchase items
# Test for is_membership false
names2 = ["Whittiers by Danielle Steel"]
names3 = ["Whittiers by Danielle Steel", "Bright Striped Strappy Midi Sundress"]
print(item_manager.purchase_available_items(names, False))
# Test for normal lower discount
print(item_manager.purchase_available_items(names, True))
# Test for boundary Discount
print(item_manager.purchase_available_items(names2, True))
# Test for normal higher discount
print(item_manager.purchase_available_items(names3, True))

# Test for save to file using test csv file provided
item_manager.save_to_file("test_file.csv")

print("")