# 列表的特点
'''
1.可以容纳多个元素，几乎没有上限
2.可以容纳不同类型的元素(混装)
3.数据是有序存储的(有上下标符号)
4.允许重复数据存在
5.可以修改(增加或删除元素等)
'''

#  list列表的常用操作

mylist = ["mb","hjm","python"]
# 1.1查找某元素在列表内的下标索引
# 查找小标函数语法：列表.index(元素)
index = mylist.index("mb")
# .index(元素)用于查找下标索引
print(f"1.mb在列表下标索引的值是：{index}")

print("")

# 1.2如果查找元素不存在，会报错
# index = mylist.index("hh")
# print(f"hh在列表下标索引的值是：{index}")


# 2.修改特定下标索引的值
# 语法：列表
mylist[0] = "曼波"
print(f"2.列表被修改元素值后，结果是：{mylist}")

print("")

# 3.在指定下标位置插入新元素
# 语法：列表.insert(下标，"元素") 
# 在指定的下标位置，插入指定元素
mylist.insert(2,"tf")
print (f"3.列表插入元素后，结果是：{mylist}")

print("")

# 4.在列表尾部追加‘单’个元素
mylist.append("加油")
# 语法：列表.append(元素)
# 将指定元素，追加到列表尾部
print(f"4.列表在追加新元素后，结果是：{mylist}")

print("")

# 5.在列表尾部追加新的 ‘ 一批 ’ 新元素
# 语法：列表.extend(其他容器)
# append是追加啊单个元素，extend可以追加多个元素，都是从尾部增加
mylist2 = [1,2,3]
mylist.extend(mylist2)
print(f"5.列表在追加了一个新的列表后，结果是：{mylist}")

print("")

# 6.删除指定下标索引元素（两种方法）
mylist = ["mb","hjm","python"]
# 6.1方式1：del 列表[下标]
# del仅仅可以完成删除
del mylist[2]
print (f"6.1列表删除元素后结果是：{mylist}")

# 6.2方式2：列表.pop(下标)
mylist = ["mb","hjm","python"]
# pop不仅可以删除元素，还可以将删除的元素作为返回值输出
element = mylist.pop(2)
print (f"6.2通过pop方法取出元素后列表内容：{mylist}，取出后的元素是：{element}")

print("")

# 7.删除元素在列表中的第一个匹配值
# 语法：列表.remove(元素)
mylist = ["mb","hjm","mb","python"]
# remove会在列表中查询目标元素，并从前到后删除第一个目标元素，而且只能删除一个
# 如需多个调用remove两次
mylist.remove("mb")
print(f"7.通过remove方法移除元素后，列表结果是{mylist}")

print("")

# 8.清空列表
# 语法：列表.clear()
mylist.clear()
print(f"8.列表被清空了，结果是：{mylist}")

print("")

# 9.统计列表在元素中的数量
# 语法：列表.count("元素")
mylist = ["mb","hjm","mb","python"]
count = mylist.count("mb")
print(f"9.列表中mb的数量是：{count}")

print("")

# 10.统计列表中全部元素的数量
# 语法：len(列表)
mylist = ["mb","hjm","mb","python"]
count = len(mylist)
print (f"10.列表的元素数量总共有：{count}个")

