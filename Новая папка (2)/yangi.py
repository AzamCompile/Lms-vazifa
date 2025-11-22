# 1-masala: Savat boshqaruvi

savat = []

m1 = input("1-mahsulotni kiriting: ")
m2 = input("2-mahsulotni kiriting: ")
m3 = input("3-mahsulotni kiriting: ")
savat.append(m1)
savat.append(m2)
savat.append(m3)
print("Savatdagi mahsulotlar:", savat)

yangi = input("Yangi mahsulot qoshing: ")
savat.insert(0, yangi)

print("Savat yangilandi:", savat)
ochir = input("Qaysi mahsulotni olib tashlamoqchisiz? ")
savat.remove(ochir)
print("Savat yangilandi:", savat)

eski = input("Qaysi mahsulotni yangilamoqchisiz? ")
yangi_nom = input("Yangi mahsulot nomi: ")
index = savat.index(eski)
savat[index] = yangi_nom
print("Savat yangilandi:", savat)

oxirgi = savat.pop()
print(f"Oxirgi mahsulot ochirildi: {oxirgi}")
print("Yakuniy savat:", savat)



# 2-masala: Talabalar ro'yxati boshqaruvi


students = ['Ali', 'Vali', 'Salim']
print("Boshlangich talabalar:", students)

yangi = input("\nYangi talaba kiriting: ")
students.append(yangi)
print("Yangilangan royxat:", students)

guruh_talabalar = ['Aziz', 'Lola']
print("\nBoshqa guruhdan talabalar:", guruh_talabalar)

students.extend(guruh_talabalar)
print("Qoshildi:", students)

ochir = input("\nOchiriladigan talaba: ")
students.remove(ochir)
print("Yangilandi:", students)


eski = input("\nQaysi talabani yangilaysiz? ")
yangi_ism = input("Yangi ism: ")

index = students.index(eski)
students[index] = yangi_ism
print("Yangilandi:", students)

oxirgi = students.pop()
print(f"\nOxirgi talaba chiqib ketdi: {oxirgi}")

print("\nYakuniy royxat:", students)
