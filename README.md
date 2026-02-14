# intermediate-sesion14
A simple Coffee Machine simulation built in Python that manages resources, processes payments, and serves espresso, latte, and cappuccino.
# ☕ Python Coffee Machine Simulation

## 📖 Overview

This project is a simple Coffee Machine simulation built using Python.

The program simulates how a coffee vending machine works by:

- Managing ingredient resources (water, milk, coffee)
- Processing user orders
- Handling payments
- Returning change
- Displaying reports
- Turning the machine on/off

---

## 🎮 Available Menu

| Coffee       | Water | Milk | Coffee | Price        |
|-------------|-------|------|--------|-------------|
| Espresso     | 100ml | 0ml  | 50ml   | Rp100.000   |
| Latte        | 70ml  | 30ml | 50ml   | Rp150.000   |
| Cappuccino   | 100ml | 0ml  | 100ml  | Rp170.000   |

---

## 🧠 Concepts Used

- While loop
- Conditional statements (if-elif-else)
- Variables & resource tracking
- User input handling
- Basic transaction logic
- Change calculation system

---

## ⚙️ Features

- ☕ Order espresso, latte, or cappuccino
- 📊 Type `report` to see remaining resources
- 🔌 Type `off` to turn off the machine
- 💰 Handles payment and calculates change
- 🚫 Detects insufficient ingredients
- 🚫 Detects insufficient money

---

## 💻 Full Code

```python
air = 500
susu = 250
kopi = 150
uang = 0
on = True

while on:
    memilih_kopi = input("Apa yang anda inginkan? (espresso/latte/cappuccino): ")

    if memilih_kopi == "report":
        print(f"Air: {air}ml\nSusu: {susu}ml\nKopi: {kopi}ml\nUang: Rp{uang}")

    elif memilih_kopi == "off":
        on = False
        print("Mesin dimatikan.")

    elif memilih_kopi == "espresso":
        if kopi >= 50 and air >= 100:
            air -= 100
            kopi -= 50
            h_espresso = int(input("Harga espresso Rp100000, silakan bayar: "))

            if h_espresso >= 100000:
                uang += 100000
                kembalian = h_espresso - 100000
                if kembalian > 0:
                    print(f"Kembalian: Rp{kembalian}")
                print("Espresso berhasil dibuat ☕")
            else:
                print("Uang anda kurang.")
        else:
            print("Bahan tidak cukup.")

    elif memilih_kopi == "latte":
        if kopi >= 50 and air >= 70 and susu >= 30:
            kopi -= 50
            air -= 70
            susu -= 30
            h_latte = int(input("Harga latte Rp150000, silakan bayar: "))

            if h_latte >= 150000:
                uang += 150000
                kembalian = h_latte - 150000
                if kembalian > 0:
                    print(f"Kembalian: Rp{kembalian}")
                print("Latte berhasil dibuat ☕")
            else:
                print("Uang anda kurang.")
        else:
            print("Bahan tidak cukup.")

    elif memilih_kopi == "cappuccino":
        if kopi >= 100 and air >= 100:
            kopi -= 100
            air -= 100
            hc = int(input("Harga cappuccino Rp170000, silakan bayar: "))

            if hc >= 170000:
                uang += 170000
                kembalian = hc - 170000
                if kembalian > 0:
                    print(f"Kembalian: Rp{kembalian}")
                print("Cappuccino berhasil dibuat ☕")
            else:
                print("Uang anda kurang.")
        else:
            print("Bahan tidak cukup.")
```

---

## 🛠 Requirements

- Python 3.x

---

## 🎯 Learning Purpose

This project helps beginners understand:

- Program flow control
- Resource management logic
- Payment systems simulation
- Basic real-world system modeling

---

## 👤 Author

Andrian Wijaya

---

## 📜 License

This project is created for educational purposes.
