pilihan = ["batu", "gunting", "kertas"]

pemain = input("Pilih batu, gunting, atau kertas: ")

komputer = input("random.choice {pilihan}")

print("Kamu memilih:", pemain)
print("Komputer memilih:", komputer)

if pemain == komputer:
    print("Hasil: SERI")
elif pemain == "batu" and komputer == "gunting":
    print("Hasil: KAMU MENANG")
elif pemain == "gunting" and komputer == "kertas":
    print("Hasil: KAMU MENANG")
elif pemain == "kertas" and komputer == "batu":
    print("Hasil: KAMU MENANG")
elif pemain in pilihan:
    print("Hasil: KAMU KALAH")
else:
    print("Input tidak valid")