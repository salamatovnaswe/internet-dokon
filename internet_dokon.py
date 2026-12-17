# Mahsulot nomi: narxi, dollarda
mahsulotlar = {"Futbolka": 12, "Krossovka": 45, "Kepka": 8, "Ryukzak": 30}

# Yetkazib berish turi: narxi, dollarda
yetkazish = {"Oddiy": 2, "Tezkor": 5}

# Mahsulot nomi: nechta olingani
savat = {}

balans = 100  # Dollarda


def menu_korsatish():
    """Menyuni chiqaradi: 1. Mahsulotlar, 2. Savatga qo'shish, 3. Hisob, 4. To'lov, 5. Chiqish."""
    print("\n===== INTERNET DUKAN =====")
    print("1. Mahsulotlar")
    print("2. Savatga qo'shish")
    print("3. Hisob")
    print("4. To'lov")
    print("5. Chiqish")


def mahsulotlarni_korsatish():
    """Har bir mahsulot nomini va narxini dollarda chiqaradi."""
    print("\n===== MAHSULOTLAR =====")
    for nom, narx in mahsulotlar.items():
        print(f"{nom} - $"{narx})


def savatga_qoshish():
    """Mahsulot nomini va nechta olishini so'raydi. Mahsulot bor bo'lsa savatga qo'shadi,
    yo'q bo'lsa "Bunday mahsulot yo'q" deydi."""
    mahsulotlarni_korsatish()
    nom input("\nQaysi mahsulotni olasiz")

    if nom not in mahsulotlar:
        print("Bunday mahsulot yoq!")
        return
    try:
        son = int(input("Nechta olasiz? "))
        if son <= 0:
            print("Mahsulot soni 0 dan katta bolishi kerak!")
            return

        savat[nom] = savat.get(nom, 0) + son
        print("Mahsulot savatga qoshildi!")

    except ValueError:
        print("Xato! Putun son kiriting!")


def hisoblash():
    """Qaysi mahsulotdan nechta olingani va necha dollar bo'lishini chiqaradi.
    Umumiy narxni ham chiqaradi va qaytaradi."""
    jami = 0
    for nom, son in savat.items():
        jami += mahsulotlar[nom] * son
        return jami


def yetkazish_tanlash():
    """Yetkazib berish turlarini va narxini chiqaradi, mijozdan turini so'raydi.
    Tanlangan turning narxini qaytaradi."""
    print("\n===== YETKAZIB BERISH =====")
    print("1. Oddiy - $2")
    print("2. Tezkor - $5")

    try:
        tanlov = int(input("Yetkazib berish turini tanlang: "))
        if tanlov == 1:
            return 2
        elif tanlov == 2:
            return 5
        else:
            print("Notogri tanlov!")
            return None


def tolov_qilish(balans):
    """Umumiy narxga yetkazib berish narxini qo'shadi. Balans yetsa pulni ayirib,
    savatni bo'shatadi va "Buyurtma qabul qilindi!" deydi, yetmasa "Mablag' yetarli emas" deydi.
    Savat bo'sh bo'lsa "Savat bo'sh" deydi. O'zgargan balansni qaytaradi."""
    if not savat:
        print("Savat bosh! Avval mahsulot tanlang.")
        return balans
    mahsulot_narxi = hisoblash()
    print(f"\nMahsulotlar narxi: ${mahsulot_narxi}")
    yetkazish_narxi = yetkazish_tanlash
    if yetkazish_narxi is None:
        return balans
    umumiy_narx = mahsulot_narxi + yetkazish_narxi

    print(f"Yetkazish narxi: ${yetkazish_narxi}")
    print(f"Jami: ${umumiy_narx}")

    if balans >= umumiy_narx:
        balans -= umumiy_narx
        savat.clear()
        print("Tolov muvaffaqiyatli amalga oshirildi!")
        print("Buyurtmangiz qabul qilindi!")
        print(f"Qolgan balans: ${balans}")
    else: 
        print("Mablag yetarli emas!")
        print(f"Sizning balansingiz: ${balans}")
        print(f"kerakli summa: ${umumiy_narx}")

    return balans

# ===== ASOSIY DASTUR =====
while True:
    menyuni_korsatish()

    try:
        tanlov = int(input("\nTanlovingizni kiriting: "))

        if tanlov == 1:
            mahsulotlarni_korsatish()

        elif tanlov == 2:
            savatga_qoshish()

        elif tanlov == 3:
            savatni_korsatish()

        elif tanlov == 4:
            balans = tolov_qilish(balans)

        elif tanlov == 5:
            print(f"Balansingiz: ${balans}")

        elif tanlov == 0:
            print("Xayr! Yana kutib qolamiz!")
            break

        else:
            print("Bunday bo'lim mavjud emas!")

    except ValueError:
        print("Xato! Faqat raqam kiriting.")
