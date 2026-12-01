n1 = input()
n2 = input()
n3 = input()

items = n1.split(", ")
items.append(n2)

if n3 in items:
    items.remove(n3)
else:
    print(n3 + " tidak ada di daftar")

print("Daftar belanja : " + str(items))
print("Jumlah barang : " + str(len(items)))