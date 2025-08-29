# Base Class: Device
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def info(self):
        return f"{self.brand} {self.model}"

# Derived Class: Smartphone (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, camera):
        # Call the base class constructor
        super().__init__(brand, model)
        self.storage = storage
        self.camera = camera
    
    # Method to make a call
    def make_call(self, number):
        return f"📞 Calling {number} from {self.info()}..."
    
    # Method to take a picture
    def take_picture(self):
        return f"📸 Taking a photo with {self.camera}MP camera."
    
    # Method to check storage
    def check_storage(self):
        return f"💾 Available storage: {self.storage}GB"

# Example objects
phone1 = Smartphone("Apple", "iPhone 15", 256, 48)
phone2 = Smartphone("Samsung", "Galaxy S23", 128, 64)

print(phone1.make_call("08142272667"))
print(phone2.take_picture())
print(phone1.check_storage())
