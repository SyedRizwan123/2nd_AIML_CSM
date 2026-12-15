"""class Student:
    def __init__(self, name, age):  # constructor
        self.name = name            # instance variable
        self.age = age
s1=Student("Ram", 25)   # object creation → __init__ runs automatically
print(s1.name)
print(s1.age)"""

"""class Student:
    pass
s1 = Student()   # works fine, but no variables initialized

# Creating instance variables and assigning values
s1.name = "Rizwan"
s1.age = 25"""

"""class Student:
    def __init__(self, name, age):
        self.name = name   # instance variable
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Creating object
s1 = Student("Ram", 25)
s1.display()"""

#do all of you have a mobile phone? Yes
#Is everyone's mobile the same? NO
#Some have Samsung, Vivo, Oppo, Redmi, etc.

"""But every mobile has some common properties:

Model
Camera
Battery
RAM"""
#--------------------------------------------------
"""And every mobile can perform actions:

Call
Message
Take Photo
Play Music

This is where OOP comes into the picture."""
#--------------------------------------------------------------



#instance methods
# Creating a Class named Mobile
# Class is a blueprint/template

class Mobile:
    # Constructor Method
    # Executes automatically whenever an object is created
    def __init__(self, Model, Camera):
        # Store model name inside object
        self.Model = Model
        # Store camera details inside object
        self.Camera = Camera
    # Instance Method
    # Used to make a call
    def make_call(self, number):
        # Display calling message
        print("Calling...{}".format(number))

"""Explain init()
  Whenever a new mobile is purchased,
  we need to store details like:
  
  Model = Samsung
  Camera = 64MP
Instead of entering them later, Python automatically stores them using:
  __init__()"""

#Creating Object
mobile_obj = Mobile("Samsung", "64MP")
#print(mobile_obj)  

#Explanation
  #"So this line creates a real mobile object."

"""Internally:
mobile_obj
-------------
Model = Samsung
Camera = 64MP

What Happens Internally?
Python automatically does:
  self.Model = "Samsung"
  self.Camera = "64MP"
and stores the values."""

#Calling Method
#mobile_obj.make_call("7981678436")


# Creating first object from Mobile class
# Purpose:
# Create a mobile phone object with Model = Galaxy7 and Camera = 13MP
"""mobile_obj1 = Mobile("Galaxy7", "13MP")
print(mobile_obj1.Model)"""


#Access Attributes
"""class Mobile:
  def __init__(self,model,camera):
    self.model=model
    self.camera=camera
 
mobile_obj = Mobile("Galaxy M51","64MP")
#print(type(mobile_obj_1))
#print(mobile_obj.model)
#print(mobile_obj.camera)"""

"""class Mobile:
  def __init__(self,model):
    self.model=model
  
  def get_model(self):
    print(self.model)
    
mobile_obj = Mobile("Galaxy M51")
mobile_obj.get_model()"""

#Updaating Attributes
"""class Mobile:
  def __init__(self,model):
    self.model=model
  
  def update_model(self,model):
    self.model=model
    
mobile_obj = Mobile("Galaxy M51")
#print(mobile_obj.model)

mobile_obj.update_model("Galaxy J7")
print(mobile_obj.model)"""

#Modeling Cart Class
"""class Cart:
    def __init__(self):        #no need to mention any value any init method
        self.items = {}          #first here create a empty dictnory. here key is a "product name" and value is a "quantity"
    
    def add_items(self,item_name,quantity):      #key value pair
            self.items[item_name] = quantity

    def get_items(self):
        print(self.items)
cart_obj = Cart()
cart_obj.add_items("book",10)
cart_obj.get_items()"""

#Removing items
"""class Cart: 
    def __init__(self):        #no need to mention any value any init method
        self.items = {}          #first here create a empty dictnory. here key is a "product name" and value is a "quantity"

    def add_items(self,item_name,quantity):      #key value pair
        self.items[item_name] = quantity
    def remove_items(self,item_name):
        del self.items[item_name]
    def get_items(self):
        print(self.items)

cart_obj = Cart()
cart_obj.add_items("book",10)
cart_obj.add_items("laptop",1)

cart_obj.remove_items("laptop")
cart_obj.get_items()"""


#Updating items
"""class Cart: 
    def __init__(self):        #no need to mention any value any init method
      self.items = {}          #first here create a empty dictnory. here key is a "product name" and value is a "quantity"

    def add_items(self,item_name,quantity):      #key value pair
        self.items[item_name] = quantity

    def remove_items(self,item_name):
      del self.items[item_name]

    def update_quantity(self,item_name,quantity):
      self.items[item_name] = quantity

    def get_items(self):
      print(self.items)
      
cart_obj = Cart()
cart_obj.add_items("book",10)
cart_obj.get_items()
cart_obj.add_items("laptop",1)
cart_obj.get_items()

cart_obj.update_quantity("book","5")
cart_obj.get_items()"""

#get total price
class Cart:
    def __init__(self):
        self.items = {}
        self.price_details = {'book': 10, 'laptop': 30000}
    
    def add_items(self, item_name, quantity):
        self.items[item_name] = quantity
        
        
    def get_items(self):
        print(self.items)
        items_list = list(self.items.keys())
        print(items_list)
    
    
    def get_total_price(self):
        total_price = 0
        for item, quantity in self.items.items():
            total_price += quantity * self.price_details.get(item, 0) #"Give me the value of the key. If the key is not found, return the default value."
        return total_price    
        
cart_obj = Cart()
cart_obj.add_items("book", 10)
cart_obj.add_items("laptop", 1)

cart_obj.get_items()

print(cart_obj.get_total_price())