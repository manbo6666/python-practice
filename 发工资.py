# import random
# money = 10000

# for i in range(1,21):
#     num = random.randint(1,10)

#     if num < 5:
#         print (f"员工{i}的绩效{num}分，没有工资")
#         continue

#     if money < 1000:
#         print ("余额不足，停止发工资")
#         break

#     money -= 1000
#     print (f"员工{i}绩效{num}，发1000元，公司余额{money}")

# print("本次发工资结束")
# 不太简介的代码


# 定义余额
money = 10000

# 用for循环发工资
for i in range(1,21):
    import random
    score = random.randint(1,10)

    if score < 5:
        print (f"员工{i}的绩效{score}分，没有工资")
        #continue意思就是跳过这个循环，不进行后面的程序
        continue


    if money >= 1000:
        money -= 1000
        print(f"员工{i}，满足发工资条件发1000元，公司余额剩余{money}元")
    else:
        print (f"余额不足，当前余额：{money}元，不足以发工资，请下个月领取")     
        # break意思就是停止结束整个循环
        break