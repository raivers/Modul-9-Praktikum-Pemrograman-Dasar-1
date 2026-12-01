n1 = input()

value = []
for x in n1.split():
    value.append(int(x))

value.sort()
n2 = sum(value) / len(value)

print("Nilai urut : " + str(value))
print("Tertinggi : " + str(max(value)))
print("Terendah : " + str(min(value)))
print("Rata-rata : " + "%.2f" % n2)