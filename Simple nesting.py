print ("欢迎来动物园")
if int(input("请输入您的身高：")) >120:
    print("身高大于120cm，不可以免费")
    print("如果您的VIP等级大于3级，可以免费游玩") 

    if int(input("请输入您的VIP等级：")) >3:
        print("恭喜您，您可以免费游玩")
    else:
        print("抱歉，您不可以免费游玩")
else:
    print("欢迎小朋友，来游玩")
        