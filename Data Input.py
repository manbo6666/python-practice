# mame = input ("你叫什么：")

#print ("明白，你是:%s" % mame)
#input无论键盘什么类型输出永远都是字符串型，如果需要别的类型自己手动转换
#mum = input ("你几岁：")
#int = int(mum)#数据类型转换
#print("明白，你%s岁,数据类型是%s" %  (mum, type(mum)) )


user_name = input("请输入您的姓名：")
user_type = input("请输入您的等级：")
print (f"您好：{user_name},您是尊贵的：{user_type}用户，欢迎您的光临")