class Laptop:
    # Parameterized Constructor
    def __init__(self, brand, ram_gb):
        self.brand = brand
        self.ram_gb = ram_gb
        print(f"Constructor called: {self.brand} ({self.ram_gb}GB RAM) created.")

    def show_specs(self):
        print(f"Specs -> Brand: {self.brand}, RAM: {self.ram_gb}GB")

    # Destructor
    def __del__(self):
        print(f"Destructor called: {self.brand} object is being destroyed.")


# Creating objects by passing arguments to the parameterized constructor
laptop1 = Laptop("Dell", 16)
laptop2 = Laptop("Apple", 8)

laptop1.show_specs()
laptop2.show_specs()

# Explicitly deleting an object triggers its destructor immediately
print("\nDeleting laptop1 manually...")
del laptop1

print("\nEnd of program (laptop2 will be destroyed automatically)...")

