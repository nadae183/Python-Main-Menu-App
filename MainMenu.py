from tkinter import *

# Function to print invoice
def print_invoice(name, price, discount_rate):
    discount = price * discount_rate
    final_price = price - discount
    print(f"Product: {name}")
    print(f"Original Price: {price} EGP")
    print(f"Discount: {discount} EGP")
    print(f"Final Price: {final_price} EGP")
    print("-" * 40)

# Helper function to create product actions
def create_product(name, price, discount_rate):
    return lambda: print_invoice(name, price, discount_rate)

# GUI setup
root = Tk()
root.geometry("500x500")
root.title("Electronics Store Menu")

menu_bar = Menu(root)
root.config(menu=menu_bar)

# TV Menu
tv_menu = Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Televisions", menu=tv_menu)
tv_menu.add_command(label="32 inch", command=create_product("TV 32 inch", 9800, 0.10))
tv_menu.add_command(label="43 inch", command=create_product("TV 43 inch", 19800, 0.10))
tv_menu.add_command(label="55 inch", command=create_product("TV 55 inch", 29800, 0.10))

# Air Conditioner Menu
ac_menu = Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Air Conditioners", menu=ac_menu)
ac_menu.add_command(label="1 HP", command=create_product("Air Conditioner 1 HP", 20600, 0.15))
ac_menu.add_command(label="2 HP", command=create_product("Air Conditioner 2 HP", 30600, 0.15))
ac_menu.add_command(label="3 HP", command=create_product("Air Conditioner 3 HP", 33600, 0.15))

# Refrigerator Menu
fridge_menu = Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Refrigerators", menu=fridge_menu)
fridge_menu.add_command(label="12 ft", command=create_product("Refrigerator 12 ft", 14500, 0.12))
fridge_menu.add_command(label="16 ft", command=create_product("Refrigerator 16 ft", 18500, 0.12))

# Washing Machine Menu
washer_menu = Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Washing Machines", menu=washer_menu)
washer_menu.add_command(label="Automatic", command=create_product("Washing Machine Automatic", 12500, 0.10))
washer_menu.add_command(label="Semi-Automatic", command=create_product("Washing Machine Semi-Automatic", 8500, 0.10))

root.mainloop()