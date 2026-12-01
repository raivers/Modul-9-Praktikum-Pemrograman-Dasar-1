n1 = int(input())

stock = {}
for i in range(n1):
    n2 = input().split()
    stock[n2[0]] = int(n2[1])

n3 = input()

for k, v, in stock.items():
    print(k + " : " + str(v))

if n3 in stock:
    print("Stok " + n3 + " saat ini : " + str(stock[n3]))
else:
    print("Barang " + n3 + " tidak ada di gudang")