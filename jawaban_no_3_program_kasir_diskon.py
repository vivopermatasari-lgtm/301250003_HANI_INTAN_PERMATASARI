total_belanja = int(input("Masukkan total belanja (Rp): "))

if total_belanja >= 500000:
    diskon = total_belanja * 0.20
elif total_belanja >= 250000:
    diskon = total_belanja * 0.10
else:
    diskon = 0

total_bayar = total_belanja - diskon

print("Total Belanja : Rp", total_belanja)
print("Diskon        : Rp", int(diskon))
print("Total Bayar   : Rp", int(total_bayar))
