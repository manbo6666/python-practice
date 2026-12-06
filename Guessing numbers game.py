import random
num = random.randint(1, 10)

print("正确的数字是：", num)
guess_num = int(input("请输入你要猜测的数字："))


if guess_num == num:
    print("恭喜你，第一次就猜对了！")
else:
    if guess_num < num:
        print("你猜的数字太小了！")
    else:
        print("你猜的数字太大了！")

    guess_num = int(input("请第二次输入你要猜测的数字："))

    if guess_num == num:
        print("恭喜你，第二次就猜对了！")
    else:
        if guess_num < num:
            print("你猜的数字太小了！")
        else:
            print("你猜的数字太大了！")

        guess_num = int(input("请第三次输入你要猜测的数字："))

        if guess_num == num:
            print("恭喜你，第三次就猜对了！")
        else:
            print("很遗憾，你没有猜对，正确的数字是：", num)

    
   