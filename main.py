
# 1-misol
class Talaba:
    def __init__(self, ismi, familiyasi, kurs, universitet):
        self.ism = ismi
        self.familiya = familiyasi
        self.kurs = kurs
        self.universitet = universitet

    def get_fullname(self):
        return f"{self.ism} {self.familiya}"

    def info(self):
        print(f"Talaba ism familiyasi: {self.get_fullname()}")
        print(f"Talaba kursi: {self.kurs}")
        print(f"Talaba universiteti: {self.universitet}")

t1 = Talaba("Azamat", "Tojiev",4, "TSHU")
t1.info()


# 2-misol
class Kitob:
    def __init__(self, nomi, muallif, sahifa_soni, narxi):
        self.nomi = nomi
        self.muallif = muallif
        self.sahifa_soni = sahifa_soni
        self.narxi = narxi

    def get_summary(self):
        print(f"nomi: {self.nomi}")
        print(f"muallifi: {self.muallif}")
        print(f"sahifa_soni: {self.sahifa_soni}")
        print(f"narx: {self.narxi}")

    def is_expensive(self, limit):
        if self.narxi > limit:
            print("Qimmat")
        else:
            print("Arzon")


k1 = Kitob("Otkan kunlar", "Abdulla Qodiriy", 300, 55000)
k1.get_summary()

k1.is_expensive(75000)


# 3-misol
class Avtomobil:
    def __init__(self, model, rang, yil, narx):
        self.model = model
        self.rang = rang
        self.yil = yil
        self.narx = narx

    def get_age(self, current_year):
        return current_year - self.yil

    def get_info(self):
        return f"Model: {self.model}, Rang: {self.rang}, Yil: {self.yil}, Narx: {self.narx}"


m1 = Avtomobil("Malibu", "oq", 2020, 25000)

print(m1.get_age(2025))
print(m1.get_info())


# 4-misol
class Telefon:
    def __init__(self, brand, model, xotira, narx):
        self.brand = brand
        self.model = model
        self.xotira = xotira
        self.narx = narx

    def call(self, number):
        return f"{number} raqamiga qo‘ng‘iroq qilinmoqda"

    def get_price_with_discount(self, percent):
        narx = self.narx * percent / 100
        yangi_narx = self.narx - narx
        return yangi_narx

telefon1 = Telefon("Samsung", "S23", "256GB", 1200)

print(telefon1.call("+998901234567"))
print(telefon1.get_price_with_discount(10))
