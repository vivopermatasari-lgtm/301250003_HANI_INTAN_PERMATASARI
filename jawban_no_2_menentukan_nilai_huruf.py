nilai = int(input("Masukkan nilai angka (0-100): "))

if 90 <= nilai <= 100:
    print("Nilai huruf: A")
elif 80 <= nilai <= 89:
    print("Nilai huruf: B")
elif 70 <= nilai <= 79:
    print("Nilai huruf: C")
elif 60 <= nilai <= 69:
    print("Nilai huruf: D")
elif 0 <= nilai < 60:
    print("Nilai huruf: E")
else:
    print("Nilai tidak valid")
