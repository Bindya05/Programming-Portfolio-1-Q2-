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
- **\__init__()** - This is used when the user wants to make an instance of a class by initialising the Item class, it 
    takes the parameters of:
  - **name** - Will be the name of the object and will be used in the item manger to search for items.
  - **category** - Describes what the object is for example "Clothing".
  - **perishable** - Is a boolean value to determine if is perishable
  - **stock** - Shows how much of the item is in stock and can determine the purchase method in the item manager
  - **sell_price** - Is a float type used to represent the price of the item and is used in discount and purchase item
    method of the item manager
- **get_name()** - This is used to get the name of the object and return it to the user or method using it
- **get_category()** - This is used to get the category of the object and return it to the user or method using it
- **get_perishable()** - This is used to get the perishable value of the object and return it to the user or method 
    using it
- **get_stock()** - This is used to get the stock value of the object and return it to the user or method using it
- **get_sell_price()** - This is used to get the sell price of the object and return it to the user or method using it
- **\__str__()** - This is used to return a string representation of the object
- **\__repr__()** - This is used to return an in detail string representation of the object including data type
- **\__eq__()** - This checks if the items name is equal to another items name
- **\__hash__()** - This returns the hash value of the items name to the user
---
The program file **item_manager.py** contains the class **ItemManager** and imports the Item class from Item.py. This 
class is used to create an item manager that gives the following functionality:
- **\__init__()** - This is used when the user wants to make an instance of the class by initialising the Item Manager
  class, this is used to create the items list where all the items loaded from a file or added manually using the add
  item method will be stored.
- **get_items()** - This will return the items list from the item manager to the user or method using it
- **\__str__()** - This will return an in detail string representation of the items list to the user or method using it
- **\__repr__** - This will return a string representation of the items list to the user or method using it
- **add_item()** - This is used to add a new item, which is inputted by the user through to the items list in item 
manager, first it checks that the item doesn't exist already, if it does it return an error to the user
- **remove_item()** - This is used to remove an item which is input by the  user when calling the method through 
the parameters from the items list, it first checks if the item we want to remove is in the items list, if not it will
return an error to the user
- **edit_item()** - This is used to edit an item in the items list, this takes two inputs. The first is the old item 
which is the item we wish to edit, it checks this is in the item list before we attempt to edit, if not it returns an
error to the user. The other input is a new item which is what we want change the old item to.
- **search_by_category()** - This will search the item list for all items of a desired category inputted by the user
and puts all those items into a list which is returned to the user
- **search_by_perishable()** - This will search the item list for all items of a desired perishable value inputted by 
the user and puts all those items into a list which is returned to the user
- **search_by_sell_price()** - This will search the item list for all items of a desired sell price inputted by the 
user and puts all those items into a list which is returned to the user
- **apply_discount()** - This is used to apply a discount one or a group of items and edit the items that are discounted
in the items list to have the new discounted price. The user will input a list of items and a discount price that can't
exceed 50, if it does we return an error to the user
- **purchase_available_item()** - This will allow the user to purchase one or more items that are inputted into the 
method using a list. In the process the method will check if the item we want to purchase in the list, if not we return
an error message to the user. If it is in the list we check stock level if it zero we say we cant purchase the item 
otherwise we minus one from stock, and add price to total. After all items are done we apply a discount dependent if
on if the user is a member
- **load_from_file()** - This will load all the items from a file and initialise them into an instance of an item. Then
it will add them to the items list.
- **save_to_file()** - This will allow the user to save all the items in the item list to a file that the user inputs
when calling the method through the parameters
---
For **test.py** item1 which is created in line 4 of the test file is used for other test throughout, all other tests 
the inputs needed are initialised close to the execution code of the method. Some parts of the code will cause the test
file to stop completely, to run the rest of the test they have to be commented before running the other tests.

