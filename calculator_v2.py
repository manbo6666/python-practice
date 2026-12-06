print("===== 简易计算器 =====")

print("1. 加法")
print("2. 减法")
print("3. 乘法")
print("4. 除法")

choice = input("请选择操作 (1-4): ")

num1 = float(input("请输入第一个数字："))
num2 = float(input("请输入第二个数字："))

if choice == '1':
    print("加法结果：", num1 + num2)
elif choice == '2':
    print("减法结果：", num1 - num2)
elif choice == '3':
    print("乘法结果：", num1 * num2)
elif choice == '4':
    if num2 != 0:
        print("除法结果：", num1 / num2)
    else:
        print("错误：除数不能为零！")
else:
    print("无效的选择！")
