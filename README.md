CSC1034: Practical 2
====================
This package is built as a part of the CSC1034: Practical 2

This application is used to create item objects that depict items in a store, containing details like name, category,
if the item is perishable, the amount in stock and the sell price of the item. These item objects are used within
another object which is an Item Manager. This allows the user to store all the desired items loaded from a file in one
object and manipulate the items using the Item managers methods. The methods allow the user to search for items by
their Category, Perishable statis or sell price. Other methods include adding, removing and editing items as well as
applying a discount to an item or purchasing one or a group of items. This item manager also allows the user to save
the items contained in the item manager to another file.
---
The program file **item.py** contains the class **Item**. This class is used to create an Item object and give the
following functionality:
- **\__init__()** - This is used when the user wants to make an instance of a class by initialising the item class, it 
    takes the parameters of:
  - **name** - Will be the name of the object and will be used in the item manger to search for items.
  - **category** - Describes what the object is for example "Clothing".
  - **perishable** - Is a boolean value to determine if is perishable
  - **stock** - Shows how much of the item is in stock and can determine the purchase method in the item manager
  - **sell_price** - Is a float type used to represent the price of the item and is used in discount and purchase item
    method of the item manager
- **get_name()** - This is used to get the name of the object and return it to the user
- **get_category()** - This is used to get the category of the object and return it to the user
- **get_perishable()** - This is used to get the perishable value of the object and return it to the user
- **get_stock()** - This is used to get the stock value of the object and return it to the user
- **get_sell_price()** - This is used to get the sell price of the object and return it to the user
- **\__str__()** - This is used to return a string representation of the object
- **\__repr__** - This is used to return an in detail string representation of the object including data type
- **\__eq__** - 