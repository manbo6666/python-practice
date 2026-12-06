mb = 10
hjm = int(input("请输入第一次猜的数字："))
if hjm == 10:
    print("恭喜你第一次猜对了")
elif int(input("不对请在猜第二次：")) == mb:
    print("恭喜你第二次猜对了")
elif int (input("不对请猜第三次：")) ==mb:
    print("恭喜你第三次猜对了")
else:
    print(f"哈哈哈哈，最终答案是：{mb}")
