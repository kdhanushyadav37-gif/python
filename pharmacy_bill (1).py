from datetime import date

GST = 0.12

# code: [name, price, stock]
medicines = {
    "M01": ["Paracetamol 500mg", 2.5, 200],
    "M02": ["Amoxicillin 250mg", 8, 100],
    "M03": ["Cetirizine 10mg", 3, 150],
    "M04": ["ORS Sachet", 15, 60],
    "M05": ["Vitamin C 500mg", 4, 120],
    "M06": ["Ibuprofen 400mg", 3.5, 150],
    "M07": ["Diclofenac 50mg", 4, 120],
    "M08": ["Azithromycin 500mg", 22, 80],
    "M09": ["Ciprofloxacin 500mg", 9, 90],
    "M10": ["Levocetirizine 5mg", 4.5, 130],
    "M11": ["Cough Syrup 100ml", 85, 40],
    "M12": ["Cold & Flu Tablet", 5, 140],
    "M13": ["Pantoprazole 40mg", 6, 110],
    "M14": ["Antacid Gel 170ml", 110, 35],
    "M15": ["Domperidone 10mg", 3, 100],
    "M16": ["Antiseptic 100ml", 65, 45],
    "M17": ["Bandage Roll", 20, 70],
    "M18": ["Povidone Oint 15g", 55, 50],
    "M19": ["Thermometer", 150, 25],
    "M20": ["Face Mask (10 pcs)", 30, 80],
    "M21": ["Multivitamin Tab", 5, 150],
    "M22": ["Calcium + D3", 6, 120],
    "M23": ["Zinc 50mg", 3, 100],
    "M24": ["Glucose Powder 200g", 70, 40],
    "M25": ["Metformin 500mg", 2, 200],
}

saved_bills = []


def show_medicines():
    print("\n{:<6}{:<24}{:>8}{:>8}".format("Code", "Medicine", "Price", "Stock"))
    print("-" * 46)
    for code, (name, price, stock) in medicines.items():
        print(f"{code:<6}{name:<24}{price:>8.2f}{stock:>8}")


def read_number(prompt, kind=int, minimum=0, maximum=None):
    while True:
        try:
            value = kind(input(prompt))
            if value < minimum or (maximum is not None and value > maximum):
                print("Value out of range, try again.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")


def new_bill():
    customer = input("Customer name: ").strip()
    while not customer:
        customer = input("Name cannot be empty. Customer name: ").strip()

    cart = {}
    show_medicines()
    print("\nEnter medicine code to add (press Enter to finish).")

    while True:
        code = input("Code: ").strip().upper()
        if code == "":
            break
        if code not in medicines:
            print("Invalid code.")
            continue
        name, price, stock = medicines[code]
        available = stock - cart.get(code, 0)
        qty = read_number(f"Quantity of {name} (available {available}): ", int, 1)
        if qty > available:
            print(f"Only {available} left in stock.")
            continue
        cart[code] = cart.get(code, 0) + qty
        print(f"Added {qty} x {name}")

    if not cart:
        print("No items added. Bill cancelled.")
        return

    discount = read_number("Discount % (0-100): ", float, 0, 100)

    subtotal = sum(medicines[c][1] * q for c, q in cart.items())
    disc_amt = subtotal * discount / 100
    tax = (subtotal - disc_amt) * GST
    total = subtotal - disc_amt + tax

    bill_no = f"B{len(saved_bills) + 1:03d}"
    line = "=" * 44
    print(f"\n{line}\n      MRDU PHARMACY - TAX INVOICE\n{line}")
    print(f"Bill no : {bill_no}")
    print(f"Customer: {customer}")
    print(f"Date    : {date.today().strftime('%d/%m/%Y')}")
    print("-" * 44)
    for c, q in cart.items():
        name, price, _ = medicines[c]
        print(f"{name:<19}{q:>4} x {price:>6.2f} = {price * q:>7.2f}")
        medicines[c][2] -= q
    print("-" * 44)
    print(f"{'Subtotal':<30}{subtotal:>12.2f}")
    print(f"{f'Discount ({discount:g}%)':<30}{-disc_amt:>12.2f}")
    print(f"{'GST (12%)':<30}{tax:>12.2f}")
    print(f"{'TOTAL (Rs.)':<30}{total:>12.2f}")
    print(f"{line}\n     Thank you. Get well soon!")

    saved_bills.append(
        {"no": bill_no, "date": date.today().strftime("%d/%m/%Y"),
         "customer": customer, "items": sum(cart.values()), "total": total}
    )


def show_saved_bills():
    if not saved_bills:
        print("\nNo bills yet.")
        return
    print("\n{:<8}{:<12}{:<15}{:>7}{:>12}".format("Bill", "Date", "Customer", "Items", "Total"))
    print("-" * 54)
    for b in saved_bills:
        print(f"{b['no']:<8}{b['date']:<12}{b['customer']:<15}{b['items']:>7}{b['total']:>12.2f}")
    print("-" * 54)
    print(f"Bills: {len(saved_bills)}   "
          f"Sales: Rs. {sum(b['total'] for b in saved_bills):.2f}   "
          f"Items sold: {sum(b['items'] for b in saved_bills)}")


def main():
    print("PHARMACY BILL GENERATOR - K. Dhanush | 26TEU05R052 | CSE-A")
    while True:
        print("\n1. Show medicines\n2. New bill\n3. Saved bills\n4. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            show_medicines()
        elif choice == "2":
            new_bill()
        elif choice == "3":
            show_saved_bills()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
