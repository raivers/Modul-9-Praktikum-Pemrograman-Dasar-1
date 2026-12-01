n1 = int(input())

stock = {}
for i in range(n1):
    n2 = input().split()
    stock[n2[0]] = int(n2[1])

n3 = int(input())

for i in range(n3):
    n4 = input().split()
    units = n4[0]
    amount = int(n4[1])

    if units not in stock:
        print("Barang " + units + " tidak ada")
    elif stock[units] < amount:
        print("Stok " + units + " tidak cukup")
    else:
        stock[units] -= amount
        print("Terjual " + units + " " + str(amount) + ", sisa " + str(stock[units]))

print("Stok akhir : " + str(stock))