elif choose == 3:
try:
    a = int(input("第一个数："))
    b = int(input("第二个数："))
    c = str(a) + "*" + str(b)
    history.record(c, tools.multiply(a, b))
    print(f"{c} = {tools.multiply(a, b)}")
except ValueError:
    print("输入不是有效整数，请重新输入！")
elif choose == 4:
try:
    a = int(input("第一个数："))
    b = int(input("第二个数："))
    c = str(a) + "/" + str(b)
    history.record(c, tools.divide(a, b))
    print(f"{c} = {tools.divide(a, b)}")
except ValueError:
    print("输入不是有效整数，请重新输入！")