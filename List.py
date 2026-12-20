'''
1.list列表的语法：[元素，元素，......]
用中括号配合逗号使用
'''
# 2.什么是元素
# 数据容器（列表）内的每一份数据，称之为元素

# 3.元素的数据类型有限制吗
# 元素的数据类型没有任何限制，甚至元素可以是列表，元素是列表的话就称之为嵌套列表

# 定义一个列表lidt
my_list = ["itheima","itcast","python"]
print (my_list)
print(type(my_list)) #type是查看数据类型



my_list = ["itheima",666,True]
print (my_list)
print(type(my_list)) #type是查看数据类型

# 嵌套列表
my_list = [[1 , 2 , 3],[4 , 5 , 6]]
print (my_list)
print(type(my_list)) #type是查看数据类型

print("")

# 通过下标索引取出对应位置的数据
my_list = ["Tom","Lily","Rose"]
# 列表[下表索引]，从前是0开始，每次+1，从后是从-1开始，每次-1
print(my_list[0])
print(my_list[1])
print(my_list[2])
# 错误示范：通过下表索引数据，不可以超出范围
# print(my_list[3])

print("")

# 通过下标索引取出数据（倒序取出）
# 从后是从-1开始，每次-1
print(my_list[-1])
print(my_list[-2])
print(my_list[-3])

print("")

# 取出嵌套列表元素
my_list = [[1 , 2 , 3],[4 , 5 , 6]]
print(my_list[1][1])

# 1.列表的小标索引是什么
# 列表每一个元素都有编号，那些编号被称之为下表索引
# 从前向后，编号从0开始递增
# 从后向前，编号从-1开始递减

# 2.如何通过下标索引取出对应位置的元素
# 列表[下标]，即可取出

# 3.下标索引的注意事项
# 注意下标索引的取值范围，超出范围无法取出元素