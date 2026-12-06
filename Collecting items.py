age = 10
year = 1
level = 1
if age >= 18:
    print("你是成年人")
    if age <=30:
        print("你的年龄符合要求")
        if year >= 2:
            print("恭喜你年龄入职时间都符合要求")
        elif level >= 3:
            print("恭喜你年龄和等级都符合要求")
        else:
            print("抱歉，你的年龄符合要求，但入职时间和等级都不符合要求")
    else:
        print("抱歉，你的年龄不符合要求")
else:
    print("抱歉，小朋友不可以领取")
    # 嵌套判断语句可用于多条件判断，多层次的逻辑判断
    # 嵌套判断可以根据需求，自由组合if elif else语句，形成复杂的逻辑判断
    # 判断嵌套语句，要注意首行缩进，python是通过空格缩进来决定层次关系的