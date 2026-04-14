import datetime

FILENAME = "medicine.txt"

# Load data
def load_data():
    medicines = []
    with open(FILENAME, "r") as file:
        for line in file:
            data = line.strip().split(",")
            medicines.append({
                "name": data[0],
                "brand": data[1],
                "stock": int(data[2]),
                "rate_tablet": int(data[3]),
                "rate_strip": int(data[4]),
                "tablets_per_strip": int(data[5])
            })
    return medicines


# Save data
def save_data(medicines):
    with open(FILENAME, "w") as file:
        for m in medicines:
            file.write(f"{m['name']},{m['brand']},{m['stock']},{m['rate_tablet']},{m['rate_strip']},{m['tablets_per_strip']}\n")


# Display medicines
def display(medicines):
    print("\nAvailable Medicines:")
    for i, m in enumerate(medicines):
        print(i, m["name"], "-", m["brand"], "Stock:", m["stock"])


# Sell medicine
def sell(medicines):
    customer = input("Enter customer name: ")
    display(medicines)

    index = int(input("Select medicine index: "))
    unit = input("Tablet or Strip? ").lower()
    qty = int(input("Enter quantity: "))

    m = medicines[index]

    if unit == "tablet":
        total = qty * m["rate_tablet"]
        m["stock"] -= qty
        discount = 0

    elif unit == "strip":
        tablets = qty * m["tablets_per_strip"]
        total = qty * m["rate_strip"]

        if qty >= 2:
            discount = total * 0.05
            total -= discount
        else:
            discount = 0

        m["stock"] -= tablets

    else:
        print("Invalid unit")
        return

    save_data(medicines)
    generate_invoice(customer, m["name"], m["brand"], unit, qty, discount, total)


# Restock
def restock(medicines):
    supplier = input("Enter supplier name: ")
    display(medicines)

    index = int(input("Select medicine index: "))
    qty = int(input("Enter tablets to add: "))

    m = medicines[index]
    m["stock"] += qty

    total = qty * m["rate_tablet"]

    save_data(medicines)
    generate_invoice(supplier, m["name"], m["brand"], "restock", qty, 0, total)


# Generate invoice
def generate_invoice(name, med, brand, unit, qty, discount, total):
    filename = f"invoice_{datetime.datetime.now().timestamp()}.txt"

    with open(filename, "w") as file:
        file.write("===== INVOICE =====\n")
        file.write(f"Name: {name}\n")
        file.write(f"Medicine: {med} ({brand})\n")
        file.write(f"Unit: {unit}\n")
        file.write(f"Quantity: {qty}\n")
        file.write(f"Discount: {discount}\n")
        file.write(f"Total: {total}\n")
        file.write(f"Date: {datetime.datetime.now()}\n")

    print("Invoice generated:", filename)


# Main loop
def main():
    medicines = load_data()

    while True:
        print("\n1. Display\n2. Sell\n3. Restock\n4. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            display(medicines)
        elif choice == "2":
            sell(medicines)
        elif choice == "3":
            restock(medicines)
        elif choice == "4":
            break
        else:
            print("Invalid choice")


main()