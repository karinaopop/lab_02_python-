n = int(input("Введіть число n: "))


print("Числа від 1 до", n, ":")
for i in range(1, n + 1):
    print(i, end=" ")
print()   


total = 0
counter = 1
while counter <= n:
    total += counter
    counter += 1

print(f"Сума чисел від 1 до {n} = {total}")