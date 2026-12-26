import tools
import history
while True:
    print("===== 灵枢算力站 2.0 =====")
    print(" 111 问候 1 加   2 减   3 乘   4 除   5 幂 6 查看历史   7 清空历史   0 退出")
    choose=int(input("请选择："))
    if choose == 111:
        tools.say_hello()
    elif choose==1:
        try:
            a = int(input("第一个数："))
            b = int(input("第二个数："))
            c=str(a)+"+" + str(b)
            history.record(c,tools.add(a,b))
            print(f"{c} = {tools.add(a,b)}")
        except ValueError:
            print("输入不是有效整数，请重新输入！")
    elif choose==2:
        try:
            a = int(input("第一个数："))
            b = int(input("第二个数："))
            c = str(a) + "-" + str(b)
            history.record(c,tools.subtract(a,b))
            print(f"{c} = {tools.subtract(a,b)}")
        except ValueError:
            print("输入不是有效整数，请重新输入！")
    elif choose==3:
        try:
            a = int(input("第一个数："))
            b = int(input("第二个数："))
            c = str(a) + "*" + str(b)
            history.record(c,tools.multiply(a,b))
            print(f"{c} = {tools.multiply(a,b)}")
        except ValueError:
            print("输入不是有效整数，请重新输入！")
    elif choose==4:
        try:
            a = int(input("第一个数："))
            b = int(input("第二个数："))
            c = str(a) + "/" + str(b)
            history.record(c,tools.divide(a,b))
            print(f"{c} = {tools.divide(a,b)}")
        except ValueError:
            print("输入不是有效整数，请重新输入！")
    elif choose==5:
        try:
            a = int(input("第一个数："))
            b = int(input("第二个数："))
            c = str(a) +"**" + str(b)
            history.record(c,tools.power(a,b))
            print(f"{c} = {tools.power(a,b)}")
        except ValueError:
            print("输入不是有效整数，请重新输入！")
    elif choose==6:
        print("计算历史：")
        print(history.get_all())
    elif choose==7:
        history.clear1()
    else:
        print("已退出，再见")
        break
