num = 0
money1 = 0
money2 = 0
while  True:
    a = input()
    a = float(a)

    if a == 0:
        break
    if a < 0:
        print("价格无效，请重新输入")
        continue
    else :
        if a >= 200:
            a1 = a* 0.8
            z = "%.2f"%a1
            print(f"该物品原价为{a}，折后实付{z}")

            num += 1

            money1 = money1 + a

            money2 = money2 + a1

        elif a >= 100:
            a2 = a * 0.9
            x = "%.2f"%a2
            print(f"该物品原价为{a}，折后实付{x}")

            num += 1

            money1 = money1 + a

            money2 = money2 + a2

        else:
            a3 = a
            c = "%.2f"%a3
            print(f"该物品原价为{a}，折后实付{c}")

            num += 1

            money1 = money1 + a

            money2 = money2 + a3

print(f"一共{num}件物品，原价为{money1}，实付{money2}")
print("1")