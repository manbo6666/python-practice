'''
print("欢迎来到曼波儿童游乐园，儿童免费，成人收费。")
age =input ("请输入你的年龄：")
age =int(age)#当前转换代码类型不太高级应使用age = int (input("*****"))
#这个不太高级
if age >= 18:
   print("您已成年，游玩需要补10元。")
print("祝您游玩愉快")
'''

age = int (input("请输入你的年龄："))

if age >= 18:
    print("您已成年，买票10元")
else:
    print("您未成年，可以免费游玩") 
#当前为高级一点的附带了如果else，else不需要判断条件，和lf同理需要空格，也需要加:冒号