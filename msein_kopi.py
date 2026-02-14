air = 500
susu = 250
kopi = 150
uang = 0
on = True

while on:
    memilih_kopi =input("apa yang anda inginkan? (espresso/latte/cappuccino):")

    if memilih_kopi == "report":
        print(f"Air:{air}ml\nsusu:{susu}ml\nkopi:{kopi}ml\nuang:Rp{uang}")

    elif memilih_kopi == "off":
        on = False
        print("mesin dimatikan")
    elif memilih_kopi == "espresso":
        if kopi >= 50 and air >= 100 :
            air -=100
            kopi -=50
            h_espresso = int(input("harga espresso adalah Rp100.000, silahkan bayar"))
        if h_espresso == 100000:
            uang += h_espresso

        if h_espresso > 100000:
            h_espresso -= 100000
            print(f"kembalian {h_espresso}")
        if h_espresso < 100000:
            print("uang anda kurang")
        else:
            if air <=100:
                print("maaf airnya tidak cukup")
            elif kopi <=50:
                print("maaf kopinya tidak cukup")

    elif memilih_kopi == "latte":
        if kopi >= 50 and air >= 70 and susu >= 30:
            kopi -= 50
            air -= 70
            susu -= 30
            h_latte = int(input("harga latte adalah Rp150000, Silakan Bayar"))
            if h_latte == 150000:
                uang += h_latte

            if h_latte > 150000:
                kembalian = h_latte - 150000

                print(f"kembalian {kembalian}")
            if h_latte < 150000:
                print("uang anda kurang")
        else:
            if kopi <= 50:
                print("maaf kopinya tidak cukup")
            elif air <= 70:
                print("maaf airnya tidak cukup")
            elif susu <= 30:
                print("maaf susunya tidak cukup")
    elif memilih_kopi == "cappuccino":
        if kopi >=100 and air >= 100:
            kopi -=100
            air -= 100
            hc = int(input("harga cappucino adalah Rp170000, silahkan bayar"))
            if hc == 170000:
                uang += hc

            if hc > 170000:
                kembalian = hc - 170000
                print(f"kembalian {hc}")
            if hc < 170000:
                print("uang anda kurang")
        else:
            if kopi <= 100:
                print("maaf kopinya tidak cukup")
            elif air <= 100:
                print("maaf airnya tidak cukup")
















































