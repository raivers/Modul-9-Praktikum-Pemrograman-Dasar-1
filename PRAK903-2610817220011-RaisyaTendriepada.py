n1 = int(input())

city = []
for i in  range(n1):
    n2 = input().split()
    point = (n2[0], float(n2[1]), float(n2[2]))
    city.append(point)

for name, latitude, longitude in city:
    print(name + " : lintang " + str(latitude) + ", bujur " + str(longitude))

print("Tujuan pertama : " + str(city[0]))