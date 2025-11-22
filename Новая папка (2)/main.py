# 1-masala: Valyuta konvertori

kurs = 12700
som = input("Summani kiriting: ")
som = float(som)
usd = som / kurs
natija = f"{usd} usd"
print(natija)




# 2-masala: Kaloriya hisoblagich

ism = input("Ismingizni kiriting: ")
taom1 = input("1-taom nomi: ").lower()
kal1 = float(input("1-taom kaloriyasi (son): "))
son1 = int(input(f"Nechta {taom1} yedingiz: "))
taom2 = input("\n2-taom nomi: ").lower()
kal2 = float(input("2-taom kaloriyasi (son): "))
son2 = int(input(f"Nechta {taom2} yedingiz: "))
taom3 = input("\n3-taom nomi: ").lower()
kal3 = float(input("3-taom kaloriyasi (son): "))
son3 = int(input(f"Nechta {taom3} yedingiz: "))
jami = kal1 * son1 + kal2 * son2 + kal3 * son3
print(f"\n{ism.upper()}, siz bugun jami {jami} kaloriya iste'mol qildingiz!")
