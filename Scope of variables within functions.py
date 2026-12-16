# 局部变量
# def test_a():
#     num = 100 #100是局部变量只能在函数体里面使用，出了函数就没有用了
#     print(num)

# test_a()
# print (num)#当前num在外部外部没有num的数据所以运行不了

# 全局变量
# num = 100 #当前变量是全局变量，只要不定义在函数外面就是全局变量
# 全局变量函数内部外部都可以访问

# def tast_a():
#     print (f"tast_a:{num}")

# def tast_d():
#     print (f"tast_d:{num}")

# tast_a()
# tast_d()
# print(num) 

# 在函数内部修改全局变量
# num = 200

# def tast_a():
#     print (f"tast_a:{num}")

# def tast_d():
#     num = 500 #没有加global关键字就是局部变量
#     print (f"tast_d:{num}")

# tast_a()
# tast_d()
# print(num) 

# global关键字，将局部变量修改为全局变量
num = 200

def tast_a():
    print (f"tast_a:{num}")

def tast_d():
    global num #加入global关键字可以修改局部边全局
    num = 500 #局部变量
    print (f"tast_d:{num}")

tast_a()
tast_d()
print(num) 

# 1.什么是局部变量
# 作用在函数内部，在函数外无法使用的称之为局部变量

# 2.什么是全局变量
# 在函数内部和外部均可以使用的称之为全局变量

# 3.如何将函数内的局部变量改为全局部变量
# 使用global关键字，使用方法global 变量