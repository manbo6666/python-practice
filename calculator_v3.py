
print("===== 我的超级计算器 =====")

while True:
    print("\n1. 加法")
    print("2. 减法")
    print("3. 乘法")
    print("4. 除法")
    print("0. 退出程序")

    choice = input("请选择：")

    if choice == "0":
        print("感谢使用，再见！")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("输入错误，请重新选择！")
        continue

    num1 = float(input("请输入第一个数字："))
    num2 = float(input("请输入第二个数字："))

    if choice == "1":
        print("计算结果：", num1 + num2)
    elif choice == "2":
        print("计算结果：", num1 - num2)
    elif choice == "3":
        print("计算结果：", num1 * num2)
    elif choice == "4":
        if num2 != 0:
            print("计算结果：", num1 / num2)
        else:
            print("错误：除数不能为零！")

print("计算器已关闭！")
