import random
num = random.randint(1, 100)
hjm = 0

switch = True
while switch:
    hjm += 1
    guess_num = int(input("请输入你的数字："))

    if guess_num == num:
        print("恭喜你，猜对了！")
        switch = False
    else:
        if guess_num < num:
            print("你猜的数字小了，请再试一次。")
        else:
            print("你猜的数字大了，请再试一次。")
print(f"你总共猜了 {hjm} 次。")