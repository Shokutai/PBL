elif choose == 1:
try:
    a = int(input("第一个数："))
    b = int(input("第二个数："))
    c = str(a) + "+" + str(b)
    history.record(c, tools.add(a, b))
    print(f"{c} = {tools.add(a, b)}")
except ValueError:
    print("输入不是有效整数，请重新输入！")
elif choose == 2:
try:
    a = int(input("第一个数："))
    b = int(input("第二个数："))
    c = str(a) + "-" + str(b)
    history.record(c, tools.subtract(a, b))
    print(f"{c} = {tools.subtract(a, b)}")
except ValueError:
    print("输入不是有效整数，请重新输入！")