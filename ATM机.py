money = 5000000 #余额

name = input("请输入姓名:") #记姓名

def check_balance(): #查询余额函数
   print("----------------查询余额----------------")
   print(f"你好{name}，您的余额剩余：{money}元")


def deposit(): #存款函数
   global money
   print("存款")
   temporary_storage = int(input("请输入存款金额："))
   money += temporary_storage

   print(f"存款成功，存款金额{temporary_storage}元")
   check_balance()


def withdraw(): #取款函数
   global money
   print ("取款")
   mun = int(input("请输入取款金额："))
   money -= mun

   print(f"取款成功，存款金额{mun}元")
   check_balance()


def main(): #菜单函数
   print("----------------菜单----------------")
   print("查询余额选：1")
   print ("存款选：2")
   print ("取款选：3")
   print ("退出选：4")

   return   input("请选择：")


while True:
    choice = main()
    if choice == "1" :
       check_balance() #余额查询
    elif choice == "2":
       deposit() #存款函数
    elif choice == "3":
       withdraw() #取款函数
    elif choice == "4":
       break #退出循环

